"""
Formato de cifras en español para las respuestas (determinista, sin LLM).

- Miles con punto y decimales con coma («3.906,4»), pesos («$ 4.952.786.591»)
  y porcentajes («12,5 %»).
- La escala de un porcentaje (¿el valor crudo es 0,95 o 95?) se decide por
  columna/medida con `percent_is_fraction` (formato del modelo, fórmula de la
  medida y la serie completa), no valor a valor: 1,2258 es «122,58 %» cuando
  el resto de la columna son fracciones.
- nan / inf (división entre cero del modelo) nunca fallan: son un valor en
  blanco (`is_blank_value`) y, si hay que escribirlos, «sin dato».

`src.chatbot.response_formatter` reexporta estos nombres (API histórica).
"""
import math
import re
from statistics import median

SIN_DATO = "sin dato"

_BLANK_TEXT = {"", "blank", "none", "null"}
_NON_FINITE_TEXT = {"nan", "inf", "infinity", "infinito", "∞"}
_PERCENT_WORDS = ("%", "porcentaje", "participacion", "participación", "proporcion", "proporción")
# «* 100» / «100 *»: la medida ya entrega el porcentaje, no la fracción.
_TIMES_100_RE = re.compile(r"\*\s*100(?:[.,]0+)?(?![\d.,])|(?<![\d.,])100(?:[.,]0+)?\s*\*")
_RATIO_RE = re.compile(r"\bDIVIDE\s*\(|/", re.IGNORECASE)
# Una razón sin «* 100» puede pasar de 1 (ocupación 122 %), pero no de aquí.
_MAX_FRACTION = 10


def is_non_finite(value):
    """nan / ±inf, como número o como texto («NaN», «-Infinity», «∞»)."""
    if isinstance(value, bool):
        return False
    if isinstance(value, (int, float)):
        return not math.isfinite(value)
    if isinstance(value, str):
        return value.strip().lower().lstrip("+-") in _NON_FINITE_TEXT
    return False


def is_blank_value(value):
    """Sin valor que mostrar: None, vacío, BLANK o un número no finito."""
    if value is None or is_non_finite(value):
        return True
    return str(value).strip().lower() in _BLANK_TEXT


def _to_number(value):
    """Número finito o None (los no finitos no se pueden escribir)."""
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return value if math.isfinite(value) else None
    try:
        number = float(str(value).strip())
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None


def _group_thousands(integer_part):
    return f"{integer_part:,}".replace(",", ".")


def format_number_es(value, max_decimals=2):
    """3906.4 -> '3.906,4'; 1200 -> '1.200'; 1200.0 -> '1.200'; nan -> 'sin dato'."""
    if is_non_finite(value):
        return SIN_DATO
    number = _to_number(value)
    if number is None:
        return str(value)
    if isinstance(number, float) and number.is_integer():
        number = int(number)
    if isinstance(number, int):
        return _group_thousands(number)
    text = f"{abs(number):.{max_decimals}f}".rstrip("0").rstrip(",.")
    integer, _, decimals = text.partition(".")
    sign = "-" if number < 0 and (int(integer) or decimals) else ""
    result = sign + _group_thousands(int(integer))
    return result + ("," + decimals if decimals else "")


def format_percent_es(value, fraction=None):
    """12.5 -> '12,5 %'. Con fraction=True (0.125) se multiplica por 100; sin
    indicarlo decide el valor suelto (<= 1). Para una columna o una medida
    conocida, la escala la da `percent_is_fraction`."""
    if is_non_finite(value):
        return SIN_DATO
    number = _to_number(value)
    if number is None:
        return str(value)
    if fraction is None:
        fraction = abs(number) <= 1
    if fraction:
        number = round(number * 100, 6)
    return format_number_es(number) + " %"


def is_percent_metric(label=None, fmt=None, unit=None):
    if str(fmt or "").strip().lower() == "percent":
        return True
    haystack = f"{label or ''} {fmt or ''} {unit or ''}".lower()
    return any(word in haystack for word in _PERCENT_WORDS)


def is_currency_metric(fmt=None, unit=None):
    """Formato de dinero: «currency» (lo marca el planificador para sumas de
    MONTO/VALOR/COSTO...) o un formato de Power BI con símbolo de moneda."""
    text = f"{fmt or ''} {unit or ''}"
    return "currency" in text.lower() or "$" in text or "€" in text


def format_currency_es(value):
    """4952786591 -> '$ 4.952.786.591' (pesos sin decimales salvo montos pequeños)."""
    if is_non_finite(value):
        return SIN_DATO
    number = _to_number(value)
    if number is None:
        return str(value)
    if abs(number) >= 100:
        number = round(number)
    return "$ " + format_number_es(number)


def metric_expression(metric):
    """Fórmula conocida de la medida (la del modelo y la del plan), como texto."""
    metric = metric or {}
    keys = ("model_expression", "base_dax_expression", "dax_expression", "expression")
    return " ".join(str(metric[key]) for key in keys if metric.get(key))


def percent_is_fraction(values, fmt=None, expression=None):
    """¿Los valores crudos de un porcentaje son fracciones (0,95 = 95 %)?

    Se decide una vez para toda la columna (o para la medida de un valor
    único), en este orden: el formato de Power BI con «%» (el crudo siempre es
    fracción); todos los valores <= 1; la fórmula multiplica por 100 (ya es
    porcentaje); la mayoría de la serie es <= 1 (los mayores son más de
    100 %); la fórmula es una razón sin «* 100» y ningún valor es enorme.
    """
    if "%" in str(fmt or ""):
        return True
    numbers = [abs(n) for n in (_to_number(v) for v in values or []) if n]
    if not numbers:
        return False
    if max(numbers) <= 1:
        return True
    expression = str(expression or "")
    if _TIMES_100_RE.search(expression):
        return False
    if median(numbers) <= 1:
        return True
    return bool(_RATIO_RE.search(expression)) and max(numbers) <= _MAX_FRACTION


def format_value_es(value, label=None, fmt=None, unit=None, fraction=None):
    """Valor ya formateado para mostrar; nunca devuelve 'None' (None si está
    en blanco). `fraction`: escala del porcentaje decidida por columna o
    medida (`percent_is_fraction`); sin ella decide el valor suelto."""
    if is_blank_value(value):
        return None
    if is_currency_metric(fmt, unit) and not is_percent_metric(label, None, None):
        return format_currency_es(value)
    if is_percent_metric(label, fmt, unit):
        if fraction is None and "%" in str(fmt or ""):
            fraction = True  # con formato de Power BI '0.0%' el crudo es una fracción
        return format_percent_es(value, fraction=fraction)
    text = format_number_es(value)
    if unit and str(unit).strip().lower() not in ("number", "percent"):
        text += f" {unit}"
    return text


def series_fraction(values, label=None, fmt=None, unit=None, expression=None):
    """Escala de una columna o medida: True/False si es un porcentaje, None si
    no lo es (dinero, conteos, tiempos)."""
    if not is_percent_metric(label, fmt, unit):
        return None
    if is_currency_metric(fmt, unit) and not is_percent_metric(label, None, None):
        return None
    return percent_is_fraction(values, fmt, expression)


def format_series_es(values, label=None, fmt=None, unit=None, expression=None):
    """Una columna entera con la misma escala en todas sus filas (None en las
    que están en blanco)."""
    values = list(values or [])
    fraction = series_fraction(values, label, fmt, unit, expression)
    return [format_value_es(value, label, fmt, unit, fraction=fraction) for value in values]
