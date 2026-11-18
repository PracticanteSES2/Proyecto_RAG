"""Valores de columnas nominales dentro de una expresión DAX (specs/017-columnas-sensibles).

Los filtros del tablero viajan dentro de la expresión del indicador («'FACTURADORES'[FACTURADOR] IN {"…",
"…"}») y el LLM los repetía al describir una opción de contrapregunta. Los valores de una columna nominal
(``FACTURADOR``, ``ASESOR``, ``Nombre_Medico``…) o sensible (``src/comun/columnas_sensibles.py``) nunca entran
al prompt de ``OptionDescriber`` ni salen en la descripción.
"""
from __future__ import annotations

import re

from src.comun.columnas_sensibles import es_nominal
from src.comun.dax_texto import REFERENCIA_RE
from src.comun.texto import normalizar

OMITIDO = "(selección del tablero)"
_LITERAL_RE = re.compile(r'"((?:[^"]|"")*)"')
_TREATAS_RE = re.compile(r"(TREATAS\s*\(\s*)\{([^}]*)\}(\s*,\s*)(?=(?:'[^']*'|\w+)\s*\[)", re.IGNORECASE)


def _nominal(match) -> bool:
    table = match.group("quoted") if match.group("quoted") is not None else match.group("bare")
    return es_nominal(match.group("column"), table)


def _fin_de_condicion(text: str, start: int) -> int:
    """Posición donde acaba la condición que empieza en `start`: la coma o el paréntesis que la cierra."""
    depth, quoted = 0, False
    for index in range(start, len(text)):
        char = text[index]
        quoted ^= char == '"'
        if quoted:
            continue
        depth += _PROFUNDIDAD.get(char, 0)
        if depth < 0 or (depth == 0 and (char == "," or text.startswith(("&&", "||"), index))):
            return index
    return len(text)


_PROFUNDIDAD = {"(": 1, "{": 1, ")": -1, "}": -1}


def _ocultar(text: str, spans, hidden: list) -> str:
    """`text` con los literales de cada tramo (inicio, fin) reemplazados; los valores quitados van a `hidden`."""
    pieces, last = [], 0
    for start, end in spans:
        if start < last:
            continue
        fragment = text[start:end]
        hidden.extend(value for value in _LITERAL_RE.findall(fragment) if value.strip())
        pieces.append(text[last:start] + _LITERAL_RE.sub(f'"{OMITIDO}"', fragment))
        last = end
    return "".join(pieces) + text[last:]


def sin_valores_nominales(expression) -> tuple[str, list]:
    """(expresión sin los valores literales comparados con columnas nominales, esos valores)."""
    text, hidden = str(expression or ""), []
    # TREATAS({"a", "b"}, T[c]): los valores van antes de la columna.
    text = _ocultar(text, [
        (match.start(2), match.end(2)) for match in _TREATAS_RE.finditer(text)
        if (target := REFERENCIA_RE.match(text, match.end())) and _nominal(target)
    ], hidden)
    # T[c] IN {"a", "b"}, T[c] = "a": los literales de esa misma condición.
    text = _ocultar(text, [
        (match.end(), _fin_de_condicion(text, match.end())) for match in REFERENCIA_RE.finditer(text) if _nominal(match)
    ], hidden)
    return text, hidden


def sin_nominales(option: dict) -> dict:
    """La opción sin valores nominales en sus expresiones; los valores quitados quedan en ``_nominal_values``
    para comprobar que la descripción no los trae. Una descripción del catálogo que cita uno de esos valores
    tampoco se usa (ni basta como descripción ni entra al prompt)."""
    clean, hidden = dict(option), []
    for key in ("dax_expression", "model_expression"):
        if option.get(key):
            clean[key], values = sin_valores_nominales(option[key])
            hidden.extend(values)
    clean["_nominal_values"] = list(dict.fromkeys(hidden))
    if clean.get("description") and cita_valor_nominal(clean["description"], clean):
        clean["description"] = None
    return clean


def _citado(value, said: set) -> bool:
    words = [word for word in normalizar(value).split() if len(word) >= 3]
    if len(words) == 1:
        return len(words[0]) >= 5 and words[0] in said
    return len([word for word in words if word in said]) >= 2


def cita_valor_nominal(text, option: dict) -> bool:
    """¿La descripción cita un valor de una columna nominal? (dos palabras de un mismo valor, o el valor
    entero si es de una sola palabra)."""
    said = set(normalizar(text).split())
    return any(_citado(value, said) for value in option.get("_nominal_values") or [])
