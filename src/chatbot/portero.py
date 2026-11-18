"""Portero conversacional: detecta charla pura (saludo, gracias, despedida,
estado), preguntas de identidad y de capacidades, antes del flujo de datos.

Módulo puro, sin estado del motor. Ante cualquier duda devuelve ``None`` y el
mensaje sigue el flujo normal. Regla de oro: el mensaje normalizado, sin
muletillas, debe ser ENTERO una frase conversacional conocida (no contenerla).

Similitud MiniLM (tras reglas, lista de bloqueo y guardas; solo 3 a 8 palabras):
UMBRAL = 0.80 y MARGEN = 0.20 (research D2, confirmados por barrido umbral
0.70-0.85 x margen 0.10-0.30 sobre banco_portero + banco_real).
Cifras vigentes (banco con 113 casos C y 74 D, MiniLM real): reglas solas
101/113, con similitud 105/113; falsos positivos 0/74 (tambien en leave-one-out);
barrido ciego de 243 textos (banco_real + holdout + holdout2 + multiturno): 0.
Las preguntas de banco_real tambien son referencias de dominio, asi que la
evidencia ciega honesta son holdout, holdout2 y multi-turno, mas leave-one-out.
Las referencias de dominio viven en portero_referencias.json (produccion no lee
tests/).

Segunda entrega (specs/002-portero-alcance): si no es charla, ``clasificar``
prueba ``portero_alcance`` (mensajes fuera de alcance: vaga, cálculo, noticias,
clínico, otra institución, sin sentido…) sobre el mensaje ORIGINAL.

Tercera entrega (specs/015-portero-limites): entre las reglas de charla y la
similitud, ``portero_limites`` niega de forma explícita lo que el asistente no
hace (datos personales, credenciales, acciones, predicciones…); la charla une
hasta cuatro frases (``charla_frases``); con ``pendiente`` solo lo inequívoco.
"""

from __future__ import annotations

import json
import logging
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

from src.chatbot.charla_frases import FRASES_EXTRA, MAX_FRASES, VOCATIVOS
from src.chatbot.portero_catalogo import _clave_tablero, catalogo_tableros  # noqa: F401 (API)

MAX_PALABRAS = 8
MIN_PALABRAS_SIMILITUD = 3
UMBRAL = 0.80
MARGEN = 0.20

_TIPO_POR_SUBTIPO = {
    "saludo": "charla",
    "agradecimiento": "charla",
    "despedida": "charla",
    "estado": "charla",
    "identidad": "identidad",
    "capacidades": "capacidades",
}

# Frases conversacionales (normalizadas). Fuente: research.md D6.
_FRASES = {
    "saludo": [
        "hola", "holi", "ola", "hola hola", "buenas", "buenos dias", "buen dia",
        "buenas tardes", "buenas noches", "q mas", "que mas", "quiubo",
        "quiubole", "k mas pues", "k mas", "hey", "saludos", "hola que tal",
        "hola q tal", "q tal", "que tal", "hola buenas",
    ],
    "estado": [
        "como estas", "como esta", "como estas hoy", "como te va", "como vas",
        "todo bien", "todo bien por alla", "bien y tu", "como amaneciste",
        "que mas como vas", "como le va",
    ],
    "agradecimiento": [
        "gracias", "grax", "grcias", "graciass", "mil gracias",
        "muchas gracias", "muchisimas gracias", "gracias por la ayuda",
        "ok gracias", "perfecto gracias", "listo gracias", "super gracias",
        "te agradezco", "muy amable", "dios le pague",
    ],
    "despedida": [
        "chao", "chau", "adios", "hasta luego", "hasta pronto", "nos vemos",
        "bendiciones", "que este bien", "feliz dia", "feliz tarde",
        "buena noche", "me despido",
    ],
    "identidad": [
        "quien eres", "que eres", "con quien hablo", "eres un robot",
        "eres humano", "como te llamas",
    ],
    "capacidades": [
        "que puedes hacer", "que sabes hacer", "en que me ayudas",
        "para que sirves", "que tableros hay", "ayuda",
    ],
}

_MULETILLAS = frozenset({"oye", "bueno", "porfa", "pues"})
_MULETILLAS_FRASE = ("por favor",)

# Palabras que nunca cuentan como dominio aunque el catálogo las contenga.
# Se calcula con las frases de D6 (antes de _FRASES_EXTRA): las palabras nuevas
# («todos», «manana», «nombre», «opciones»...) siguen siendo dominio para la
# similitud; las frases completas no las necesitan (ver clasificar).
_PALABRAS_CONVERSACIONALES = frozenset(
    {w for lista in _FRASES.values() for f in lista for w in f.split()}
    | _MULETILLAS
    | {"hoy", "bien", "ayuda", "gracias", "hola", "buenas"}
)

# Frases añadidas después (revisión adversarial y evaluación por perfiles).
for _sub, _lista in FRASES_EXTRA.items():
    _FRASES[_sub] = _FRASES[_sub] + _lista

# «¿qué más?» a solas, tras una respuesta, pide más datos: solo es saludo
# combinado con otra frase de saludo o estado («hola, ¿qué más?»).
_SOLO_COMBINADAS = frozenset({"que mas", "q mas", "k mas"})
_COMPANERAS_SOLO_COMBINADAS = frozenset({"saludo", "estado"})

# Prioridad del subtipo cuando el mensaje une dos frases («hola, ¿cómo estás?»).
_PRIORIDAD = ("identidad", "capacidades", "estado", "despedida", "agradecimiento", "saludo")

MAX_CARACTERES = 200

_PERIODOS = frozenset({
    "enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
    "septiembre", "setiembre", "octubre", "noviembre", "diciembre",
    "semana", "semanas", "mes", "meses", "trimestre", "trimestres",
    "semestre", "ano", "anos", "ayer", "anterior", "anteriores", "anoche",
    "antier", "anteayer",
})

_SOLOS_FLUJO_NORMAL = frozenset({
    "listo", "ok", "si", "no", "ninguna", "dale", "perfecto", "resumen",
    "novedades", "como vamos", "como estamos", "como va", "que hay de nuevo",
}) | _SOLO_COMBINADAS


@dataclass(frozen=True)
class Clasificacion:
    tipo: str
    subtipo: str
    confianza: float
    motivo: str
    detalle: str = ""  # por qué (marcador o similitud); solo en fuera de alcance
    otros: tuple = ()  # límites (spec 015): otras categorías que toca el mensaje


def normalizar(texto: str) -> str:
    """Minúsculas, sin tildes, sin signos, espacios colapsados."""
    base = unicodedata.normalize("NFKD", str(texto or "").lower())
    base = "".join(c for c in base if not unicodedata.combining(c))
    base = re.sub(r"[^a-z0-9]+", " ", base)
    return " ".join(base.split())


def _sin_muletillas(norm: str) -> list[str]:
    norm = f" {norm} "
    for frase in _MULETILLAS_FRASE:
        norm = norm.replace(f" {frase} ", " ")
    return [t for t in norm.split() if t not in _MULETILLAS]


def bloqueado_por_guardas(texto: str, vocabulario_dominio: frozenset[str]) -> str | None:
    """Motivo del bloqueo (numero, periodo, dominio, largo) o None."""
    norm = normalizar(texto)
    tokens = norm.split()
    if any(c.isdigit() for c in norm):
        return "numero"
    if any(t in _PERIODOS for t in tokens):
        return "periodo"
    if any(t in vocabulario_dominio for t in tokens):
        return "dominio"
    if len(tokens) > MAX_PALABRAS:
        return "largo"
    return None


_PREFIJOS_BLOQUEO = (
    "como vamos", "como estamos", "como va", "ayuda con", "ayuda para",
    "que hay de nuevo",
)


def _colapsar(palabra: str) -> str:
    """Reduce letras repetidas (holaa, graciass) a una sola."""
    return re.sub(r"(.)\1+", r"\1", palabra)


def _una_letra(a: str, b: str) -> bool:
    """True si a y b difieren por omitir o insertar exactamente una letra."""
    if abs(len(a) - len(b)) != 1:
        return False
    corta, larga = (a, b) if len(a) < len(b) else (b, a)
    return any(larga[:i] + larga[i + 1:] == corta for i in range(len(larga)))


def _ediciones(token: str, base: str) -> int | None:
    """Ediciones para que token case con base (None si no casa).

    Sin coste: letras repetidas. Coste 1: omitir o insertar una letra, solo
    si la palabra base tiene 6 o más letras. Nunca sustituciones.
    """
    if token == base or _colapsar(token) == _colapsar(base):
        return 0
    if (len(base) >= 6 and len(token) >= 5
            and _una_letra(_colapsar(token), _colapsar(base))):
        return 1
    return None


def _casa(tokens: list[str], frase: list[str]) -> bool:
    """tokens casa con frase (misma longitud) con a lo sumo una edición."""
    if len(tokens) != len(frase):
        return False
    total = 0
    for a, b in zip(tokens, frase, strict=False):
        e = _ediciones(a, b)
        if e is None:
            return False
        total += e
    return total <= 1


def _en_lista_bloqueo(tokens: list[str]) -> bool:
    if any(_casa(tokens, solo.split()) for solo in _SOLOS_FLUJO_NORMAL):
        return True
    for prefijo in _PREFIJOS_BLOQUEO:
        p = prefijo.split()
        if len(tokens) > len(p) and _casa(tokens[:len(p)], p):
            return True
    # «como esta X» con más palabras: pregunta por X (no es saludo de estado).
    return len(tokens) > 2 and tokens[:2] == ["como", "esta"]


_TABLA = [(f.split(), sub) for sub, lista in _FRASES.items() for f in lista]


def _ediciones_frase(tokens: list[str], frase: list[str]) -> int | None:
    """Ediciones totales para que tokens case con frase (misma longitud)."""
    if len(tokens) != len(frase):
        return None
    total = 0
    for a, b in zip(tokens, frase, strict=False):
        e = _ediciones(a, b)
        if e is None:
            return None
        total += e
    return total


def _frase_regla(tokens: list[str]) -> tuple[str, str, int] | None:
    """(frase, subtipo, ediciones) de la frase de regla que mejor casa, o None."""
    mejor = None
    for frase, sub in _TABLA:
        e = _ediciones_frase(tokens, frase)
        if e is not None and e <= 1 and (mejor is None or e < mejor[2]):
            mejor = (" ".join(frase), sub, e)
            if e == 0:
                break
    return mejor


def _particiones(tokens: list[str], maximo: int):
    """Formas de partir tokens en 1..maximo frases de regla: listas de
    (frase, subtipo, ediciones)."""
    if not tokens:
        yield []
        return
    if maximo <= 0:
        return
    for i in range(1, min(len(tokens), 6) + 1):
        cabeza = _frase_regla(tokens[:i])
        if cabeza is not None:
            for resto in _particiones(tokens[i:], maximo - 1):
                yield [cabeza, *resto]


def _union_valida(partes: list) -> bool:
    """«¿qué más?» solo cuenta junto a otra frase de saludo o estado."""
    return all(
        frase not in _SOLO_COMBINADAS
        or any(sub in _COMPANERAS_SOLO_COMBINADAS for j, (_, sub, _e) in enumerate(partes) if j != i)
        for i, (frase, _sub, _e) in enumerate(partes))


def _union_larga_valida(partes: list, subtipos: list) -> bool:
    """Tres o más frases: sin repetir ninguna y con un agradecimiento o una
    despedida («hola hola hola hola hola» no es charla)."""
    frases = [frase for frase, _, _e in partes]
    return len(set(frases)) == len(frases) and bool(_CHARLA_CON_PENDIENTE & set(subtipos))


def _por_reglas(tokens: list[str]) -> tuple[str, int, str] | None:
    """(subtipo, ediciones, detalle) si el mensaje es ENTERO una frase de regla
    o la unión de varias («gracias, chao», «Dios le pague, muy amable, feliz
    tarde»). Dos frases admiten una edición; tres o más, ninguna."""
    sola = _frase_regla(tokens)
    if sola is not None and sola[0] not in _SOLO_COMBINADAS:
        return sola[1], sola[2], ""
    mejor = None
    for partes in _particiones(tokens, MAX_FRASES):
        ediciones = sum(e for _, _, e in partes)
        if len(partes) < 2 or ediciones > (1 if len(partes) == 2 else 0) or not _union_valida(partes):
            continue
        subtipos = [sub for _, sub, _e in partes]
        if len(partes) > 2 and not _union_larga_valida(partes, subtipos):
            continue
        if mejor is None or (ediciones, len(partes)) < (mejor[1], mejor[3]):
            sub = min(subtipos, key=_PRIORIDAD.index)
            detalle = "con_agradecimiento" if sub == "despedida" and "agradecimiento" in subtipos else ""
            mejor = (sub, ediciones, detalle, len(partes))
    return mejor[:3] if mejor else None


def clasificar(texto: str, vocabulario_dominio: frozenset = frozenset(),
               similitud: SimilitudPortero | None = None,
               original: str | None = None, pendiente: bool = False) -> Clasificacion | None:
    """Charla por reglas, límites (spec 015), charla por similitud y fuera de
    alcance (spec 002), en ese orden; None = flujo normal.

    ``texto`` es el mensaje normalizado por el motor; ``original`` el que
    escribió el usuario (límites y alcance lo usan: la normalización puede
    inventar palabras del catálogo, «arepas» → «áreas»). Sin ``original``,
    ``texto``. Con ``pendiente`` (hay una contrapregunta sin responder) solo
    actúa lo inequívoco: los límites y la charla larga de agradecimiento o
    despedida; «gracias», «ninguna» o un chiste siguen el flujo normal.
    """
    crudo = original if original is not None else texto
    c = _clasificar_charla(texto, vocabulario_dominio, None)
    if pendiente and c is not None and not _charla_inequivoca(c, texto):
        c = None
    c = c or _clasificar_limite(crudo, vocabulario_dominio)
    if c is not None or pendiente:
        return c
    if similitud is not None:
        c = _clasificar_charla(texto, vocabulario_dominio, similitud)
    return c or _clasificar_alcance(texto, vocabulario_dominio, similitud, original)


_CHARLA_CON_PENDIENTE = frozenset({"agradecimiento", "despedida"})


def _charla_inequivoca(c: Clasificacion, texto: str) -> bool:
    """Con una contrapregunta pendiente, «gracias» puede ser «ninguna, gracias»:
    solo se atiende la charla larga y sin erratas que no puede ser una respuesta."""
    return (c.subtipo in _CHARLA_CON_PENDIENTE and c.confianza == 1.0
            and len(normalizar(texto).split()) >= 4)


def _clasificar_limite(original: str, vocabulario_dominio) -> Clasificacion | None:
    """Límite del asistente (spec 015) o None. La identidad sale como charla."""
    from src.chatbot import portero_limites

    lim = portero_limites.detectar(original, vocabulario_dominio)
    if lim is None:
        return None
    if lim.subtipo == "identidad":
        return Clasificacion("identidad", "identidad", 1.0, "regla", "origen" if lim.origen else "")
    return Clasificacion(portero_limites.TIPO, lim.subtipo, 1.0, "regla", lim.detalle, lim.otros)


def _clasificar_alcance(texto, vocabulario_dominio, similitud, original):
    """Fuera de alcance (spec 002) o None. Nunca con un mensaje que sea ENTERO
    de la lista de bloqueo («resumen», «ok», «ninguna»…): son seguimientos del
    dominio o respuestas a una contrapregunta. Los prefijos de bloqueo («cómo va
    X») no aplican aquí: cada categoría exige su marcador y sus anulaciones."""
    tokens = _sin_muletillas(normalizar(texto)) if len(texto or "") <= MAX_CARACTERES else []
    if tokens and any(_casa(tokens, solo.split()) for solo in _SOLOS_FLUJO_NORMAL):
        return None
    from src.chatbot import portero_alcance

    d = portero_alcance.detectar(original if original is not None else texto,
                                 vocabulario_dominio, similitud)
    if d is None:
        return None
    return Clasificacion(portero_alcance.TIPO, d.subtipo, 1.0 if d.motivo == "regla" else 0.9,
                         d.motivo, d.detalle)


def _clasificar_charla(texto: str, vocabulario_dominio: frozenset[str] = frozenset(),
                       similitud: SimilitudPortero | None = None) -> Clasificacion | None:
    """Clasifica charla/identidad/capacidades o devuelve None.

    Orden: tope de longitud, guarda de número, lista de bloqueo, reglas (frase
    completa o unión de dos), guardas de periodo/dominio/largo y similitud. Una
    frase de regla completa SIN ediciones no pasa por las guardas de periodo,
    dominio ni largo («hasta mañana», «buenos días a todos»); con una edición sí.
    """
    tokens = _tokens_charla(texto)
    if tokens is None:
        return None
    regla = _por_reglas(tokens) or _regla_sin_vocativos(tokens)
    if regla is not None:
        return _clasificacion_regla(regla, texto, vocabulario_dominio)
    if bloqueado_por_guardas(texto, vocabulario_dominio):
        return None
    return _por_similitud(" ".join(tokens), similitud)


def _tokens_charla(texto: str) -> list[str] | None:
    """Palabras sin muletillas, o None si el mensaje no puede ser charla: muy
    largo (acota el coste), con números, vacío o de la lista de bloqueo."""
    if len(texto or "") > MAX_CARACTERES:
        return None
    norm = normalizar(texto)
    if any(c.isdigit() for c in norm):
        return None
    tokens = _sin_muletillas(norm)
    return tokens if tokens and not _en_lista_bloqueo(tokens) else None


def _regla_sin_vocativos(tokens: list[str]):
    """Segunda oportunidad sin tratamientos («gracias doctora», «ome, chao»):
    solo si lo que queda es charla ENTERA y sin erratas."""
    resto = [t for t in tokens if t not in VOCATIVOS]
    if not resto or len(resto) == len(tokens) or _en_lista_bloqueo(resto):
        return None
    regla = _por_reglas(resto)
    return regla if regla is not None and regla[1] == 0 else None


def _clasificacion_regla(regla, texto, vocabulario_dominio) -> Clasificacion | None:
    """Frase de regla sin ediciones: sin guardas; con una edición: con guardas."""
    sub, ediciones, detalle = regla
    if ediciones and bloqueado_por_guardas(texto, vocabulario_dominio):
        return None
    return Clasificacion(_TIPO_POR_SUBTIPO[sub], sub, 1.0 if ediciones == 0 else 0.9, "regla", detalle)


def _por_similitud(frase: str, similitud) -> Clasificacion | None:
    """Última barrera: solo mensajes de 3 a 8 palabras, tras reglas y guardas."""
    if similitud is None or not (MIN_PALABRAS_SIMILITUD <= len(frase.split()) <= MAX_PALABRAS):
        return None
    try:
        mejor = similitud.mejor(frase)
    except Exception as exc:
        logging.getLogger(__name__).warning("similitud portero fallo: %s", exc)
        return None
    if mejor is None:
        return None
    clave, sim, sim_dominio = mejor
    if sim < similitud.umbral or sim - sim_dominio < similitud.margen:
        return None
    tipo, subtipo = clave.split("/", 1)
    return Clasificacion(tipo, subtipo, float(sim), "similitud")


def vocabulario_dominio(project_root, docs_root=None) -> frozenset[str]:
    """Palabras del catálogo (targets) sin palabras conversacionales.
    ``docs_root`` fija la documentación (las pruebas la usan con una raíz sin
    ``data/`` para tener el mismo vocabulario en cualquier checkout)."""
    try:
        from src.semantic.question_normalizer import vocabulary_for

        palabras = {normalizar(k) for k in vocabulary_for(Path(project_root), docs_root).targets}
        palabras = {p for p in palabras if p and " " not in p}
        return frozenset(palabras - _PALABRAS_CONVERSACIONALES)
    except Exception as exc:
        logging.getLogger(__name__).warning("vocabulario_dominio fallo: %s", exc)
        return frozenset()


# Ejemplos conversacionales (normalizados) para la similitud. Fuente: research D2/D6.
EJEMPLOS = {
    "saludo": [
        "hola", "hola buenas", "hola que tal", "hola como andas", "hola a todos",
        "buenos dias", "buenas tardes", "buenas noches", "buen dia para todos",
        "que mas", "que mas pues", "quiubo parce", "hey que tal", "saludos cordiales",
        "un saludo", "hola buen dia", "hola buenas tardes", "muy buenos dias",
        "buenas tardes a todos", "hola mucho gusto", "buenas como estan",
        "hola es un gusto saludarte", "holi que mas", "ola buenas", "que onda", "que onda parce",
    ],
    "estado": [
        "como estas", "como estas hoy", "como te va", "como vas", "como andas",
        "como amaneciste", "como te encuentras", "todo bien por alla",
        "todo bien contigo", "que mas como vas", "como le va", "bien y tu",
        "como has estado", "como te ha ido", "como va tu dia", "espero que estes bien",
        "como te sientes hoy", "todo tranquilo por alla", "como esta usted",
        "y tu como estas", "como te fue hoy", "que tal tu dia",
    ],
    "agradecimiento": [
        "gracias", "muchas gracias", "mil gracias", "muchisimas gracias",
        "gracias por la ayuda", "gracias por tu ayuda", "ok gracias", "listo gracias",
        "perfecto gracias", "super gracias", "te agradezco", "te agradezco mucho",
        "muy amable", "muy amable gracias", "dios le pague", "gracias por todo",
        "gracias por la informacion", "excelente gracias", "gracias de verdad",
        "mil gracias por todo", "gracias por responderme", "quedo muy agradecido",
        "gracias eres muy amable", "muchas gracias por tu tiempo", "eso es todo gracias", "eso es todo por ahora",
    ],
    "despedida": [
        "chao", "chao nos vemos", "adios", "adios y gracias", "hasta luego",
        "hasta pronto", "hasta manana", "nos vemos", "nos vemos luego",
        "bendiciones", "que este bien", "que te vaya bien", "feliz dia",
        "feliz tarde", "buena noche", "me despido", "que tengas buen dia",
        "que tengas buena tarde", "hasta la proxima", "cuidate mucho",
        "feliz noche", "un abrazo hasta luego", "que descanses",
    ],
    "identidad": [
        "quien eres", "quien eres tu", "que eres", "que eres exactamente",
        "con quien hablo", "con quien estoy hablando", "eres un robot",
        "eres una persona", "eres humano", "eres una inteligencia artificial",
        "como te llamas", "cual es tu nombre", "tu nombre cual es",
        "dime quien eres", "quien eres y que haces", "te llamas como",
        "eres un bot", "eres real", "quien me atiende", "quien te creo",
        "que clase de asistente eres", "de donde eres",
    ],
    "capacidades": [
        "que puedes hacer", "que sabes hacer", "en que me puedes ayudar",
        "en que me ayudas", "para que sirves", "que tableros hay",
        "que tableros tienes", "que informacion tienes", "que puedo preguntarte",
        "que me puedes decir", "ayuda", "necesito ayuda", "como funcionas",
        "como te uso", "que cosas sabes", "que temas manejas",
        "con que me puedes ayudar", "que consultas puedo hacer",
        "que tipo de preguntas respondes", "cuales son tus funciones",
        "que tableros puedo consultar", "para que sirve este asistente",
        "que informacion manejas", "dime que puedes hacer", "que cosas puedo consultar",
    ],
}

_DOMINIO_BASE = [
    "como vamos", "como estamos este mes", "como va la ocupacion", "como esta la ocupacion",
    "que hay de nuevo en camas", "resumen de cirugias", "novedades de urgencias",
    "ayuda con las camas", "ayuda para consultar cirugias", "cual es el nivel de ocupacion",
    "cuantas cirugias se realizaron", "cuantas camas hay disponibles",
    "como estan las urgencias", "como va el triage", "como esta la facturacion",
    "que tableros de camas hay", "que puedes decirme de las cirugias",
    "quien es el medico con mas cirugias", "para que sirve el indicador de rotacion",
    "que significa la ocupacion", "como se calcula la estancia", "como se calcula el indicador",
]


class SimilitudPortero:
    """Similitud coseno (producto punto de vectores normalizados) contra ejemplos
    conversacionales y referencias de dominio, precalculados una sola vez."""

    def __init__(self, modelo, umbral: float = UMBRAL, margen: float = MARGEN,
                 referencias_dominio: list[str] | None = None,
                 umbral_alcance: float | None = None, margen_alcance: float | None = None):
        from src.chatbot import portero_alcance

        self.modelo = modelo
        self.umbral = umbral
        self.margen = margen
        self.umbral_alcance = portero_alcance.UMBRAL if umbral_alcance is None else umbral_alcance
        self.margen_alcance = portero_alcance.MARGEN if margen_alcance is None else margen_alcance
        self._claves: list[str] = []
        self._matriz = self._dominio = self._matriz_alcance = None
        self._textos_dominio: list[str] = []
        self._claves_alcance: list[str] = []
        try:
            import numpy as np

            self._np = np
            self._preparar_charla(referencias_dominio)
        except Exception as exc:
            logging.getLogger(__name__).warning("SimilitudPortero inactiva: %s", exc)
            self._matriz = None
        if self._matriz is not None:
            # Fuera de alcance (spec 002), aparte: si falla, la charla sigue con
            # similitud y el alcance queda solo con reglas.
            try:
                self._preparar_alcance(portero_alcance.EJEMPLOS)
            except Exception as exc:
                logging.getLogger(__name__).warning("similitud de alcance inactiva: %s", exc)
                self._matriz_alcance = None

    @staticmethod
    def _textos_y_claves(ejemplos: dict, clave) -> tuple[list[str], list[str]]:
        pares = [(normalizar(t), clave(sub)) for sub, lista in ejemplos.items() for t in lista]
        return [t for t, _ in pares], [c for _, c in pares]

    def _preparar_charla(self, referencias_dominio):
        textos, claves = self._textos_y_claves(EJEMPLOS, lambda s: f"{_TIPO_POR_SUBTIPO[s]}/{s}")
        refs = referencias_dominio if referencias_dominio is not None else referencias_dominio_defecto()
        refs = sorted({normalizar(r) for r in refs if normalizar(r)})
        self._matriz = self._codificar(textos)
        self._dominio = self._codificar(refs)
        self._claves, self._textos_dominio = claves, refs

    def _preparar_alcance(self, ejemplos: dict):
        textos, claves = self._textos_y_claves(ejemplos, lambda s: s)
        self._matriz_alcance = self._codificar(textos)
        self._claves_alcance = claves

    def mejor_alcance(self, texto: str):
        """(subtipo, sim_alcance, sim_dominio_max, sim_charla_max) o None."""
        if (self._matriz_alcance is None or self._dominio is None or not len(self._dominio)
                or self._matriz is None):
            return None
        try:
            v = self._vector(normalizar(texto))
            sims = self._matriz_alcance @ v
            i = int(sims.argmax())
            return (self._claves_alcance[i], float(sims[i]),
                    float((self._dominio @ v).max()), float((self._matriz @ v).max()))
        except Exception as exc:
            logging.getLogger(__name__).warning("SimilitudPortero.mejor_alcance fallo: %s",
                                                type(exc).__name__)
            return None

    def _vector(self, norm: str):
        """Vector de un texto normalizado; la charla y el alcance suelen pedir el
        mismo en un turno, así que se recuerdan los últimos (un solo encode)."""
        cache = self.__dict__.setdefault("_cache_vectores", {})
        v = cache.get(norm)
        if v is None:
            v = self._codificar([norm])[0]
            if len(cache) >= 256:
                cache.clear()
            cache[norm] = v
        return v

    def _codificar(self, textos):
        vec = self._np.asarray(
            self.modelo.encode(textos, normalize_embeddings=True), dtype=float)
        if vec.ndim != 2 or vec.shape[0] != len(textos):
            raise ValueError("encode devolvio una forma inesperada")
        return vec

    @property
    def activa(self) -> bool:
        return self._matriz is not None

    def mejor(self, texto: str, excluir_igual: bool = False):
        """(clave, sim_conversacional, sim_dominio_max) o None si inactiva/falla
        o sin referencias de dominio (sin ellas el margen no protege nada).

        ``excluir_igual`` ignora la referencia de dominio idéntica al texto
        (evaluación leave-one-out en calibración)."""
        if self._matriz is None or self._dominio is None or not len(self._dominio):
            return None
        try:
            norm = normalizar(texto)
            v = self._vector(norm)
            sims = self._matriz @ v
            i = int(sims.argmax())
            dom = self._dominio @ v
            if excluir_igual:
                dom = self._np.array(
                    [d for d, t in zip(dom, self._textos_dominio, strict=False) if t != norm])
            if not dom.size:
                return None
            sim_dom = float(dom.max())
            return self._claves[i], float(sims[i]), sim_dom
        except Exception as exc:
            logging.getLogger(__name__).warning("SimilitudPortero.mejor fallo: %s", exc)
            return None


REFERENCIAS_PATH = Path(__file__).with_name("portero_referencias.json")


def referencias_dominio_defecto() -> list[str]:
    """Preguntas de dominio de referencia para el margen de la similitud.

    Se leen de ``portero_referencias.json`` (junto a este módulo; producción no
    lee ``tests/``). Se generó una vez con la base fija ``_DOMINIO_BASE``, las
    preguntas de ``tests/real/banco_real.json`` y los nulos de
    ``tests/portero/banco_portero.json`` de la calibración; nunca holdouts ni
    multi-turno. Si falta el archivo, solo la base fija."""
    try:
        datos = json.loads(REFERENCIAS_PATH.read_text(encoding="utf-8"))
        refs = [r for r in datos.get("referencias", []) if isinstance(r, str) and r.strip()]
        return refs or list(_DOMINIO_BASE)
    except Exception as exc:
        logging.getLogger(__name__).warning("referencias del portero no disponibles: %s", exc)
        return list(_DOMINIO_BASE)


_EJEMPLO_PREGUNTA = "«¿Cuál es el nivel de ocupación?»"

_TEXTOS = {
    "saludo": ("¡Hola! Puedes preguntarme por los indicadores de los tableros "
               "institucionales, por ejemplo: «¿Cuántas cirugías se realizaron el mes pasado?»."),
    "estado": ("¡Hola! Estoy bien y listo para ayudarte. Puedes preguntarme por los "
               "indicadores de los tableros institucionales, por ejemplo: "
               "«¿Cuántas cirugías se realizaron el mes pasado?»."),
    "agradecimiento": "Con gusto. Si necesitas otro dato, aquí estoy.",
    "despedida": "¡Hasta pronto!",
    "identidad": ("Soy el asistente de consulta de los tableros institucionales del "
                  "Hospital Universitario de Caldas. Respondo con datos de Power BI y "
                  "con la documentación de los tableros. No doy recomendaciones clínicas."),
}


def recursos(root, modelo, router):
    """(vocabulario, similitud, datos, documentacion) del portero. La similitud
    MiniLM solo con vocabulario de dominio (su guarda) y si el modelo responde."""
    if root is None:
        from src.semantic.question_normalizer import PROJECT_ROOT as root
    vocabulario = vocabulario_dominio(root)
    similitud = None
    if vocabulario and modelo is not None:
        similitud = SimilitudPortero(modelo)
        if not similitud.activa:
            similitud = None
    datos, documentacion = catalogo_tableros(router)
    return vocabulario, similitud, datos, documentacion


_TITULOS_ALCANCE = {"vago": "Petición sin tema", "sin_sentido": "Mensaje sin contenido reconocible"}


def turno(c: Clasificacion, answer: str, message: str) -> tuple[str, list[str], dict, bool]:
    """(título y líneas del razonamiento, resultado del turno, ¿rechazo?).

    Los rechazos fuera de alcance (spec 002) salen por la ruta ``out_of_scope``
    que motor, app, evaluador y memoria ya entienden (y cortan el seguimiento);
    la petición vaga y el sin sentido, como la charla, por ``conversacion``."""
    kind = f"{c.tipo}/{c.subtipo}"
    resultado = {"status": "success", "route": "conversacion", "answer": answer,
                 "conversation_kind": kind, "question": message, "stage": f"portero/{kind}"}
    if c.tipo != "fuera_de_alcance":
        return ("Mensaje conversacional",
                [f"{kind} ({c.motivo}): respondido sin buscar en la documentación ni en Power BI"],
                resultado, False)
    rechazo = c.subtipo not in _TITULOS_ALCANCE
    if rechazo:
        resultado.update(status="not_found", route="out_of_scope", sources=[],
                         not_found_reason="portero_fuera_de_alcance")
    otros = f" (también: {', '.join(c.otros)})" if c.otros else ""
    lineas = [f"{kind} ({c.motivo}): {c.detalle}{otros}",
              "respondido con un texto fijo, sin buscar en la documentación ni en Power BI "
              "ni usar el modelo de lenguaje"]
    from src.chatbot import portero_limites_respuestas as limites

    titulo = limites.TITULO if es_limite(c) else _TITULOS_ALCANCE.get(c.subtipo, "Mensaje fuera de alcance")
    return titulo, lineas, resultado, rechazo


def es_limite(c: Clasificacion) -> bool:
    """¿Es una negativa del portero de límites (spec 015)?"""
    from src.chatbot.portero_limites_respuestas import SUBTIPOS

    return c.tipo == "fuera_de_alcance" and c.subtipo in SUBTIPOS


def responder(c: Clasificacion, datos: list[str], documentacion: list[str],
              pendiente: bool = False) -> str:
    """Texto fijo de respuesta para una clasificación del portero. ``pendiente``
    añade el aviso de que la contrapregunta anterior sigue en pie."""
    from src.chatbot import portero_limites_respuestas as limites

    if es_limite(c):
        return limites.texto_respuesta(c.subtipo, c.otros, pendiente)
    if c.tipo == "fuera_de_alcance":
        from src.chatbot import portero_alcance

        capacidades = ""
        if c.subtipo == "vago":
            capacidades = responder(Clasificacion("capacidades", "capacidades", 1.0, "regla"),
                                    datos, documentacion)
        return portero_alcance.texto_respuesta(c.subtipo, capacidades)
    if c.tipo == "capacidades":
        return _texto_capacidades(datos, documentacion)
    return limites.con_pendiente(_texto_charla(c, limites.IDENTIDAD_ORIGEN), pendiente)


def _texto_capacidades(datos: list[str], documentacion: list[str]) -> str:
    if not datos and not documentacion:
        return ("Puedo responder preguntas sobre los indicadores y la documentación "
                f"de los tableros institucionales. Ejemplo: {_EJEMPLO_PREGUNTA}")
    partes = ["Puedo ayudarte con:"]
    if datos:
        partes.append(f"**Datos** (cifras de Power BI): {', '.join(datos)}")
    if documentacion:
        partes.append("**Documentación** (qué muestra cada tablero y cómo se calcula): "
                      f"{', '.join(documentacion)}")
    partes.append(f"Ejemplo: {_EJEMPLO_PREGUNTA}")
    return "\n\n".join(partes)


def _texto_charla(c: Clasificacion, origen: str) -> str:
    texto = _TEXTOS.get(c.subtipo, _TEXTOS["saludo"])
    if c.subtipo == "identidad" and c.detalle == "origen":
        return f"{texto} {origen}"
    if c.subtipo == "despedida" and c.detalle == "con_agradecimiento":
        return f"Con gusto. {texto}"
    return texto
