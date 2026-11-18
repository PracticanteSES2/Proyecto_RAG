"""Lectura del catálogo de visuales (data/rag/visual_metrics_catalog.json) para consultas en caliente.

El catálogo lo construye `src/semantic/visual_catalog_builder.py`; aquí solo se lee:

    catalogo = cargar_catalogo()                       # en caché mientras el archivo no cambie
    informe, pagina, visual = visual_de(catalogo, "BRIEFING HOSPITALARIO", "0736ad…")
    informe, pagina = pagina_de(catalogo, "BRIEFING HOSPITALARIO", "GESTIÓN CAMAS")   # id o nombre visible
    tamano_pagina(pagina) -> {"ancho": 1280.0, "alto": 720.0, "estimado": False}

El catálogo no trae el tamaño del lienzo: al cargarlo se le fusiona `data/catalog/lienzo_paginas.json` si
existe (`src/catalogo/lienzo.py`, lo genera `tools/sync_lienzo_paginas.py`) y cada página gana su `lienzo`
real. Sin él, `tamano_pagina` devuelve la caja que envuelve a los visuales visibles y la marca como estimada.

Variables de entorno (opcionales; documentadas en docs/backend.md): `VISUAL_METRICS_PATH` = ruta alterna del
catálogo de visuales (por defecto data/rag/visual_metrics_catalog.json); `LIENZO_PAGINAS_PATH` = ruta alterna
del lienzo.
"""
from __future__ import annotations

import os
from pathlib import Path

from src.catalogo.lienzo import cargar_lienzo, fusionar, mtime_lienzo
from src.comun.json_io import leer_json
from src.comun.rutas import DATOS
from src.comun.texto import normalizar

RUTA_POR_DEFECTO = DATOS / "rag" / "visual_metrics_catalog.json"

MARGEN_TEXTO = 40.0       # px entre un cuadro de texto y el visual que rotula
MAX_TEXTO_ROTULO = 60

# Cachés del módulo como tuplas que se reemplazan de UNA asignación (atómica): un hilo que ya leyó una tupla
# no ve a medias la de otro hilo que recargó el archivo.
_cache: tuple = (None, None, None)              # (ruta, mtime, catálogo)
_indice: tuple = (None, {}, {})                 # (catálogo, visuales, páginas)


def clave(texto) -> str:
    """Clave para comparar nombres de modelo, página, tabla o columna: la misma normalización del motor
    (`normalize_text`): minúsculas, sin tildes, con «%»."""
    return normalizar(texto, "%")


def _ruta() -> Path:
    ruta = os.getenv("VISUAL_METRICS_PATH", "").strip()
    return Path(ruta) if ruta else RUTA_POR_DEFECTO


def cargar_catalogo(path: Path | str | None = None) -> dict | None:
    """Catálogo de visuales, o None si no existe o no se puede leer."""
    path = Path(path) if path else _ruta()
    try:
        mtime = (path.stat().st_mtime, mtime_lienzo())
    except OSError:
        return None
    global _cache
    ruta, guardado, data = _cache
    if ruta == path and guardado == mtime:
        return data
    try:
        data = leer_json(path)
    except (OSError, ValueError):
        data = None
    data = data if isinstance(data, dict) else None
    fusionar(data, cargar_lienzo())
    _cache = (path, mtime, data)
    return data


def _indexar_pagina(modelo: str, informe: dict, pagina: dict, visuales: dict, paginas: dict) -> None:
    for nombre in filter(None, (pagina.get("page_name"), pagina.get("page_display_name"))):
        paginas.setdefault((modelo, clave(nombre)), (informe, pagina))
    for visual in pagina.get("visuals") or []:
        if visual.get("visual_id"):
            visuales.setdefault((modelo, str(visual["visual_id"])), (informe, pagina, visual))


def _indices(catalogo: dict) -> tuple:
    """(catálogo, {(modelo, visual_id): …}, {(modelo, página): …}) del catálogo dado."""
    global _indice
    actual = _indice
    if actual[0] is catalogo:
        return actual
    visuales, paginas = {}, {}
    for informe in catalogo.get("reports") or []:
        modelo = clave(informe.get("semantic_model"))
        for pagina in informe.get("pages") or []:
            _indexar_pagina(modelo, informe, pagina, visuales, paginas)
    _indice = actual = (catalogo, visuales, paginas)
    return actual


def visual_de(catalogo: dict | None, modelo, visual_id) -> tuple | None:
    """(informe, página, visual) de un visual del modelo, o None."""
    if not catalogo or not visual_id:
        return None
    return _indices(catalogo)[1].get((clave(modelo), str(visual_id)))


def pagina_de(catalogo: dict | None, modelo, pagina) -> tuple | None:
    """(informe, página) por id interno o por nombre visible, o None."""
    if not catalogo or not pagina:
        return None
    return _indices(catalogo)[2].get((clave(modelo), clave(pagina)))


def _caja(visual: dict) -> tuple | None:
    posicion = visual.get("position") or {}
    try:
        x, y = float(posicion.get("x") or 0), float(posicion.get("y") or 0)
        ancho, alto = float(posicion["width"]), float(posicion["height"])
    except (KeyError, TypeError, ValueError):
        return None
    if ancho <= 0 or alto <= 0:
        return None
    return x, y, ancho, alto


def caja_de(visual: dict | None) -> dict | None:
    """{"x","y","ancho","alto","z"} del visual, o None si no tiene posición."""
    caja = _caja(visual or {})
    if not caja:
        return None
    z = (visual.get("position") or {}).get("z") or 0
    return {"x": caja[0], "y": caja[1], "ancho": caja[2], "alto": caja[3], "z": z}


def _cajas_visibles(pagina: dict | None) -> list[tuple]:
    visibles = [v for v in (pagina or {}).get("visuals") or [] if not v.get("is_hidden")]
    return [caja for caja in map(_caja, visibles) if caja]


def lienzo_de(pagina: dict | None) -> dict:
    """Lienzo real de la página (`src/catalogo/lienzo.py`) o {} si no se conoce."""
    lienzo = (pagina or {}).get("lienzo")
    return lienzo if isinstance(lienzo, dict) else {}


def fuera_del_lienzo(visual: dict | None, pagina: dict | None) -> bool:
    """¿El visual está aparcado fuera de la página? (su centro cae fuera del lienzo real; sin lienzo, False)."""
    tamano, caja = tamano_pagina(pagina), _caja(visual or {})
    if not tamano or tamano["estimado"] or not caja:
        return False
    x, y = caja[0] + caja[2] / 2, caja[1] + caja[3] / 2
    return not (0 <= x <= tamano["ancho"] and 0 <= y <= tamano["alto"])


def _texto_sobre(texto: dict, caja: tuple) -> float | None:
    """Distancia vertical entre un cuadro de texto y el visual que rotula (encima o superpuesto), o None."""
    x, y, ancho, alto = caja
    comun = min(x + ancho, texto["x"] + texto["ancho"]) - max(x, texto["x"])
    if comun < 0.5 * min(ancho, texto["ancho"]):
        return None
    hueco = y - (texto["y"] + texto["alto"])
    return abs(hueco) if -alto <= hueco <= MARGEN_TEXTO else None


def texto_cercano(pagina: dict | None, visual: dict | None) -> str | None:
    """Texto corto de la página que hace de rótulo de un visual sin título (cuadro de texto justo encima)."""
    visual = visual or {}
    caja = None if str(visual.get("visual_title") or "").strip() else _caja(visual)
    distancias = _distancias_de_rotulos(pagina, caja) if caja else []
    return min(distancias)[1] if distancias else None


def _distancias_de_rotulos(pagina: dict | None, caja: tuple) -> list[tuple]:
    cortos = [t for t in lienzo_de(pagina).get("textos") or [] if len(t["texto"]) <= MAX_TEXTO_ROTULO]
    distancias = ((_texto_sobre(t, caja), t["texto"]) for t in cortos)
    return [(d, texto) for d, texto in distancias if d is not None]


def tamano_pagina(pagina: dict | None) -> dict | None:
    """Tamaño del lienzo: el real si se conoce; si no, estimado (la caja que envuelve a los visuales visibles)."""
    lienzo = lienzo_de(pagina)
    if lienzo.get("ancho") and lienzo.get("alto"):
        return {"ancho": float(lienzo["ancho"]), "alto": float(lienzo["alto"]), "estimado": False}
    cajas = _cajas_visibles(pagina)
    if not cajas:
        return None
    ancho = max(x + w for x, _, w, _ in cajas)
    alto = max(y + h for _, y, _, h in cajas)
    return {"ancho": round(ancho, 1), "alto": round(alto, 1), "estimado": True}
