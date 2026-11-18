"""Lectura léxica de un texto DAX: referencias ``'Tabla'[Columna]`` y función que las envuelve.

No interpreta DAX: quita los literales de texto y ubica nombres. Lo usan los guardianes que revisan una
consulta antes de enviarla a Power BI (``src/dax/column_guard.py``: columnas que no existen;
``src/comun/columnas_sensibles.py``: columnas que no se pueden consultar). Vive en ``src/comun`` porque el
proveedor de Power BI, que está debajo de ``src/dax``, también revisa lo que ejecuta.
"""
from __future__ import annotations

import re

# 'Tabla con espacios'[Columna] o Tabla[Columna] (sin comillas: letras, dígitos, _).
# Tabla sin comillas pegada al corchete: «ORDER BY [__orden]» o «ASC [x]» no son tablas.
REFERENCIA_RE = re.compile(
    r"(?:'(?P<quoted>(?:[^']|'')+)'\s*|(?<![\w\]'\"\.])(?P<bare>[^\W\d]\w*))\[(?P<column>(?:[^\]]|\]\])+)\]"
)
_LITERAL_RE = re.compile(r'"(?:[^"]|"")*"')
_CORCHETE_RE = re.compile(r"\[((?:[^\]]|\]\])+)\]")
_NOMBRE_FINAL_RE = re.compile(r"([A-Za-z_][\w.]*)\s*$")


def sin_literales(dax) -> str:
    """El texto DAX con cada literal de texto reducido a ``"_"`` (``""`` si era el texto vacío): un nombre
    entre comillas no es una columna, y comparar con ``""`` no es comparar con un valor."""
    return _LITERAL_RE.sub(lambda match: '""' if match.group(0) == '""' else '"_"', str(dax or ""))


def _nombres(match) -> tuple[str, str]:
    tabla = match.group("quoted")
    tabla = tabla.replace("''", "'") if tabla is not None else match.group("bare")
    return tabla, match.group("column").replace("]]", "]")


def referencias(dax) -> list[tuple[str, str]]:
    """[(tabla, columna)] calificadas del texto DAX (sin literales de texto)."""
    return [_nombres(match) for match in REFERENCIA_RE.finditer(sin_literales(dax))]


def referencias_con_posicion(texto: str) -> list[tuple[str, str, int, int]]:
    """[(tabla, columna, inicio, fin)] de un texto ya sin literales."""
    return [(*_nombres(match), match.start(), match.end()) for match in REFERENCIA_RE.finditer(texto)]


def nombres_entre_corchetes(texto: str) -> list[str]:
    """Todo nombre ``[x]`` del texto (columnas con o sin tabla, medidas y alias)."""
    return [match.group(1).replace("]]", "]") for match in _CORCHETE_RE.finditer(texto)]


def funcion_envolvente(texto: str, posicion: int) -> tuple[str | None, int]:
    """(FUNCIÓN en mayúsculas, posición de su nombre) de la llamada que contiene ``posicion``.

    ``COUNT(T[c])`` con la posición de ``T[c]`` -> ("COUNT", 0). Sin llamada que la envuelva (o con un
    paréntesis de agrupación sin nombre): (None, -1)."""
    profundidad = 0
    indice = posicion - 1
    while indice >= 0:
        caracter = texto[indice]
        if caracter == ")":
            profundidad += 1
        elif caracter == "(":
            if profundidad == 0:
                nombre = _NOMBRE_FINAL_RE.search(texto[:indice])
                if nombre is None:
                    # Paréntesis de agrupación «(a && b)»: se sigue hacia afuera.
                    indice -= 1
                    continue
                return nombre.group(1).upper(), nombre.start(1)
            profundidad -= 1
        indice -= 1
    return None, -1
