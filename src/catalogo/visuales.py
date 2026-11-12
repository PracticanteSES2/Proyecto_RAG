"""Lectura del catálogo de visuales (data/rag/visual_metrics_catalog.json) para consultas en caliente.

El catálogo lo construye `src/semantic/visual_catalog_builder.py`; aquí solo se lee:

    catalogo = cargar_catalogo()                       # en caché mientras el archivo no cambie
    informe, pagina, visual = visual_de(catalogo, "BRIEFING HOSPITALARIO", "0736ad…")
    informe, pagina = pagina_de(catalogo, "BRIEFING HOSPITALARIO", "GESTIÓN CAMAS")   # id o nombre visible
    tamano_pagina(pagina) -> {"ancho": 1280.0, "alto": 720.0, "estimado": True}

El PBIP no trae el tamaño del lienzo en el catálogo: `tamano_pagina` devuelve la caja que envuelve a los
visuales visibles y lo marca como estimado. Ruta alterna: variable `VISUAL_METRICS_PATH`.
"""
from __future__ import annotations

import os
from pathlib import Path

from src.comun.json_io import leer_json
from src.comun.rutas import DATOS
from src.comun.texto import normalizar

RUTA_POR_DEFECTO = DATOS / "rag" / "visual_metrics_catalog.json"

_cache: dict = {"path": None, "mtime": None, "data": None}
_indice: dict = {"catalogo": None, "visuales": {}, "paginas": {}}


def _clave(texto) -> str:
    # Misma normalización que el motor (`normalize_text`): minúsculas, sin tildes, con «%».
    return normalizar(texto, "%")


def _ruta() -> Path:
    ruta = os.getenv("VISUAL_METRICS_PATH", "").strip()
    return Path(ruta) if ruta else RUTA_POR_DEFECTO


def cargar_catalogo(path: Path | str | None = None) -> dict | None:
    """Catálogo de visuales, o None si no existe o no se puede leer."""
    path = Path(path) if path else _ruta()
    try:
        mtime = path.stat().st_mtime
    except OSError:
        return None
    if _cache["path"] == path and _cache["mtime"] == mtime:
        return _cache["data"]
    try:
        data = leer_json(path)
    except (OSError, ValueError):
        data = None
    _cache.update(path=path, mtime=mtime, data=data if isinstance(data, dict) else None)
    return _cache["data"]


def _indexar_pagina(modelo: str, informe: dict, pagina: dict, visuales: dict, paginas: dict) -> None:
    for nombre in filter(None, (pagina.get("page_name"), pagina.get("page_display_name"))):
        paginas.setdefault((modelo, _clave(nombre)), (informe, pagina))
    for visual in pagina.get("visuals") or []:
        if visual.get("visual_id"):
            visuales.setdefault((modelo, str(visual["visual_id"])), (informe, pagina, visual))


def _indices(catalogo: dict) -> dict:
    if _indice["catalogo"] is catalogo:
        return _indice
    visuales, paginas = {}, {}
    for informe in catalogo.get("reports") or []:
        modelo = _clave(informe.get("semantic_model"))
        for pagina in informe.get("pages") or []:
            _indexar_pagina(modelo, informe, pagina, visuales, paginas)
    _indice.update(catalogo=catalogo, visuales=visuales, paginas=paginas)
    return _indice


def visual_de(catalogo: dict | None, modelo, visual_id) -> tuple | None:
    """(informe, página, visual) de un visual del modelo, o None."""
    if not catalogo or not visual_id:
        return None
    return _indices(catalogo)["visuales"].get((_clave(modelo), str(visual_id)))


def pagina_de(catalogo: dict | None, modelo, pagina) -> tuple | None:
    """(informe, página) por id interno o por nombre visible, o None."""
    if not catalogo or not pagina:
        return None
    return _indices(catalogo)["paginas"].get((_clave(modelo), _clave(pagina)))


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


def tamano_pagina(pagina: dict | None) -> dict | None:
    """Tamaño estimado del lienzo: la caja que envuelve a los visuales visibles."""
    cajas = _cajas_visibles(pagina)
    if not cajas:
        return None
    ancho = max(x + w for x, _, w, _ in cajas)
    alto = max(y + h for _, y, _, h in cajas)
    return {"ancho": round(ancho, 1), "alto": round(alto, 1), "estimado": True}
