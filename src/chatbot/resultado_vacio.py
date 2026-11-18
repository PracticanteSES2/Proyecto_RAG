"""
Redacción de un resultado sin datos (determinista, sin LLM).

Una consulta que no devuelve valor puede significar tres cosas distintas, y la
respuesta las distingue con lo que el resultado ya trae:

- **cero**: el indicador es un conteo y no hay registros que contar
  («**EN TRANSICION**: **0**»);
- **fuera del periodo con datos**: el periodo pedido empieza después del
  último dato (`data_until`); se dice hasta qué fecha hay datos;
- **sin datos en ningún periodo** con esos filtros (`data_until_none`).

El cuarto caso, «ese valor no existe en el tablero», no llega aquí: el plan lo
rechaza antes de consultar y lo redacta `src.chatbot.rechazos`.

`src.chatbot.response_formatter` reexporta `empty_result_sentence` y
`format_empty_result` (API histórica).
"""
import re
from datetime import date, datetime

from src.chatbot.alcance_respuesta import categorical_phrases, period_is_past, period_of, scope_text
from src.chatbot.formato_numerico import SIN_DATO, is_non_finite
from src.comun.texto import plegar

EMPTY_RESULT_MESSAGE = "No hay datos para esos filtros."
ZERO_NOTE = "El tablero no trae ningún registro para ese conteo, por eso es cero."
NOT_COMPUTABLE_NOTE = "El tablero no puede calcular este indicador con esos filtros (división entre cero)."

_COUNT_EXPR_RE = re.compile(
    r"\b(?:DISTINCTCOUNT(?:NOBLANK)?|COUNT|COUNTA|COUNTX|COUNTAX|COUNTROWS)\s*\(", re.IGNORECASE)
# Con otra operación encima del conteo (razón, promedio, suma) el vacío no es un cero.
_NOT_ONLY_COUNT_RE = re.compile(
    r"\b(?:DIVIDE|AVERAGE\w*|MEDIAN\w*|PERCENTILE\w*|SUM|SUMX|MIN|MINX|MAX|MAXX)\s*\(|/|\[[^\]]+\]\s*[-+*]|[-+*]\s*\[",
    re.IGNORECASE,
)
_COUNT_AGGREGATIONS = {"count", "distinctcount", "countrows", "counta", "countnonnull", "dcount"}


def is_count_metric(metric):
    """¿El indicador cuenta registros (COUNT, DISTINCTCOUNT, COUNTROWS)? Con
    la fórmula del modelo si el plan solo trae la referencia («[PAC_ACT]»)."""
    metric = metric or {}
    for key in ("model_expression", "dax_expression", "expression"):
        # Sin los literales: «CONSULTA/URGENCIAS» o «BLOQUEAR - UCI» no son operaciones.
        expression = re.sub(r'"[^"]*"', '""', str(metric.get(key) or ""))
        if _COUNT_EXPR_RE.search(expression):
            return not _NOT_ONLY_COUNT_RE.search(expression)
        if expression and not re.fullmatch(r"\s*\[[^\]]+\]\s*", expression):
            return False
    return plegar(metric.get("aggregation") or "") in _COUNT_AGGREGATIONS


def _date_es(value):
    """«2026-09-30» / date → «30/09/2026» (None si no es una fecha)."""
    if isinstance(value, datetime):
        value = value.date()
    if not isinstance(value, date):
        try:
            value = date.fromisoformat(str(value)[:10])
        except (TypeError, ValueError):
            return None
    return value.strftime("%d/%m/%Y")


def _is_zero_count(result, plan):
    if result.get("data_until") or result.get("data_until_none"):
        return False
    if plan.get("mode") == "grouped" or result.get("group_by") or plan.get("group_by"):
        return False
    return is_count_metric(plan.get("metric"))


def not_computable_sentence(result, scope):
    """Valor único que el tablero no puede calcular (nan / inf), o None."""
    if not is_non_finite(result.get("value")):
        return None
    label = result.get("metric") or ((result.get("query_plan") or {}).get("metric") or {}).get("label")
    head = f"**{label}**" if label else "El indicador"
    return f"{head}{' ' + scope if scope else ''}: {SIN_DATO}. {NOT_COMPUTABLE_NOTE}"


def empty_scalar_sentence(result, scope):
    """Frase de un valor único sin dato dentro de una respuesta de éxito:
    incalculable, cero, sin datos (con indicador y periodo) o el genérico."""
    plan = result.get("query_plan") or {}
    explained = scope or result.get("data_until") or (result.get("metric") and _is_zero_count(result, plan))
    return (
        not_computable_sentence(result, scope)
        or (empty_result_sentence(result) if explained else EMPTY_RESULT_MESSAGE)
    )


def empty_result_sentence(result):
    """Frase de un resultado SIN DATOS: un conteo sin registros es cero; en
    los demás casos dice qué indicador y qué periodo no tienen datos y, si se
    conoce, hasta qué fecha trae datos la fuente («No hay datos de **Total
    Egresos** en octubre de 2026 (mes pasado): ese periodo es posterior al
    último dato. La fuente tiene datos hasta el 30/09/2026.»). Sin indicador
    ni periodo queda el mensaje genérico. Nunca una tabla vacía sin
    explicación."""
    from src.chatbot.response_formatter import _lead_scalar

    result = result or {}
    plan = result.get("query_plan") or {}
    filters = result.get("filters") or plan.get("filters") or []
    label = result.get("metric") or (plan.get("metric") or {}).get("label")
    categories = categorical_phrases(filters)
    scope = scope_text(period_of(filters, plan), categories)
    if label and _is_zero_count(result, plan):
        lead = _lead_scalar(label, "0", scope, period_is_past(plan))
        return f"{lead}{'' if lead.endswith('.') else '.'} {ZERO_NOTE}"
    until = _date_es(result.get("data_until"))
    text = _no_data_head(label, scope, ": ese periodo es posterior al último dato." if until else ".")
    if until:
        text += f" {'Con esos filtros, la' if categories else 'La'} fuente tiene datos hasta el {until}."
    elif result.get("data_until_none"):
        text += " La fuente no tiene datos para ningún periodo con esos filtros."
    return text


def _no_data_head(label, scope, end):
    """«No hay datos de **X** en octubre de 2026» + `end` (o el genérico)."""
    if label and scope:
        return f"No hay datos de **{label}** {scope}{end}"
    if label:
        return f"No hay datos de **{label}** para esos filtros{end}"
    if scope:
        return f"No hay datos {scope}{end}"
    return EMPTY_RESULT_MESSAGE


def format_empty_result(result):
    """Respuesta completa de un resultado vacío (status «empty_result»): la
    frase, la línea de filtros, lo que no se pudo aplicar y las notas."""
    from src.chatbot.response_formatter import format_filters_line, format_unapplied_line

    plan = (result or {}).get("query_plan") or {}
    lines = [empty_result_sentence(result)]
    footer = [
        part for part in (
            format_filters_line(result.get("filters") or plan.get("filters")),
            format_unapplied_line(result.get("unapplied_terms") or plan.get("unapplied_terms")),
        ) if part
    ]
    if footer:
        lines.append(". ".join(footer) + ".")
    return "\n\n".join(lines)
