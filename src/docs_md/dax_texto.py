"""
Frase en español de lo que calcula una expresión DAX sencilla, sin interpretar el negocio.

    describir("SUM(T[DIAS])/SUM(T[EGRESOS])")
    -> "Calcula la división de la suma de la columna DIAS de T entre la suma de la columna EGRESOS de T."

Solo traduce lo que se lee literalmente en la fórmula (agregaciones, divisiones, sumas, restas,
productos, CALCULATE, DIVIDE, IFERROR y medidas citadas). Lo demás se resume con las funciones y las
tablas que usa: nunca se inventa un significado. La frase no lleva corchetes para que el diccionario
(`diccionario.conocimiento_md`) la pueda heredar completa como descripción de la medida.
"""

from __future__ import annotations

import re

_AGREGACIONES = {
    "SUM": "la suma de la columna {c} de {t}",
    "AVERAGE": "el promedio de la columna {c} de {t}",
    "MIN": "el mínimo de la columna {c} de {t}",
    "MAX": "el máximo de la columna {c} de {t}",
    "COUNT": "el conteo de valores de la columna {c} de {t}",
    "COUNTA": "el conteo de valores no vacíos de la columna {c} de {t}",
    "DISTINCTCOUNT": "el conteo de valores distintos de la columna {c} de {t}",
}
_REF = r"'?(?P<t>[^'\[\]()]+?)'?\[(?P<c>[^\[\]]+)\]"
_AGREGACION_RE = re.compile(r"(?P<f>[A-Za-z]+)\s*\(\s*" + _REF + r"\s*\)")
_FILAS_RE = re.compile(r"COUNTROWS\s*\(\s*'?(?P<t>[^'()\[\]]+?)'?\s*\)", re.I)
# Prefijo opcional: nombre de tabla entre comillas o identificador (sin cifras ni operadores delante).
_MEDIDA_RE = re.compile(r"(?:'[^']+'|[^\W\d]\w*)?\[(?P<m>[^\[\]]+)\]")
_NUMERO_RE = re.compile(r"-?\d+(?:\.\d+)?")
_LLAMADA_RE = re.compile(r"(?P<f>[A-Za-z][A-Za-z0-9_.]*)\s*\((?P<args>.*)\)", re.S)
_FUNCION_RE = re.compile(r"\b([A-Za-z][A-Za-z0-9_.]*)\s*\(")
_NO_FUNCIONES = {"VAR", "RETURN", "IN", "NOT"}
_OPERADORES = {"+": "{a} más {b}", "-": "{a} menos {b}", "*": "{a} por {b}", "/": "la división de {a} entre {b}"}


def _niveles(texto: str):
    """(índice, carácter) de los caracteres fuera de paréntesis, corchetes y comillas."""
    nivel, comilla = 0, ""
    for i, c in enumerate(texto):
        if comilla:
            if c == comilla:
                comilla = ""
            continue
        if c in "\"'":
            comilla = c
        elif c in "([{":
            nivel += 1
        elif c in ")]}":
            nivel -= 1
        elif nivel == 0:
            yield i, c


def _cierre(texto: str, inicio: int) -> int:
    """Índice del paréntesis que cierra el que se abre en `inicio` (-1 si no cierra)."""
    nivel, comilla = 0, ""
    for i in range(inicio, len(texto)):
        c = texto[i]
        if comilla:
            if c == comilla:
                comilla = ""
        elif c in "\"'":
            comilla = c
        elif c == "(":
            nivel += 1
        elif c == ")":
            nivel -= 1
            if nivel == 0:
                return i
    return -1


def _sin_parentesis(texto: str) -> str:
    texto = texto.strip()
    while texto.startswith("(") and _cierre(texto, 0) == len(texto) - 1:
        texto = texto[1:-1].strip()
    return texto


def _partir(texto: str, operadores: str) -> tuple[str, str, str] | None:
    """Parte por el último operador de primer nivel (asociación por la izquierda)."""
    corte = None
    for i, c in _niveles(texto):
        if c in operadores and i > 0 and texto[:i].strip() and texto[:i].rstrip()[-1] not in "+-*/(,":
            corte = i
    if corte is None:
        return None
    return texto[:corte].strip(), texto[corte], texto[corte + 1:].strip()


def _argumentos(texto: str) -> list[str]:
    partes, inicio = [], 0
    for i, c in _niveles(texto):
        if c == ",":
            partes.append(texto[inicio:i].strip())
            inicio = i + 1
    partes.append(texto[inicio:].strip())
    return partes


def _dividir(args: list[str], medidas: set[str]) -> str | None:
    a, b = _frase(args[0], medidas), _frase(args[1], medidas)
    alterno = _frase(args[2], medidas) if len(args) == 3 else ""
    if not (a and b) or alterno is None:
        return None
    return _OPERADORES["/"].format(a=a, b=b) + (f" ({alterno} si el divisor es cero o vacío)" if alterno else "")


def _si_error(args: list[str], medidas: set[str]) -> str | None:
    a = _frase(args[0], medidas)
    return f"{a} ({args[1]} si hay error)" if a and _NUMERO_RE.fullmatch(args[1]) else None


def _con_filtros(args: list[str], medidas: set[str]) -> str | None:
    a = _frase(args[0], medidas)
    return f"{a}, con los filtros de la fórmula" if a else None


# función -> (argumentos mínimos, argumentos máximos, traductor)
_LLAMADAS = {"DIVIDE": (2, 3, _dividir), "IFERROR": (2, 2, _si_error), "CALCULATE": (2, 99, _con_filtros)}


def _llamada(texto: str, medidas: set[str]) -> str | None:
    m = _LLAMADA_RE.fullmatch(texto)
    if not m or _cierre(texto, texto.index("(")) != len(texto) - 1:  # «F(a) / G(b)» no es una sola llamada
        return None
    minimo, maximo, traducir = _LLAMADAS.get(m.group("f").upper(), (0, -1, None))
    args = _argumentos(m.group("args"))
    return traducir(args, medidas) if minimo <= len(args) <= maximo else None


def _atomo(texto: str, medidas: set[str]) -> str | None:
    """Número, agregación de una columna, conteo de filas o medida citada."""
    if _NUMERO_RE.fullmatch(texto):
        return texto.replace(".", ",")
    m = _AGREGACION_RE.fullmatch(texto)
    if m and m.group("f").upper() in _AGREGACIONES:
        return _AGREGACIONES[m.group("f").upper()].format(c=m.group("c"), t=m.group("t").strip())
    m = _FILAS_RE.fullmatch(texto)
    if m:
        return f"el número de filas de {m.group('t').strip()}"
    m = _MEDIDA_RE.fullmatch(texto)
    return f"la medida {m.group('m')}" if m and m.group("m") in medidas else None


def _factor(texto: str, medidas: set[str]) -> str | None:
    """Operando de un producto o división: una suma o resta va entre paréntesis para no cambiar el orden."""
    frase = _frase(texto, medidas)
    return f"({frase})" if frase and _partir(_sin_parentesis(texto), "+-") else frase


def _operacion(texto: str, medidas: set[str]) -> str | None:
    for operadores in ("+-", "*/"):
        partes = _partir(texto, operadores)
        if partes:
            operando = _frase if operadores == "+-" else _factor
            a, b = operando(partes[0], medidas), operando(partes[2], medidas)
            return _OPERADORES[partes[1]].format(a=a, b=b) if a and b else None
    return None


def _frase(texto: str, medidas: set[str]) -> str | None:
    texto = _sin_parentesis(texto)
    if not texto:
        return None
    return _atomo(texto, medidas) or _llamada(texto, medidas) or _operacion(texto, medidas)


def _lista(items: list[str]) -> str:
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " y " + items[-1]


def _parte(prefijo: str, singular: str, plural: str, items: list[str], maximo: int) -> list[str]:
    return [f"{prefijo} {singular if len(items) == 1 else plural} {_lista(items[:maximo])}"] if items else []


def _resumen(dax: str, medidas: set[str], tablas: list[str]) -> str:
    sin_cadenas = re.sub(r'"[^"]*"', '""', dax)
    funciones = list(dict.fromkeys(f.upper() for f in _FUNCION_RE.findall(sin_cadenas) if f.upper() not in _NO_FUNCIONES))
    usadas = [t for t in tablas if re.search(r"(?<![\w'])'?" + re.escape(t) + r"'?\s*[\[,)]", sin_cadenas)]
    citadas = [m for m in dict.fromkeys(re.findall(r"\[([^\[\]]+)\]", sin_cadenas)) if m in medidas]
    partes = (_parte("con", "la función", "las funciones", funciones, 8) + _parte("sobre", "la tabla", "las tablas", usadas, 6)
              + _parte("a partir de", "la medida", "las medidas", citadas, 6))
    return ("Cálculo compuesto " + " ".join(partes)).strip() + "."

def describir(dax: str | None, medidas=(), tablas=()) -> str:
    """Frase (terminada en punto, sin corchetes) de lo que calcula `dax`; cadena vacía si no hay fórmula.
    `medidas` y `tablas` son los nombres del modelo, para reconocer las referencias."""
    texto = re.sub(r"\s+", " ", str(dax or "")).strip()
    if not texto:
        return ""
    conocidas = set(medidas)
    if texto.upper() == "BLANK()":
        return "Devuelve siempre vacío (BLANK); no calcula nada."
    if _NUMERO_RE.fullmatch(texto):
        return f"Valor fijo {texto.replace('.', ',')}."
    frase = _frase(texto, conocidas)
    if frase:
        return f"Calcula {frase}."
    return _resumen(texto, conocidas, list(tablas))
