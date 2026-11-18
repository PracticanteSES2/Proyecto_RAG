"""
Texto de un rechazo del plan (status «unsupported_filter»), sin LLM.

El motor identifica el indicador pero no puede aplicar algo de la pregunta. La
respuesta nombra, en lenguaje de negocio, QUÉ no se pudo aplicar (indicador,
dimensión y valor, o el periodo) y qué puede hacer la persona; nunca un
consejo que repita lo que ya pidió («Prueba con un año o un mes» tras pedir
un mes). Todo sale de `result["details"]`, que el plan ya trae.

Lo usa `backend/app/services/presentacion.py`.
"""
import logging

from src.chatbot.business_terms import column_business_name, dictionary_for
from src.chatbot.tabla_respuesta import READABLE_LABEL_RE
from src.comun.texto import espacios_simples as _plain

logger = logging.getLogger(__name__)

POWERBI_NO_DISPONIBLE = (
    "Identifiqué la métrica, pero no pude consultar Power BI para verificar el filtro "
    "solicitado. Revisa que Power BI esté disponible e intenta de nuevo."
)


def _metric_of(result, details):
    """Indicador identificado: el del resultado, el de la resolución o el del plan."""
    for holder in (result, details):
        plan = holder.get("query_plan") or {}
        resolution = holder.get("metric_resolution") or {}
        for metric in (plan.get("metric"), resolution.get("metric")):
            if isinstance(metric, dict) and metric.get("label"):
                return metric
    label = result.get("metric")
    return {"label": label} if label and isinstance(label, str) else {}


def _lead(metric):
    label = _plain(metric.get("label"))
    return f"Identifiqué el indicador **{label}**, pero" if label else "Identifiqué el indicador, pero"


def dimension_name(dimension, metric=None):
    """Nombre de negocio de una dimensión {table, column, label}: el del
    diccionario del tablero («servicio» para HSUNOMBRE), su etiqueta o la
    columna (en minúsculas si es una palabra legible)."""
    if not isinstance(dimension, dict):
        return _plain(dimension)
    column = _plain(dimension.get("column"))
    name = None
    if column and metric:
        try:  # el diccionario se lee de disco una vez (lru_cache); sin él queda la etiqueta
            name = column_business_name(dictionary_for(metric), dimension.get("table"), column)
        except OSError:
            logger.debug("Sin diccionario del tablero para %s", column, exc_info=True)
    name = _plain(name or dimension.get("label") or dimension.get("concept") or column)
    return name.lower() if READABLE_LABEL_RE.match(name) else name


def _valor_no_encontrado(result, details, metric):
    value = _plain(details.get("requested_value"))
    dimension = dimension_name(details.get("dimension"), metric)
    label = _plain(metric.get("label"))
    if not value and not dimension:
        return f"{_lead(metric)} no encontré en ese tablero el valor por el que quieres filtrar."
    what = f"«{value}»" if value else "ese valor"
    where = f" entre los valores de {dimension}" if dimension else ""
    text = f"{_lead(metric)} {what} no aparece{where} en ese tablero."
    if dimension:
        listing = f"«{label} por {dimension}»" if label else f"el indicador por {dimension}"
        text += f" Escríbelo como aparece en el tablero o pide {listing} para ver los valores que hay."
    return text


def _fecha_no_encontrada(result, details, metric):
    if details.get("explanation"):
        return details["explanation"]
    period = _plain(details.get("requested_period"))
    board = _plain(details.get("semantic_model") or result.get("semantic_model"))
    where = f"su tablero ({board})" if board else "su tablero"
    what = f"filtrar «{period}»" if period else "aplicar ese periodo"
    return (f"{_lead(metric)} {where} no tiene una fecha con la que {what}. "
            "Puedo darte el valor sin periodo, tal como lo muestra el tablero: pídelo sin la fecha.")


def _dimension_no_encontrada(result, details, metric):
    if details.get("explanation"):
        return details["explanation"]
    requested = _plain(details.get("requested_dimension"))
    what = f"por «{requested}»" if requested else "por la dimensión que pides"
    return f"{_lead(metric)} en ese tablero no se puede desglosar ni filtrar {what}."


def _proporcion_sin_parte(result, details, metric):
    return (f"{_lead(metric)} para calcular una proporción necesito saber de qué parte: indica el valor "
            "(por ejemplo un servicio, un estado o una aseguradora).")


_POR_MOTIVO = {
    "requested_value_not_found": _valor_no_encontrado,
    "date_dimension_not_found_in_report": _fecha_no_encontrada,
    "requested_dimension_not_found_in_report": _dimension_no_encontrada,
    "share_requires_dimension_value": _proporcion_sin_parte,
}


def texto_rechazo(result):
    """Texto para el usuario de un resultado «unsupported_filter»."""
    result = result or {}
    details = result.get("details") or {}
    if result.get("powerbi_unavailable") or details.get("domain_error"):
        return POWERBI_NO_DISPONIBLE
    metric = _metric_of(result, details)
    redactar = _POR_MOTIVO.get(details.get("reason"))
    if redactar:
        return redactar(result, details, metric)
    if details.get("explanation"):
        return details["explanation"]
    return f"{_lead(metric)} no pude aplicar uno de los filtros o desgloses que pides en ese tablero."
