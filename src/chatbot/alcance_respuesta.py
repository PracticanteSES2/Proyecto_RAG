"""
Alcance de una respuesta numérica en español: periodo y filtros de categoría
(determinista, sin LLM).

«en lo que va de octubre de 2026, con servicio URGENCIAS»: lo usan la frase
inicial de la respuesta (`response_formatter`), los vacíos (`resultado_vacio`) y
la diferencia entre periodos (`variacion`). `src.chatbot.response_formatter`
reexporta `format_period_es` y `period_phrase_es` (API histórica).
"""
import re

from src.chatbot.formato_numerico import is_blank_value

MONTHS = {
    1: "enero", 2: "febrero", 3: "marzo", 4: "abril", 5: "mayo", 6: "junio",
    7: "julio", 8: "agosto", 9: "septiembre", 10: "octubre", 11: "noviembre", 12: "diciembre",
}
_MONTH_YEAR_RE = re.compile(r"\b(" + "|".join(MONTHS.values()) + r") (\d{4})\b")


def _plain(text):
    return " ".join(str(text or "").split())


def capitalize(text):
    return text[:1].upper() + text[1:] if text else text


def format_period_es(item):
    """Periodo de un filtro temporal en español: «enero–marzo 2025», «2026 hasta hoy»."""
    if item.get("label"):
        return str(item["label"])
    month = item.get("month_name") or MONTHS.get(item.get("month"))
    return " ".join(str(p) for p in (month, item.get("year")) if p)


def period_phrase_es(label):
    """Periodo para la frase inicial: «octubre 2026 hasta hoy» -> «en lo que va
    de octubre de 2026»; «enero–marzo 2025» -> «de enero a marzo de 2025»;
    «septiembre 2026 (mes pasado)» -> «en septiembre de 2026 (mes pasado)»."""
    text = _plain(label)
    if not text:
        return ""
    suffix = ""
    match = re.match(r"^(.*?)\s*(\([^()]*\))$", text)
    if match and match.group(1):
        text, suffix = match.group(1), " " + match.group(2)
    return _period_phrase(_MONTH_YEAR_RE.sub(r"\1 de \2", text)) + suffix


def _range_phrase(text):
    """«2025–2026» -> «de 2025 a 2026»; «1–15 de enero» -> «del 1 al 15 de enero»."""
    first, _, second = text.partition("–")
    if re.fullmatch(r"\d{4}", first) and re.fullmatch(r"\d{4}", second):
        return f"de {first} a {second}"
    if first[:1].isdigit() and second[:1].isdigit():
        return f"del {first} al {second}"
    if first[:1].isdigit() or not second:
        return f"en {text}"
    return f"de {first} a {second}"


def _period_phrase(text):
    if text.startswith("desde "):
        return text
    if text.endswith(" hasta hoy"):
        return f"en lo que va de {text[:-len(' hasta hoy')]}"
    if "–" in text:
        return _range_phrase(text)
    if text[:1].isdigit() and " de " in text:
        return f"el {text}"
    if text.startswith("semana "):
        return f"la {text}"
    return f"en {text}"


def is_temporal_filter(item):
    return (
        item.get("type") in ("date_range", "temporal_set")
        or bool(item.get("temporal"))
        or str(item.get("source") or "") == "query_plan_temporal"
    )


def period_of(filters, plan):
    """Etiqueta del periodo de los filtros (o del plan), «» si no hay."""
    for item in filters or []:
        if is_temporal_filter(item):
            label = format_period_es(item) if item.get("type") != "temporal_set" else item.get("label")
            if label:
                return label
    period = plan.get("period") or {}
    return period.get("label") or ""


def period_is_past(plan):
    """True si el periodo de la consulta ya terminó (para «hubo»)."""
    period = plan.get("period") or {}
    end, today = period.get("end"), period.get("today")
    if not end or not today:
        return False
    return str(end) <= str(today)


def categorical_phrases(filters):
    """[«servicio URGENCIAS», «aseguradora SURA o NUEVA EPS»]."""
    phrases = [_filter_phrase(item) for item in filters or [] if not is_temporal_filter(item)]
    return list(dict.fromkeys(phrase for phrase in phrases if phrase))


def _filter_phrase(item):
    """«servicio URGENCIAS», «sin contar aseguradora SURA» o None si no tiene valores."""
    values = item.get("values") if item.get("value") in (None, "") else [item.get("value")]
    values = [_plain(value) for value in values or [] if not is_blank_value(value)]
    if not values:
        return None
    joined = values[0] if len(values) == 1 else ", ".join(values[:-1]) + " o " + values[-1]
    concept = _plain(item.get("concept"))
    phrase = f"{concept.lower()} {joined}" if concept else joined
    return f"sin contar {phrase}" if item.get("negated") else phrase


def scope_text(period, categories):
    """«en enero de 2026, con servicio URGENCIAS» (cualquiera puede faltar)."""
    parts = []
    if period:
        parts.append(period_phrase_es(period))
    positive = [item for item in categories or [] if not item.startswith("sin contar ")]
    if positive:
        parts.append("con " + " y ".join(positive))
    parts.extend(item for item in categories or [] if item.startswith("sin contar "))
    return ", ".join(parts)
