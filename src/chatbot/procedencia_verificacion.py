"""Verificación automática de la procedencia (specs/016-procedencia-dato): ¿el tablero muestra esta cifra?

    verificar(result, origen, nivel, filtros, consultar=None)
    -> {"estado": "coincide" | "difiere" | "no_verificada", "valor_tablero": "87,0 %" | None, "detalle": frase}
       o None si la verificación está apagada (`PROCEDENCIA_VERIFICAR=0`).

«Lo que muestra el visual» es el indicador con los filtros del informe, la página y el visual (ya van en la
expresión del indicador del plan) más SOLO los filtros de la pregunta que el usuario puede reproducir (enlace
o segmentador):

- Ruta exacta: esa consulta es la que ya se ejecutó → `coincide` sin consultar nada más.
- La pregunta trae filtros que no se pueden poner con clics y la cifra es un escalar de una tarjeta visible:
  UNA consulta extra, de solo lectura, sin esos filtros → `coincide` o `difiere` (con las dos cifras).
- Todo lo demás (tablas, visual inferido u oculto, valor general, sin motor, error o tiempo vencido) →
  `no_verificada`; nunca rompe la respuesta.

La consulta extra la arma el mismo generador del motor (con su guardián de columnas, `src/dax/column_guard.py`,
y los patrones prohibidos de `src/dax/dax_validator.py`) y la ejecuta el mismo proveedor (`consultor_de(motor)`);
es siempre un agregado escalar (`ROW("__value", …)`): nunca filas ni columnas de personas. Una comprobación que
salió bien se guarda por proveedor, modelo, DAX y día, así repetir la pregunta no vuelve a consultar.
Variables de entorno: `PROCEDENCIA_VERIFICAR` (1 por defecto; 0 la apaga), `PROCEDENCIA_VERIFICAR_TIMEOUT_S`
(tiempo límite de la consulta extra; 5 por defecto) y `PROCEDENCIA_VERIFICAR_CACHE_S` (vida de la caché; 900
por defecto, 0 la apaga).
"""
from __future__ import annotations

import inspect
import json
import logging
import math
import os
import re
import threading
import time
import weakref
from datetime import date

from src.chatbot import procedencia_pasos as textos
from src.chatbot.procedencia_origen import es_valor_general, filtro_del_tablero_reemplazado
from src.comun.entorno import env_float

LOG = logging.getLogger(__name__)

_APAGADO = {"0", "false", "no", "off"}
_CLAVES_FIRMA = ("type", "table", "column", "operator", "value", "values", "negated", "start", "end", "year",
                 "month", "months", "columns")
_SIN_COMPARAR = {
    "sin_datos": "La consulta no devolvió una cifra que comparar con el tablero.",
    "sin_visual": "El tablero no muestra esta cifra en un visual: no hay con qué compararla.",
    "tabla": "La respuesta es una tabla que el tablero no muestra igual: no se comparó automáticamente.",
    "visual_no_visible": "No hay un visual visible del tablero con esta cifra: no se comparó automáticamente.",
    "desglosada": "El visual muestra la cifra desglosada, no el total: no se comparó automáticamente.",
    "otros_filtros": "La respuesta no usa los mismos filtros que el visual: no se comparó automáticamente.",
    "valor_general": "Es el valor general del indicador, sin los filtros de cada visual: no se comparó "
                     "automáticamente.",
    "sin_motor": "No se pudo consultar el tablero para comprobar la cifra automáticamente.",
    "tiempo": "La comprobación automática tardó demasiado y se canceló: usa los pasos para comprobar la cifra.",
    "error": "No se pudo comprobar la cifra automáticamente: usa los pasos para comprobarla.",
}


def activa() -> bool:
    """Interruptor `PROCEDENCIA_VERIFICAR` (activo si no se define)."""
    return os.getenv("PROCEDENCIA_VERIFICAR", "1").strip().lower() not in _APAGADO


def limite_s() -> float:
    return env_float("PROCEDENCIA_VERIFICAR_TIMEOUT_S", 5.0)


# ---------------- consulta extra (mismo generador, mismo guardián, mismo proveedor) ----------------

def cache_s() -> float:
    """Vida (s) de una comprobación guardada; `0` (o `off`) apaga la caché."""
    if os.getenv("PROCEDENCIA_VERIFICAR_CACHE_S", "").strip().lower() in _APAGADO:
        return 0.0
    return env_float("PROCEDENCIA_VERIFICAR_CACHE_S", 900.0)


def _acepta_limite(proveedor) -> bool:
    try:
        return "timeout_s" in inspect.signature(proveedor.execute_dax).parameters
    except (TypeError, ValueError):
        return False


def _prohibido(dax: str) -> bool:
    """Los mismos patrones que el validador de DAX del motor no deja enviar (DEFINE, INFO., …)."""
    from src.dax.dax_validator import DAXValidator

    return any(re.search(p, dax, flags=re.IGNORECASE) for p in DAXValidator.FORBIDDEN_PATTERNS)


def _dax_escalar(plan: dict, generador) -> str | None:
    """DAX escalar del plan, o None si el generador, el guardián de columnas o el validador lo rechazan."""
    from src.dax.column_guard import unknown_references

    generado = generador.generate(plan) or {}
    dax = str(generado.get("dax") or "")
    if generado.get("status") != "generated" or generado.get("mode") != "scalar":
        return None
    if not dax.lstrip().upper().startswith("EVALUATE\nROW(") or _prohibido(dax):
        return None
    esquema = getattr(generador, "schema", None)
    if callable(esquema) and unknown_references(dax, esquema(plan.get("semantic_model"))):
        return None
    return dax


class _CacheComprobaciones:
    """Cifras ya comprobadas por proveedor: {(modelo, DAX, día): (vence, valor)}. Solo éxitos; se olvida con
    el proveedor (referencia débil) y al vencer `PROCEDENCIA_VERIFICAR_CACHE_S`."""

    MAX = 256

    def __init__(self):
        self._por_proveedor = weakref.WeakKeyDictionary()
        self._candado = threading.Lock()

    def _de(self, proveedor) -> dict | None:
        try:
            return self._por_proveedor.setdefault(proveedor, {})
        except TypeError:   # proveedor sin referencia débil: sin caché
            return None

    def leer(self, proveedor, clave):
        """Valor guardado y vigente, o None (leer no crea entradas; la vencida se borra)."""
        with self._candado:
            try:
                entradas = self._por_proveedor.get(proveedor) or {}
            except TypeError:
                return None
            guardado = entradas.get(clave)
            if guardado and guardado[0] <= time.monotonic():
                entradas.pop(clave, None)
                guardado = None
        return guardado[1] if guardado else None

    def guardar(self, proveedor, clave, valor: dict) -> None:
        if cache_s() <= 0:
            return
        with self._candado:
            entradas = self._de(proveedor)
            if entradas is None:
                return
            if len(entradas) >= self.MAX:
                entradas.pop(next(iter(entradas)))
            entradas[clave] = (time.monotonic() + cache_s(), valor)


_CACHE = _CacheComprobaciones()


def _espera(respuesta: dict) -> float:
    """Segundos que el proveedor pasó esperando el candado o abriendo la conexión (no cuentan en el límite)."""
    total = 0.0
    for campo in ("wait_s", "connect_s"):
        try:
            total += max(0.0, float(respuesta.get(campo) or 0.0))
        except (TypeError, ValueError):
            pass
    return total


def _ejecutar(dax: str, modelo, proveedor, limite: float) -> dict:
    """El límite (CommandTimeout del proveedor) solo cubre la ejecución: la espera del candado de la conexión
    y abrirla no están acotadas, y tampoco cuentan para decidir si el tiempo venció."""
    extra = {"timeout_s": limite} if _acepta_limite(proveedor) else {}
    inicio = time.monotonic()
    respuesta = proveedor.execute_dax(dax=dax, semantic_model=modelo, **extra) or {}
    if respuesta.get("status") != "success":
        ejecucion = time.monotonic() - inicio - _espera(respuesta)
        vencio = bool(respuesta.get("timed_out")) or ejecucion >= 0.98 * limite
        return {"status": "tiempo" if vencio else "error"}
    filas = respuesta.get("rows") or []
    return {"status": "success", "value": next(iter((filas[0] or {}).values()), None) if filas else None}


def consultar_escalar(plan: dict, proveedor, generador, limite: float | None = None) -> dict:
    """{"status": "success", "value": x} | {"status": "tiempo" | "error"}: UNA consulta escalar de solo lectura
    (o ninguna, si la misma comprobación ya está en la caché)."""
    limite = limite_s() if limite is None else limite
    dax = _dax_escalar(plan, generador)
    if not dax:
        return {"status": "error"}
    modelo = plan.get("semantic_model")
    clave = (str(modelo or "").casefold(), dax, date.today().isoformat())
    guardado = _CACHE.leer(proveedor, clave) if cache_s() > 0 else None
    if guardado is not None:
        return dict(guardado)
    respuesta = _ejecutar(dax, modelo, proveedor, limite)
    if respuesta["status"] == "success":
        _CACHE.guardar(proveedor, clave, respuesta)
    return respuesta


def consultor_de(motor):
    """Función `consultar(plan)` con el proveedor y el generador de DAX del motor, o None si no los tiene."""
    proveedor = getattr(motor, "powerbi_provider", None)
    generador = getattr(motor, "query_plan_dax_generator", None)
    if not callable(getattr(proveedor, "execute_dax", None)) or not callable(getattr(generador, "generate", None)):
        return None
    return lambda plan: consultar_escalar(plan, proveedor, generador)


# ---------------- decisión ----------------

def _firma(filtro: dict) -> str:
    return json.dumps({k: filtro.get(k) for k in _CLAVES_FIRMA}, sort_keys=True, default=str)


def _sin_clic(filtros: list[dict]) -> list[dict]:
    """Los filtros pedidos que el usuario no puede poner con clics en la página."""
    return [f for f in filtros if f["como_aplicarlo"] == "no_disponible"]


def _firmas_sin_clic(filtros: list[dict]) -> set[str]:
    return {_firma(parte) for f in _sin_clic(filtros) for parte in f.get("_partes") or []}


_SOLO_TABLAS = ("group_by", "ranking", "comparison", "temporal_buckets")


def plan_del_visual(plan: dict, filtros: list[dict]) -> dict | None:
    """El plan sin los filtros que el usuario no puede poner con clics (escalar), o None si no cuadran."""
    fuera = _firmas_sin_clic(filtros)
    del_plan = [f for f in plan.get("filters") or [] if isinstance(f, dict)]
    quedan = [f for f in del_plan if _firma(f) not in fuera]
    if not fuera or len(del_plan) - len(quedan) != len(fuera):
        return None
    escalar = {k: v for k, v in plan.items() if k not in _SOLO_TABLAS}
    return {**escalar, "mode": "scalar", "filters": quedan}


def _es_tabla(result: dict) -> bool:
    plan = result.get("query_plan") or {}
    campos = ("group_by", "ranking", "comparison")
    return result.get("result_type") == "table" or any(result.get(c) or plan.get(c) for c in campos)


def _impedimento(result: dict, origen: dict | None, filtros: list[dict]) -> str | None:
    """Por qué no vale la pena (o no se puede) comparar con una consulta extra."""
    if origen is None:
        return "sin_visual"
    if _es_tabla(result):
        return "tabla"
    if origen["inferido"] or origen["oculto"]:
        return "visual_no_visible"
    if not textos.muestra_solo_la_cifra(origen["tipo"]):
        return "desglosada"
    if not any(f["como_aplicarlo"] == "no_disponible" for f in filtros) or filtro_del_tablero_reemplazado(result):
        return "otros_filtros"   # reemplazado: la expresión del plan ya no trae el filtro del visual
    if es_valor_general(result):
        return "valor_general"   # la expresión del plan no trae los filtros del visual
    return None


def _formato(result: dict, valor) -> str | None:
    from src.chatbot.response_formatter import format_value_es, is_blank_value, metric_unit_of

    if is_blank_value(valor):
        return None
    try:
        unidad = metric_unit_of(result, result.get("query_plan") or {})
    except Exception:
        unidad = None
    return format_value_es(valor, result.get("metric"), result.get("metric_format"), unidad) or str(valor)


def _iguales(a, b) -> bool:
    try:
        return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-9)
    except (TypeError, ValueError):
        return a == b


def _salida(estado: str, valor_tablero: str | None, detalle: str) -> dict:
    return {"estado": estado, "valor_tablero": valor_tablero, "detalle": detalle}


def _sin_comparar(codigo: str) -> dict:
    return _salida("no_verificada", None, _SIN_COMPARAR[codigo])


def _exacta(result: dict) -> dict:
    if _es_tabla(result):
        return _salida("coincide", None, "Comprobado: el visual muestra los mismos valores de la respuesta.")
    valor = _formato(result, result.get("value"))
    return _salida("coincide", valor, f"Comprobado: el tablero muestra {valor}, la misma cifra de la respuesta.")


def _comparada(result: dict, filtros: list[dict], del_tablero) -> dict:
    en_tablero, calculado = _formato(result, del_tablero), _formato(result, result.get("value"))
    if en_tablero is None:
        return _sin_comparar("sin_datos")
    if _iguales(del_tablero, result.get("value")) or en_tablero == calculado:
        return _salida("coincide", en_tablero,
                       f"Comprobado: el tablero muestra {en_tablero}, la misma cifra de la respuesta.")
    extra = textos.lista(f"{f['etiqueta'].lower()} ({f['valor']})" for f in filtros
                         if f["como_aplicarlo"] == "no_disponible")
    return _salida("difiere", en_tablero, f"En el tablero verás {en_tablero}; el asistente calculó {calculado} "
                                          f"porque además filtró por {extra}.")


def _con_consulta(result: dict, filtros: list[dict], consultar) -> dict:
    plan = plan_del_visual(result.get("query_plan") or {}, filtros)
    if plan is None:
        return _sin_comparar("otros_filtros")
    if consultar is None:
        return _sin_comparar("sin_motor")
    try:
        respuesta = consultar(plan) or {}
    except Exception:
        LOG.warning("La consulta de verificación de la procedencia falló", exc_info=True)
        respuesta = {"status": "error"}
    if respuesta.get("status") != "success":
        return _sin_comparar("tiempo" if respuesta.get("status") == "tiempo" else "error")
    return _comparada(result, filtros, respuesta.get("value"))


def verificar(result: dict, origen: dict | None, nivel: str, filtros: list[dict], consultar=None) -> dict | None:
    """Resultado de la verificación automática, o None si está apagada. `filtros`: los pedidos (con
    `como_aplicarlo` y `_partes`); `consultar(plan)`: ver `consultor_de`."""
    if not activa():
        return None
    from src.chatbot.response_formatter import is_blank_value

    if result.get("status") != "success" or (not _es_tabla(result) and is_blank_value(result.get("value"))):
        return _sin_comparar("sin_datos")
    if nivel == "exacta":
        return _exacta(result)
    impedimento = _impedimento(result, origen, filtros)
    if impedimento:
        return _sin_comparar(impedimento)
    return _con_consulta(result, filtros, consultar)
