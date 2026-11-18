"""Lienzo real de las páginas de los informes (PBIR): tamaño, orden, visibilidad, textos y marcadores.

El catálogo de visuales no trae el tamaño de la página; sale de los PBIP locales (`tableros/*/*.Report/
definition/`), que son la versión publicada:

    lienzo = leer_lienzo_de_tableros(RAIZ_PROYECTO / "tableros")   # lo escribe tools/sync_lienzo_paginas.py
    lienzo = cargar_lienzo()                                       # data/catalog/lienzo_paginas.json, en caché
    fusionar(catalogo, lienzo)        # cada página del catálogo gana `lienzo` = {"ancho", "alto", "ajuste",
                                      #   "oculta", "orden", "textos": [...], "marcadores": [...]}

Por informe se guarda el nombre de su carpeta `.Report` (sin rutas absolutas); la fusión lo empareja con el
modelo semántico o el nombre del informe del catálogo, y cada página por su id interno. Ruta alterna del
archivo: variable `LIENZO_PAGINAS_PATH`. Los informes sin PBIR local no aparecen: su tamaño sigue estimado.
"""
from __future__ import annotations

import os
from pathlib import Path, PureWindowsPath

from src.comun.json_io import leer_json
from src.comun.rutas import DATOS
from src.comun.texto import normalizar

RUTA_POR_DEFECTO = DATOS / "catalog" / "lienzo_paginas.json"
VERSION_ESQUEMA = 1
MAX_TEXTO = 200

_cache: tuple = (None, None, None)   # (ruta, mtime, lienzo): se reemplaza de una sola asignación (entre hilos)


# ---------------- lectura del PBIR ----------------

def _json(ruta: Path):
    try:
        return leer_json(ruta, None, bom=True)
    except (OSError, ValueError):
        return None


def _numero(valor) -> float | None:
    try:
        numero = float(valor)
    except (TypeError, ValueError):
        return None
    return round(numero, 1) if numero > 0 else None


def _parrafos(visual: dict):
    for bloque in ((visual.get("visual") or {}).get("objects") or {}).get("general") or []:
        yield from (bloque.get("properties") or {}).get("paragraphs") or []


def _texto_de_parrafo(parrafo: dict) -> str:
    tramos = [str(t.get("value") or "") for t in parrafo.get("textRuns") or []]
    return " ".join("".join(tramos).split())


def _texto_de(visual: dict) -> str:
    """Texto visible de un cuadro de texto (sus párrafos, separados por « / »)."""
    return " / ".join(filter(None, map(_texto_de_parrafo, _parrafos(visual))))[:MAX_TEXTO]


def _es_cuadro_visible(visual: dict) -> bool:
    return (visual.get("visual") or {}).get("visualType") == "textbox" and not visual.get("isHidden")


def _cuadro_de_texto(visual: dict) -> dict | None:
    if not _es_cuadro_visible(visual):
        return None
    posicion = visual.get("position") or {}
    ancho, alto = _numero(posicion.get("width")), _numero(posicion.get("height"))
    texto = _texto_de(visual)
    if not (texto and ancho and alto):
        return None
    return {"id": str(visual.get("name") or ""), "texto": texto,
            "x": round(float(posicion.get("x") or 0), 1), "y": round(float(posicion.get("y") or 0), 1),
            "ancho": ancho, "alto": alto}


def _textos(carpeta_pagina: Path) -> list[dict]:
    visuales = carpeta_pagina / "visuals"
    if not visuales.is_dir():
        return []
    cuadros = (_cuadro_de_texto(_json(v / "visual.json") or {}) for v in sorted(visuales.iterdir()))
    return [cuadro for cuadro in cuadros if cuadro]


def _marcadores(definicion: Path) -> dict[str, list[dict]]:
    """{id de página: [{"id", "nombre"}]} con los marcadores del informe, en el orden de `bookmarks.json`."""
    carpeta = definicion / "bookmarks"
    if not carpeta.is_dir():
        return {}
    por_id = _marcadores_por_id(carpeta)
    por_pagina: dict[str, list[dict]] = {}
    for marcador_id in _orden_marcadores(carpeta, por_id):
        datos = por_id[marcador_id]
        pagina = (datos.get("explorationState") or {}).get("activeSection")
        if pagina:
            por_pagina.setdefault(str(pagina), []).append(
                {"id": marcador_id, "nombre": str(datos.get("displayName") or "").strip() or None})
    return por_pagina


def _marcadores_por_id(carpeta: Path) -> dict[str, dict]:
    archivos = (_json(a) or {} for a in sorted(carpeta.glob("*.bookmark.json")))
    return {str(datos["name"]): datos for datos in archivos if datos.get("name")}


def _orden_marcadores(carpeta: Path, por_id: dict) -> list[str]:
    """Los del orden de `bookmarks.json` primero; los demás (sin grupo), por id."""
    orden = [str(i.get("name")) for i in (_json(carpeta / "bookmarks.json") or {}).get("items") or []]
    return [m for m in orden if m in por_id] + sorted(set(por_id) - set(orden))


def _pagina(carpeta: Path, orden: dict, marcadores: dict) -> dict | None:
    datos = _json(carpeta / "page.json")
    if not isinstance(datos, dict):
        return None
    pagina_id = str(datos.get("name") or carpeta.name)
    return {
        "id": pagina_id, "nombre": datos.get("displayName"), "orden": orden.get(pagina_id),
        "ancho": _numero(datos.get("width")), "alto": _numero(datos.get("height")),
        "ajuste": datos.get("displayOption"), "oculta": datos.get("visibility") == "HiddenInViewMode",
        "textos": _textos(carpeta), "marcadores": marcadores.get(pagina_id, []),
    }


def leer_informe(definicion: Path | str) -> dict | None:
    """Lienzo de un informe a partir de su carpeta `X.Report/definition`, o None si no tiene páginas."""
    definicion = Path(definicion)
    carpeta = definicion / "pages"
    if not carpeta.is_dir():
        return None
    marcadores = _marcadores(definicion)
    orden = _orden_paginas(carpeta)
    paginas = filter(None, (_pagina(p, orden, marcadores) for p in sorted(carpeta.iterdir()) if p.is_dir()))
    paginas = sorted(paginas, key=_clave_de_orden)
    if not paginas:
        return None
    return {"informe": definicion.parent.name.removesuffix(".Report"), "paginas": paginas}


def _orden_paginas(carpeta: Path) -> dict[str, int]:
    ids = (_json(carpeta / "pages.json") or {}).get("pageOrder") or []
    return {str(pagina_id): numero for numero, pagina_id in enumerate(ids, 1)}


def _clave_de_orden(pagina: dict) -> tuple:
    """Las del `pageOrder` en su orden; las que no están, al final y por id."""
    return pagina["orden"] is None, pagina["orden"] or 0, pagina["id"]


def leer_lienzo_de_tableros(tableros: Path | str) -> dict:
    """Lienzo de todos los `tableros/*/*.Report/definition`."""
    informes = [leer_informe(d) for d in sorted(Path(tableros).glob("*/*.Report/definition"))]
    return {"schema_version": VERSION_ESQUEMA, "informes": [i for i in informes if i]}


def resumen(lienzo: dict) -> dict:
    """Conteos para el informe del script: informes, páginas, con tamaño real, ocultas, textos y marcadores."""
    informes = lienzo.get("informes") or []
    paginas = [p for i in informes for p in i.get("paginas") or []]

    def contar(cumple) -> int:
        return sum(1 for p in paginas if cumple(p))

    def total(campo: str) -> int:
        return sum(len(p.get(campo) or []) for p in paginas)

    return {
        "informes": len(informes), "paginas": len(paginas),
        "con_tamano": contar(lambda p: bool(p.get("ancho") and p.get("alto"))),
        "ocultas": contar(lambda p: bool(p.get("oculta"))),
        "textos": total("textos"), "marcadores": total("marcadores"),
    }


# ---------------- archivo generado y fusión con el catálogo ----------------

def ruta_lienzo() -> Path:
    ruta = os.getenv("LIENZO_PAGINAS_PATH", "").strip()
    return Path(ruta) if ruta else RUTA_POR_DEFECTO


def mtime_lienzo(path: Path | str | None = None) -> float | None:
    try:
        return Path(path or ruta_lienzo()).stat().st_mtime
    except OSError:
        return None


def cargar_lienzo(path: Path | str | None = None) -> dict | None:
    """Lienzo generado por `tools/sync_lienzo_paginas.py`, o None si no existe o no se puede leer."""
    path = Path(path) if path else ruta_lienzo()
    mtime = mtime_lienzo(path)
    if mtime is None:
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
    _cache = (path, mtime, data)
    return data


def _nombres_del_informe(informe: dict):
    yield informe.get("semantic_model")
    yield informe.get("report")
    carpeta = str(informe.get("report_definition_dir") or "")
    if carpeta:
        yield PureWindowsPath(carpeta).parent.name.removesuffix(".Report")


def _del_informe(informe: dict, por_nombre: dict) -> dict:
    for nombre in _nombres_del_informe(informe):
        paginas = por_nombre.get(normalizar(nombre)) if nombre else None
        if paginas:
            return paginas
    return {}


def fusionar(catalogo: dict | None, lienzo: dict | None) -> int:
    """Anota en cada página del catálogo su `lienzo` (in situ). Devuelve cuántas páginas lo recibieron."""
    if not catalogo or not lienzo:
        return 0
    por_nombre = {normalizar(i.get("informe")): {str(p.get("id")): p for p in i.get("paginas") or []}
                  for i in lienzo.get("informes") or []}
    return sum(_anotar(informe, _del_informe(informe, por_nombre)) for informe in catalogo.get("reports") or [])


def _anotar(informe: dict, paginas: dict) -> int:
    """Anota el lienzo en las páginas de un informe del catálogo; devuelve cuántas lo recibieron."""
    anotadas = 0
    for pagina in informe.get("pages") or []:
        datos = paginas.get(str(pagina.get("page_name")))
        if datos:
            pagina["lienzo"] = {k: v for k, v in datos.items() if k not in ("id", "nombre")}
            anotadas += 1
    return anotadas
