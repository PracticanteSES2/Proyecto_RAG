"""
Cálculo propio de una respuesta: la diferencia entre dos cifras (determinista, sin LLM).

El asistente solo resta dos cifras que el tablero dio para el MISMO indicador con los
MISMOS filtros, cambiando únicamente el periodo («compáralo con el año pasado»). La
frase nombra los dos periodos y la unidad: «Diferencia de octubre 2026 frente a
octubre 2025: +2 camas (+25,0 %).» Un porcentaje se resta en puntos porcentuales,
con la escala de la medida (`formato_numerico.series_fraction`). Si las cifras no son
comparables, o una no se pudo calcular, no hay diferencia: no se inventa una cifra.

El motor deja la nota «Diferencia: ...» en el plan; `labelled_variation_notes` la
cambia por la frase rotulada o la quita.
"""
from src.chatbot.alcance_respuesta import is_temporal_filter, period_of
from src.chatbot.formato_numerico import (
    _to_number,
    format_currency_es,
    format_number_es,
    is_currency_metric,
    is_non_finite,
    metric_expression,
    series_fraction,
)

VARIATION_NOTE_PREFIX = "Diferencia:"


def _plain(text):
    return " ".join(str(text or "").split())


def _filter_key(item):
    values = item.get("values") if item.get("value") in (None, "") else [item.get("value")]
    return (
        _plain(item.get("table")).lower(), _plain(item.get("column") or item.get("concept")).lower(),
        tuple(sorted(_plain(value) for value in values or [])), bool(item.get("negated")),
    )


def _signature(plan):
    """(indicador, filtros que no son el periodo) de un plan."""
    metric = (plan or {}).get("metric") or {}
    indicator = metric.get("metric_id") or _plain(metric.get("label")).lower()
    filters = (plan or {}).get("filters") or []
    return indicator, tuple(sorted(_filter_key(f) for f in filters if not is_temporal_filter(f)))


def comparable_plans(plans):
    """¿Los planes miden el mismo indicador con los mismos filtros salvo el periodo?"""
    signatures = {_signature(plan) for plan in plans or []}
    return len(signatures) == 1 and all(indicator for indicator, _ in signatures)


def _count_text(size, unit):
    """Cifra de la diferencia con su unidad concordada (tiempos con un decimal)."""
    if not unit:
        return format_number_es(size)
    from src.chatbot.business_terms import TIME_UNITS, fold, unit_word

    if fold(unit) in TIME_UNITS:
        size = round(size, 1)
        return f"{format_number_es(size, max_decimals=1)} {unit_word(unit, size)}"
    return f"{format_number_es(size)} {unit_word(unit, size)}"


def _amount(diff, other, unit, fmt, fraction):
    sign = "+" if diff > 0 else ("−" if diff < 0 else "")
    size = abs(diff)
    if fraction is not None:  # porcentaje: puntos porcentuales, sin «% de variación»
        return f"{sign}{format_number_es(size * 100 if fraction else size)} puntos porcentuales"
    text = sign + (format_currency_es(size) if is_currency_metric(fmt) else _count_text(size, unit))
    if other:
        text += f" ({sign}{format_number_es(size / abs(other) * 100, 1)} %)"
    return text


def variation_sentence(values, periods, label=None, fmt=None, unit=None, expression=None):
    """«Diferencia de <periodo 1> frente a <periodo 2>: <cifra y unidad>.» o None si
    no son dos cifras calculables con sus dos periodos."""
    numbers = [_to_number(value) for value in values or []]
    if len(numbers) != 2 or len(periods or []) != 2 or not all(periods):
        return None
    if any(number is None or is_non_finite(number) for number in numbers):
        return None
    current, other = numbers
    fraction = series_fraction(numbers, label, fmt, expression=expression)
    amount = _amount(current - other, other, unit, fmt, fraction)
    return f"Diferencia de {_plain(periods[0])} frente a {_plain(periods[1])}: {amount}."


def _dicts(items):
    return [item for item in items or [] if isinstance(item, dict)]


def variation_of(result, plan, unit=None):
    """Frase de la diferencia de una comparación de dos periodos del resultado
    (`query_plans` y `measures` del motor), o None. `unit`: la del indicador."""
    plans, measures = _dicts(result.get("query_plans")), _dicts(result.get("measures"))
    if len(plans) != 2 or len(measures) != 2 or not comparable_plans(plans):
        return None
    metric = plan.get("metric") or {}
    return variation_sentence(
        [m.get("value") for m in measures], [period_of(p.get("filters"), {}) for p in plans],
        metric.get("label"), measures[0].get("format"), unit, metric_expression(metric),
    )

def labelled_variation_notes(notes, sentence):
    """Las notas con la diferencia del motor cambiada por `sentence` (o quitada)."""
    out = []
    for note in notes:
        if note.startswith(VARIATION_NOTE_PREFIX):
            if sentence and sentence not in out:
                out.append(sentence)
            continue
        out.append(note)
    return out
