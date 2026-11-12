"""Guardián final del DAX: ninguna consulta sale hacia Power BI si nombra una columna que no existe en el
modelo o una columna sensible (credenciales siempre; datos personales fuera de un agregado).

Hermano de ``column_guard`` (columnas inexistentes). La clasificación vive en
``src/comun/columnas_sensibles.py`` porque el proveedor de Power BI y la caché de dominios, que están debajo de
``src/dax``, aplican la misma regla a lo que ejecutan. Aquí está lo que usa el motor de chat:

- ``revisar_dax``: error explicable (forma de ``PowerBIProvider.execute_dax``) o None si la consulta puede salir.
- ``respuesta_bloqueo``: la respuesta legible del turno (nunca el error crudo ni nombres técnicos de lo
  sensible).

El mismo control sobre un Query Plan, antes de generar su DAX, lo hace
``column_guard.GuardedQueryPlanDAXGenerator`` (``sensitive_plan_columns``).
"""
from src.comun.columnas_sensibles import MENSAJE_NEGATIVA, error_por_columnas_sensibles
from src.dax.column_guard import unknown_references

BLOQUEOS = ("unknown_columns", "sensitive_columns")


def bloqueo(details):
    """"unknown_columns" | "sensitive_columns" si ``details`` (rechazo del generador o error de la consulta)
    es un bloqueo de los guardianes; None si es otra cosa."""
    if not isinstance(details, dict):
        return None
    for key in ("reason", "error_type"):
        if details.get(key) in BLOQUEOS:
            return details[key]
    return None


def mensaje_columnas_inexistentes(missing, semantic_model=None):
    listed = ", ".join(missing[:3]) + ("…" if len(missing) > 3 else "")
    where = f"el modelo «{semantic_model}»" if semantic_model else "el modelo del tablero"
    return (
        f"No pude consultar este dato: la consulta usaría {listed}, que no existe en {where}, "
        "así que no la envié a Power BI. Puede que el tablero haya cambiado; avisa al "
        "administrador para actualizar el catálogo."
    )


def revisar_dax(dax, schema, semantic_model=None):
    """None si el DAX puede enviarse; si no, el error que se devuelve en lugar de consultarlo.

    Primero lo sensible (no se envía aunque exista) y después lo inexistente (Power BI lo rechazaría)."""
    blocked = error_por_columnas_sensibles(dax, semantic_model)
    if blocked:
        return blocked
    missing = unknown_references(dax, schema)
    if missing:
        return {
            "status": "error", "error_type": "unknown_columns",
            "unknown_columns": missing, "semantic_model": semantic_model,
            "error": mensaje_columnas_inexistentes(missing, semantic_model),
        }
    return None


def detalle_bloqueo(blocked, semantic_model=None):
    """Línea del razonamiento: qué bloqueó el guardián (el razonamiento es de diagnóstico, no la respuesta)."""
    if blocked.get("error_type") == "sensitive_columns":
        return (f"columnas sensibles ({', '.join(blocked.get('sensitive_classes') or [])}) en la consulta de "
                f"{semantic_model}: {len(blocked.get('sensitive_columns') or [])}")
    return f"columnas que no existen en {semantic_model}: {', '.join(blocked.get('unknown_columns') or [])}"


def respuesta_bloqueo(plan, details, stage):
    """Respuesta legible (nunca el error crudo) cuando el plan o su DAX nombra columnas que no existen en el
    modelo o que el asistente no entrega."""
    if bloqueo(details) == "sensitive_columns":
        return {
            "status": "unsupported_filter", "route": "powerbi", "stage": stage,
            "privacy_block": True, "answer": MENSAJE_NEGATIVA,
            "details": {
                "status": "unsupported_filter", "reason": "sensitive_columns",
                "explanation": MENSAJE_NEGATIVA,
            },
        }
    missing = details.get("unknown_columns") or []
    semantic_model = (plan or {}).get("semantic_model")
    temporal = any(
        item.get("type") == "date_range" and f"{item.get('table')}[{item.get('column')}]" in missing
        for item in (plan or {}).get("filters") or []
    )
    explanation = mensaje_columnas_inexistentes(missing, semantic_model)
    if temporal:
        explanation = (
            "Identifiqué la métrica, pero no encontré en su modelo una fecha con la que aplicar "
            "ese período (" + ", ".join(missing) + " no existe en «" + str(semantic_model)
            + "»), así que no consulté Power BI. Prueba sin período o con otro indicador."
        )
    return {
        "status": "unsupported_filter", "route": "powerbi", "stage": stage,
        "query_plan": plan, "details": {
            "status": "unsupported_filter",
            "reason": "date_dimension_not_found_in_report" if temporal
            else "requested_dimension_not_found_in_report",
            "explanation": explanation, "unknown_columns": missing,
        },
        "answer": explanation,
    }
