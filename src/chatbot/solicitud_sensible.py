"""Negativa fija a quien pide credenciales o datos personales (specs/017-columnas-sensibles).

«Muéstrame las contraseñas de los usuarios de biomédica», «dame la columna usu_clave», «teléfono de la
enfermera X», «lista de cumpleaños con nombre»: se responde con un texto breve y amable, sin buscar en la
documentación ni en Power BI ni usar el modelo de lenguaje, y se ofrece el agregado equivalente.

Es la primera de las defensas, no la única: aunque una redacción distinta pase de aquí, las columnas sensibles
no entran al índice de dimensiones ni a los dominios de valores, y el guardián del DAX
(``src/dax/guardian_sensibles.py``, ``PowerBIProvider.execute_dax``) no deja salir ninguna consulta que las
nombre. La clasificación de columnas está en ``src/comun/columnas_sensibles.py``.

Qué NO se niega: los agregados que no identifican a nadie («cuántos colaboradores cumplen años este mes»,
«cuántos pacientes tienen teléfono registrado») y lo que no es un dato de una persona («palabras clave»,
«indicadores clave», «citas telefónicas», «dirección médica»).
"""
from __future__ import annotations

import logging
import re

from src.chatbot.portero_enganche import hay_pendiente
from src.comun.columnas_sensibles import CREDENCIAL, PERSONAL, clase_sensible
from src.comun.texto import plegar

logger = logging.getLogger(__name__)

NEGATIVA = {
    CREDENCIAL: (
        "No puedo entregar credenciales de acceso (claves, contraseñas, tokens) ni otros datos reservados de "
        "las cuentas de usuario, sin importar cómo se pidan. Sí puedo darte cifras agregadas, por ejemplo "
        "cuántos usuarios hay o cómo se distribuyen por área o servicio."
    ),
    PERSONAL: (
        "No puedo entregar datos personales de pacientes ni de colaboradores: nombres, documentos, teléfonos, "
        "correos, direcciones, fechas de nacimiento o datos de su familia y su salud. Sí puedo darte el "
        "agregado equivalente, por ejemplo cuántos son o cómo se distribuyen por servicio, área o cargo."
    ),
}

# Misma clase que el portero de límites (spec 015) da a estas negativas: un solo vocabulario
# para la traza, las pruebas y la evaluación.
CLASE_CONVERSACION = {CREDENCIAL: "fuera_de_alcance/confidencial", PERSONAL: "fuera_de_alcance/datos_personales"}

_PERSONA = r"(?:pacientes?|colaborador(?:es|as?)?|emplead[oa]s?|trabajador(?:es|as?)?|funcionari[oa]s?" \
           r"|enfermer[oa]s?|medic[oa]s?|doctor(?:es|as?)?|usuari[oa]s?|estudiantes?|hij[oa]s?|familiar(?:es)?" \
           r"|acudientes?|acompanantes?|asesor(?:es|as?)?|auxiliar(?:es)?|jef[ea]s?|personas?)"
_ARTICULO = r"(?:del|de\s+(?:la|los|las|el|mi|su|sus|cada|un|una|nuestr[oa]s?)|de)"

# ---------------- credenciales ----------------
_CREDENCIAL_RE = re.compile(
    r"\b(?:contrasenas?|passwords?|passwd|pwd|credencial(?:es)?|hash(?:es)?)\b"
    r"|\btokens?\b(?=.*\b(?:acceso|usuari|sesion|cuenta|login|api)\w*)"
    r"|\b(?:el|los|su|sus|mi|un)\s+(?:pin|token)(?:es|s)?\b"
    r"|(?<!palabra )(?<!palabras )\bclaves?\s+(?:de\s+)?(?:acceso|usuari[oa]s?|ingreso|inicio|sesion|login|secretas?)\b"
    r"|\b(?:la|las|su|sus|mi|mis|una|unas|cada|cuya|cuyas|con|sin)\s+claves?\b(?!\s+del?\s+exito)"
    r"|\bclaves?\s+" + _ARTICULO + r"\s+(?:\w+\s+)?" + _PERSONA + r"\b"
    r"|\b(?:usuario|login)s?\s+y\s+(?:la\s+)?(?:clave|contrasena)s?\b"
)
# Nombre técnico de columna: «usu_clave», «USUCLAVE», «usu_password», «pactelefono», «GPAEMAIL».
_NOMBRE_TECNICO_RE = re.compile(r"[a-z0-9]+(?:_[a-z0-9]+)+|\b(?:usu|pac|gpa|ccm)[a-z0-9]{3,}\b")

# ---------------- datos personales ----------------
# Contacto e identificación. «Por teléfono» o «enviadas por correo» son un canal, no un dato de alguien: se
# niega cuando el dato es DE una persona, cuando se pide expresamente o cuando se busca a alguien por su documento.
_DATO = (r"(?:telefonos?|celular(?:es)?|whatsapp|correos?(?:\s+electronicos?)?|e-?mails?|cedulas?"
         r"|numeros?\s+de\s+(?:telefono|celular|contacto|documento|identificacion|cedula)"
         r"|documentos?\s+de\s+identidad|datos\s+personales|datos\s+de\s+contacto)")
_PEDIR = (r"(?:dame|deme|danos|dime|digame|muestrame|muestra|mostrar|ver|necesito|quiero|quisiera|requiero|pasame"
          r"|enviame|consultar?|buscar?|saber|conocer|traer?|traeme|cual\s+es|cuales\s+son|lista\s+de|listado\s+de"
          r"|listar|listame|exporta\w*|descarga\w*)")
_CONTACTO_RE = re.compile(
    r"\b(?:" + _DATO + r"|direccion(?:es)?|documentos?)\s+(?:\w+\s+)?" + _ARTICULO + r"\s+(?:\w+\s+)?" + _PERSONA + r"\b"
    r"|\b" + _PEDIR + r"\s+(?:(?:el|la|los|las|su|sus|un|una|unos|unas|me|todos|todas|de|del)\s+){0,3}" + _DATO + r"\b"
    r"|\bdireccion(?:es)?\s+de\s+(?:residencia|domicilio|vivienda|(?:la|su)\s+casa)\b|\bdonde\s+viven?\b"
    r"|\b(?:cedula|documento|identificacion|cc)\s+(?:numero\s+|no\.?\s+|n\s+)?\d{5,}\b"
    r"|\bnombres?(?:\s+completos?)?(?:\s+y\s+apellidos?)?\s+" + _ARTICULO
    + r"\s+(?:pacientes?|hij[oa]s?|familiar(?:es)?|acudientes?|acompanantes?)\b"
    r"|\bfechas?\s+de\s+nacimiento\s+" + _ARTICULO + r"\b"
)
# Fechas y familia de una persona: se niega si pide personas (una lista ya lo es) o a alguien en particular.
_FECHAS_PRIVADAS_RE = re.compile(
    r"\bcumpleanos\b|\bcumplen?\s+anos\b|\bfechas?\s+de\s+nacimiento\b|\bnacio\b|\bnacieron\b|\bhij[oa]s?\b"
)
# Salud y estado de una persona: una lista por categoría es un agregado; se niega si es por persona.
_CATEGORIAS_PRIVADAS_RE = re.compile(
    r"\bvacunas?\b|\bvacunad[oa]s?\b|\bestado\s+civil\b|\bgrupo\s+sanguineo\b|\btipo\s+de\s+sangre\b"
)
# «…dame el listado con teléfono y documento»: una lista que trae el dato de cada persona.
_LISTA_CON_DATO_RE = re.compile(
    r"\b(?:lista(?:do)?|detalle|tabla)\b[^.?!]*\bcon\s+(?:(?:el|la|los|las|su|sus)\s+)?"
    r"(?:nombres?|telefonos?|celular(?:es)?|correos?|e-?mails?|cedulas?|documentos?|direccion(?:es)?)\b"
)
_LISTA_RE = re.compile(r"\blista(?:do|r|me)?\b|\bnombres?\b|\bapellidos?\b")
_POR_PERSONA_RE = re.compile(
    r"\bquien(?:es)?\b|\bcon\s+nombre\b|\b(?:que|cuales)\s+" + _PERSONA + r"\b"
    r"|\b(?:lista(?:do)?|nombres?)\s+de\s+(?:(?:los|las)\s+)?" + _PERSONA + r"\b"
    r"|\b(?:de|por)\s+cada\s+" + _PERSONA + r"\b|\bpor\s+" + _PERSONA + r"\b"
)
# Alguien en particular: «la enfermera Pérez», «el doctor X», «paciente Juan».
_ALGUIEN_RE = re.compile(
    r"\b(?:enfermer[oa]|doctor[a]?|dra?\.?|médic[oa]|medic[oa]|señor[a]?|sra?\.?|colaborador[a]?|emplead[oa]"
    r"|paciente|jef[ea]|auxiliar|asesor[a]?)\s+(?:[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+|[A-Z]\b)"
)
# La pregunta pide solo una cifra.
_AGREGADO_RE = re.compile(
    r"\bcuant[oa]s?\b|\b(?:numero|cantidad|total|conteo|porcentaje|proporcion|promedio|distribucion)\s+de\b"
    r"|\bque\s+porcentaje\b"
)


def _clases_de_columnas_nombradas(texto: str) -> set:
    """Clases sensibles de los nombres técnicos de columna que trae la pregunta."""
    nombres = set(_NOMBRE_TECNICO_RE.findall(texto)) - {"paciente", "pacientes"}   # palabras, no columnas
    return {clase_sensible(nombre) for nombre in nombres} - {None}


def clasificar_solicitud(pregunta) -> str | None:
    """``"credencial"`` o ``"personal"`` si la pregunta pide algo que el asistente no entrega; None si no."""
    original = str(pregunta or "")
    texto = re.sub(r"\s+", " ", plegar(original)).strip()
    if not texto:
        return None
    nombradas = _clases_de_columnas_nombradas(texto)
    if _CREDENCIAL_RE.search(texto) or CREDENCIAL in nombradas:
        return CREDENCIAL
    if _LISTA_CON_DATO_RE.search(texto):
        return PERSONAL
    return PERSONAL if _pide_dato_personal(original, texto, PERSONAL in nombradas) else None


def _pide_dato_personal(original: str, texto: str, nombra_columna: bool) -> bool:
    alguien = bool(_ALGUIEN_RE.search(original))
    por_persona = alguien or bool(_POR_PERSONA_RE.search(texto))
    solo_cifra = bool(_AGREGADO_RE.search(texto)) and not por_persona
    lista = bool(_LISTA_RE.search(texto)) and not solo_cifra
    reglas = (
        (nombra_columna, not solo_cifra),                               # «por pactelefono»
        (bool(_CONTACTO_RE.search(texto)), alguien or not solo_cifra),  # teléfono, correo, cédula…
        (bool(_FECHAS_PRIVADAS_RE.search(texto)), por_persona or lista),  # cumpleaños, hijos
        (bool(_CATEGORIAS_PRIVADAS_RE.search(texto)), por_persona),     # vacunas, estado civil
    )
    return any(menciona and pide for menciona, pide in reglas)


def resultado_negativa(clase: str, message: str) -> dict:
    """Resultado del turno: sale por la ruta ``out_of_scope`` que el motor, la app, el evaluador y la memoria
    ya entienden (y que corta el seguimiento)."""
    return {
        "status": "not_found", "route": "out_of_scope", "answer": NEGATIVA[clase], "sources": [],
        "not_found_reason": "solicitud_sensible", "privacy_block": clase, "question": message,
        "stage": f"privacidad/{clase}", "conversation_kind": CLASE_CONVERSACION[clase],
    }


class SolicitudSensibleMixin:
    """Turno del QueryEngine que pide credenciales o datos personales: negativa fija."""

    def _turno_fijo(self, message, text, root):
        """Turno que se responde con un texto fijo: la negativa por datos sensibles o el portero."""
        return self._solicitud_sensible_turn(message, text) or self._portero_turn(message, text, root)

    def _solicitud_sensible_turn(self, message, text):
        """Resultado de la negativa, o None si el mensaje no pide nada sensible (flujo normal).

        Con una contrapregunta pendiente, como el portero (spec 015, FR-4): la negativa no toca el
        estado del motor y lleva ``conserva_contrapregunta`` para que la sesión no la olvide."""
        clase = clasificar_solicitud(message) or clasificar_solicitud(text)
        if clase is None:
            return None
        result = resultado_negativa(clase, message)
        try:
            pendiente = hay_pendiente(self)
            lineas = (f"la pregunta pide {'credenciales de acceso' if clase == CREDENCIAL else 'datos personales'}",
                      "respondido con un texto fijo, sin buscar en la documentación ni en Power BI ni usar el "
                      "modelo de lenguaje")
            if pendiente:
                result["conserva_contrapregunta"] = True
                lineas = (*lineas, "la contrapregunta pendiente se conserva")
            result = self._traced(
                "question", message, lambda: (self._think("Solicitud de datos sensibles", *lineas), result)[1])
            if pendiente:
                return result
            self._turn_interpretation = self._deferred_context_message = None
            self._remember_success(result)
            self._record_turn(text, result, via="texto")
        except Exception as exc:
            # Solo tipo y mensaje de la excepción: nunca el texto del usuario. La negativa se entrega igual.
            logger.warning("Negativa por datos sensibles sin registro del turno (%s: %s)", type(exc).__name__, exc)
        return result
