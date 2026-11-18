"""Enganche del portero con el motor (``QueryEngine._portero_turn``): decide si
el portero puede actuar en este turno, arma el resultado y cuida la memoria de
la conversación. Extraído de ``query_engine`` (spec 015).

Con una contrapregunta o un plan pendientes el portero solo atiende lo
inequívoco (límites del asistente y charla larga; ver ``portero.clasificar``) y
NO toca el estado del motor; el resultado lleva ``conserva_contrapregunta=True``
para que la capa de sesión no la olvide al cerrar el turno.
"""

from __future__ import annotations

import logging

# Mismo registro que el motor: operación y pruebas vigilan ahí los fallos del portero.
_LOG = logging.getLogger("src.chatbot.query_engine")

# Añadir a la respuesta «la pregunta anterior sigue pendiente». Con sesión (spec 008)
# ``EstadoConversacion.cerrar_turno`` respeta ``conserva_contrapregunta``, también desde
# app.py; solo el camino sin sesión de ``reset_if_finished`` (Streamlit, congelado) hace
# ``engine.reset()`` y olvidaría la pregunta. Queda apagado hasta retirar ese camino.
AVISAR_PENDIENTE = False


def hay_pendiente(engine) -> bool:
    """¿Hay una contrapregunta o un plan esperando la respuesta del usuario?"""
    state = getattr(getattr(engine, "conversation_manager", None), "state", None)
    return (
        getattr(engine, "_pending_query_plan", None) is not None
        or getattr(engine, "_pending_dashboard_clarification", None) is not None
        or getattr(engine, "_pending_master_metric", None) is not None
        or bool(getattr(state, "awaiting_clarification", False))
    )


def atender(engine, message, text, root):
    """Respuesta fija del portero, o None (flujo normal). Cualquier fallo deja
    el turno en el flujo normal: el portero nunca tumba el turno."""
    if getattr(engine, "_applying_deferred", None):
        return None
    try:
        from src.chatbot import portero

        pendiente = hay_pendiente(engine)
        vocabulary, similarity, datos, documentacion = engine._portero_resources(root)
        # Charla sobre el normalizado; límites y alcance sobre el original (arepas → áreas).
        found = portero.clasificar(text, vocabulary, similarity, original=message, pendiente=pendiente)
        if found is None:
            return None
        titulo, lineas, result, rechazo = portero.turno(
            found, portero.responder(found, datos, documentacion,
                                     pendiente=pendiente and AVISAR_PENDIENTE), message)
        if pendiente:
            result["conserva_contrapregunta"] = True
            lineas = [*lineas, "la contrapregunta pendiente se conserva"]
        result = engine._traced("question", message, lambda: (engine._think(titulo, *lineas), result)[1])
        if rechazo and not pendiente and not portero.es_limite(found):
            # Como la ruta out_of_scope del flujo normal: otro tema corta el seguimiento.
            # Un límite («expórtame eso») no es otro tema: la consulta anterior sigue viva.
            engine._turn_interpretation = engine._deferred_context_message = None
            engine._remember_success(result)
            engine._record_turn(text, result, via="texto")
        return result
    except Exception as exc:
        # Solo tipo y mensaje de la excepción: nunca el texto del usuario.
        _LOG.warning("Portero desactivado en este turno (%s: %s); sigue el flujo normal",
                     type(exc).__name__, exc, exc_info=False)
        return None
