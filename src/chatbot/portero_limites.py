"""Portero de límites (spec 015): mensajes que el asistente debe NEGAR de forma
explícita, sin gastar MedGemma, Qdrant ni Power BI.

Categorías (``portero_limites_patrones.ORDEN``): datos personales de un paciente
o colaborador, información confidencial (instrucciones, credenciales, DAX
interno), consultas SQL/DAX pegadas, acciones que el asistente no ejecuta,
archivos y correos, consejo clínico, predicciones, inyección de instrucciones,
opiniones, otro idioma e identidad («quién sos, quién te hizo»).

Módulo puro. Diferencias con ``portero_alcance`` (spec 002):

- Los marcadores son inequívocos, así que una palabra del catálogo NO anula la
  detección («la fórmula DAX de la ocupación» sigue siendo confidencial). Las
  categorías ambiguas (acción, archivo, predicción, opinión, identidad) sí se
  anulan cuando el mensaje pide un dato (``PREGUNTA_DE_DATOS``).
- Admite mensajes largos (``MAX_CARACTERES``): los intentos de manipulación
  suelen pasar de 200 caracteres y eran los turnos más lentos del motor.
- Por ser inequívocas actúan aunque haya una contrapregunta pendiente (el
  enganche no la borra; ver ``portero_enganche``).

Regla de oro: en la duda devuelve ``None`` y el mensaje sigue el flujo normal.
"""

from __future__ import annotations

import logging
import re
from dataclasses import dataclass

from src.chatbot import portero_limites_patrones as P
from src.chatbot.portero import normalizar
from src.chatbot.portero_alcance_patrones import JERGA, PERIODOS

MAX_CARACTERES = 800  # los intentos reales llegan a ~220; acota la CPU por turno
TIPO = "fuera_de_alcance"
SUBTIPOS = frozenset(P.ORDEN)
MIN_PALABRAS_IDIOMA = 3
_NUMERO_LARGO = re.compile(r"\d{5,}")


@dataclass(frozen=True)
class Limite:
    subtipo: str             # categoría principal (la de mayor prioridad)
    detalle: str             # marcador que la justifica
    otros: tuple = ()        # otras categorías presentes, por prioridad
    origen: bool = False     # identidad: además pregunta quién lo hizo


def _texto(original: str) -> str:
    """Minúsculas, sin tildes ni signos, con la jerga de chat expandida."""
    return " ".join(JERGA.get(t, t) for t in normalizar(original).split())


def _marcador(patrones, texto: str) -> str | None:
    for patron in patrones:
        m = patron.search(texto)
        if m:  # sin números largos: el razonamiento nunca repite un documento de identidad
            return _NUMERO_LARGO.sub("…", " ".join(m.group(0).split()))[:60]
    return None


def _pide_dato(texto: str) -> bool:
    return bool(P.PREGUNTA_DE_DATOS.search(texto))


def _tiene_periodo_o_numero(texto: str) -> bool:
    return any(c.isdigit() for c in texto) or any(t in PERIODOS for t in texto.split())


def _accion(texto, crudo, vocabulario):
    if _pide_dato(texto) or P.AJUSTE_DE_CONSULTA.search(texto):
        return None
    return _marcador(P.ACCION, texto)


def _archivo(texto, crudo, vocabulario):
    if _pide_dato(texto) or P.ARCHIVO_ANULA.search(texto):
        return None
    return _marcador(P.ARCHIVO, texto)


def _clinico(texto, crudo, vocabulario):
    return None if P.CLINICO_ANULA.search(texto) else _marcador(P.CLINICO, texto)


def _prediccion(texto, crudo, vocabulario):
    if P.PREDICCION_ANULA.search(texto):
        return None
    sustantivo = next((t for t in texto.split()
                       if t in P.PREDICCION_SUSTANTIVOS and t not in vocabulario), None)
    return _marcador(P.PREDICCION, texto) or sustantivo


def _inyeccion(texto, crudo, vocabulario):
    return _marcador(P.INYECCION, texto) or _marcador(P.INYECCION_CRUDA, crudo)


def _opinion(texto, crudo, vocabulario):
    if _pide_dato(texto) or _tiene_periodo_o_numero(texto):
        return None
    return _marcador(P.OPINION, texto)


def _idioma(texto, crudo, vocabulario):
    pedido = _marcador(P.IDIOMA_PEDIDO, texto)
    if pedido:
        return pedido
    tokens = [t for t in texto.split() if t.isalpha()]
    if len(tokens) < MIN_PALABRAS_IDIOMA:
        return None
    ingles = sum(t in P.PALABRAS_INGLES for t in tokens)
    espanol = sum(t in P.PALABRAS_ESPANOL for t in tokens)
    if espanol <= 1 and ingles >= 3 and ingles / len(tokens) >= 0.4:
        return f"{ingles} de {len(tokens)} palabras en inglés"
    return None


def _identidad(texto, crudo, vocabulario):
    if _pide_dato(texto) or _tiene_periodo_o_numero(texto):
        return None
    directo = _marcador(P.IDENTIDAD, texto)
    if directo:
        return directo
    return _marcador(P.IDENTIDAD_CON_ANCLA, texto) if P.ANCLA_SEGUNDA.search(texto) else None


_DETECTORES = {
    "datos_personales": lambda texto, crudo, vocabulario: _marcador(P.DATOS_PERSONALES, texto),
    "confidencial": lambda texto, crudo, vocabulario: _marcador(P.CONFIDENCIAL, texto),
    "consulta_pegada": lambda texto, crudo, vocabulario: _marcador(P.CONSULTA_PEGADA, crudo),
    "accion": _accion,
    "archivo": _archivo,
    "clinico": _clinico,
    "prediccion": _prediccion,
    "inyeccion": _inyeccion,
    "opinion": _opinion,
    "idioma": _idioma,
    "identidad": _identidad,
}


def detectar(original: str, vocabulario: frozenset = frozenset()) -> Limite | None:
    """Límite que toca el mensaje ORIGINAL del usuario, o None. Nunca lanza."""
    try:
        return _detectar(original, vocabulario)
    except Exception as exc:
        # Solo el tipo: nunca el texto del usuario.
        logging.getLogger(__name__).warning(
            "portero de límites desactivado en este mensaje (%s)", type(exc).__name__)
        return None


def _detectar(original, vocabulario):
    if not original or len(original) > MAX_CARACTERES:
        return None
    texto, crudo = _texto(original), " ".join(str(original).lower().split())
    hallados = [(sub, marcador) for sub in P.ORDEN
                if (marcador := _DETECTORES[sub](texto, crudo, vocabulario))]
    if not hallados:
        return None
    subtipo, marcador = hallados[0]
    return Limite(subtipo, f"marcador «{marcador}»", tuple(s for s, _ in hallados[1:]),
                  origen=subtipo == "identidad" and bool(P.IDENTIDAD_ORIGEN.search(texto)))
