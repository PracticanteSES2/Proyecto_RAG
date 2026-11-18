"""Catálogo de tableros que muestra el portero al preguntar por capacidades:
nombres legibles y deduplicados de los tableros con datos y de los que solo
tienen documentación. Extraído de ``portero`` (spec 015); ``catalogo_tableros``
quedó partido en dos pasos, con el mismo resultado."""

from __future__ import annotations

import logging

from src.comun.texto import normalizar
from src.docs_md.repositorio import listar_tableros

# Palabras que no distinguen un tablero de otro al deduplicar nombres.
_VACIAS_NOMBRE = frozenset({"de", "del", "la", "el", "los", "las", "tablero", "tableros"})
# En minúscula dentro del nombre y nunca tratadas como siglas.
_MINUSCULAS_NOMBRE = frozenset({"de", "del", "la", "el", "los", "las", "y", "e", "o", "u",
                                "en", "por", "para", "con", "sin", "al", "a"})


def _nombre_tablero(nombre) -> str:
    """Nombre legible: «_» -> espacio, formato título, siglas (palabras en
    mayúsculas de hasta 4 letras en el original: ABC, NAOS, CVC, UCI) intactas."""
    partes = []
    for i, palabra in enumerate(str(nombre or "").replace("_", " ").split()):
        baja = palabra.lower()
        if i and baja in _MINUSCULAS_NOMBRE:
            partes.append(baja)
        elif (palabra.isalpha() and palabra.isupper() and len(palabra) <= 4
              and baja not in _MINUSCULAS_NOMBRE):
            partes.append(palabra)
        else:
            partes.append(palabra[:1].upper() + palabra[1:].lower())
    return " ".join(partes)


def _clave_tablero(nombre) -> str:
    """Clave de deduplicación: normalizada, sin palabras vacías ni plural final
    («Gestión De Camas» = «Gestion Camas», «Remisiones» = «Remision»)."""
    claves = []
    for t in normalizar(str(nombre or "").replace("_", " ")).split():
        if t in _VACIAS_NOMBRE:
            continue
        if len(t) > 4 and t.endswith("es"):
            t = t[:-2]
        elif len(t) > 3 and t.endswith("s"):
            t = t[:-1]
        claves.append(t)
    return " ".join(claves)


def _agregar(grupo: dict, nombre: str) -> None:
    """Un nombre por clave: el más corto (y luego alfabético)."""
    clave = _clave_tablero(nombre)
    if not clave:
        return
    actual = grupo.get(clave)
    if actual is None or (len(nombre), nombre) < (len(actual), actual):
        grupo[clave] = nombre


def _paginas_de_modelos(router, modelos) -> set[str]:
    """Claves de las páginas (catálogo visual) de los modelos consultables."""
    claves = set()
    paginas_de = getattr(router, "pages_for_model", None)
    if not callable(paginas_de):
        return claves
    for m in modelos:
        try:
            for ctx in paginas_de(m.get("semantic_model")) or []:
                nombre = ctx.get("dashboard") if isinstance(ctx, dict) else ctx
                clave = _clave_tablero(nombre)
                if clave:
                    claves.add(clave)
        except Exception:
            continue
    return claves


def catalogo_tableros(router) -> tuple[list[str], list[str]]:
    """(datos, documentacion): tableros con datos y tableros solo documentados.

    Nombres legibles y deduplicados; en documentación no van los que ya están en
    datos, ni las páginas de un modelo consultable, ni los «DICCIONARIO»."""
    try:
        if router is None:
            return [], []
        modelos = [m for m in (getattr(router, "models", None) or []) if isinstance(m, dict)]
        datos, claves = _con_datos(modelos)
        claves |= _paginas_de_modelos(router, modelos)
        claves.discard("")
        docs = _solo_documentados(getattr(router, "_documentation_dashboards", None) or [], claves)
        return sorted(datos.values()), sorted(docs.values())
    except Exception as exc:
        logging.getLogger(__name__).warning("catalogo_tableros fallo: %s", exc)
        return [], []


def tableros_documentados(raiz_docs=None) -> list[str]:
    """Tableros con documentación .md en ``docs_tableros/`` (o ``raiz_docs``),
    sean o no consultables: nombres legibles, deduplicados y sin el prefijo
    «Tablero (de)» («TABLERO DE ATENCIONES…» -> «Atenciones Institucionales»)."""
    try:
        docs = {}
        for t in listar_tableros(raiz_docs):
            _agregar(docs, _sin_prefijo_tablero(_nombre_tablero(t.get("tablero") or t.get("source_group"))))
        return sorted(docs.values())
    except Exception as exc:
        logging.getLogger(__name__).warning("tableros_documentados fallo: %s", exc)
        return []


def _sin_prefijo_tablero(nombre: str) -> str:
    palabras = nombre.split()
    while len(palabras) > 1 and palabras[0].lower() in ("tablero", "de", "del"):
        palabras = palabras[1:]
    return " ".join(palabras) or nombre


def _con_datos(modelos: list[dict]) -> tuple[dict, set[str]]:
    """(nombres legibles por clave, claves) de los modelos consultables."""
    datos, claves = {}, set()
    for m in modelos:
        nombre = str(m.get("semantic_model") or "").strip()
        if nombre:
            _agregar(datos, _nombre_tablero(nombre))
            claves.add(_clave_tablero(nombre))
        clave = _clave_tablero(m.get("semantic_model_key") or "")
        if clave:
            claves.add(clave)
    return datos, claves


def _solo_documentados(entradas, claves: set[str]) -> dict:
    """Tableros documentados que no son un modelo consultable ni un diccionario."""
    docs = {}
    for entrada in entradas:
        try:
            nombre, grupo = entrada  # una entrada malformada se salta sola
        except (TypeError, ValueError):
            continue
        nombre = str(nombre or "").strip()
        if not nombre or nombre.upper().startswith("DICCIONARIO"):
            continue
        if _clave_tablero(nombre) in claves or _clave_tablero(grupo) in claves:
            continue
        _agregar(docs, _nombre_tablero(nombre))
    return docs
