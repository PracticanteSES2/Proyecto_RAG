"""Columnas que el asistente nunca entrega: credenciales y datos personales (specs/017-columnas-sensibles).

Dos clases, decididas por el NOMBRE de la columna (y de su tabla), sin leer ningún valor:

``"credencial"``  clave, password, contraseña, token, secreto, hash, pin, login… (``usu_clave``, ``USUCLAVE``,
                  ``usu_password``). Prohibida SIEMPRE y por toda vía: ni se lista, ni agrupa, ni filtra, ni se
                  cuenta, ni se sondea su dominio. Ninguna variable de entorno la habilita.
``"personal"``    contacto, identificación y vida privada de una persona identificable (paciente, colaborador,
                  estudiante, familiar): teléfono, correo, dirección, documento, fecha de nacimiento o cumpleaños,
                  nombres de pacientes e hijos. No se lista ni se usa para agrupar o filtrar por persona. Sí
                  admite AGREGADOS que no identifican: contarla (``DISTINCTCOUNT``), acotarla por fechas o
                  preguntar si está vacía (ver ``referencias_sensibles``).

Lo que NO es sensible aquí: el nombre de un profesional como dimensión operativa (médico tratante, usuario que
gestionó), edad, sexo, EPS, estado civil o «tiene hijos» (categorías que solo dan distribuciones). El nombre de
una persona sí lo es en las tablas que son un registro de pacientes, familiares o datos privados (``PACIENTES``,
``HIJOS``, ``DATOS PERSONALES``, ``ESTUDIANTES``…); el de un colaborador (``COLABORADORES[NOMBRE_COMPLETO]``) no.

Configuración (listas separadas por coma; cada elemento es ``TABLA[COLUMNA]`` exacto o una parte del nombre de
la columna, sin tildes ni signos):

``POWERBI_CREDENTIAL_COLUMNS``        columnas adicionales tratadas como credencial.
``POWERBI_PERSONAL_COLUMNS``          columnas adicionales tratadas como dato personal.
``POWERBI_NOMINAL_COLUMNS``           columnas adicionales cuyos valores son nombres de personas (ver
                                      ``es_nominal``).
``POWERBI_PERSONAL_ALLOWED_COLUMNS``  excepciones (``TABLA[COLUMNA]`` o nombre exacto) a la clase «personal»
                                      cuando el patrón acierta de más. Nunca levanta una credencial.
``POWERBI_DETAIL_ALLOWED_COLUMNS``    (ya existía, ``src/semantic/detail_list.py``) las columnas que el
                                      propietario decidió mostrar en los listados de detalle también son una
                                      excepción a «personal»; tampoco levanta una credencial.
"""
from __future__ import annotations

import os
import re

from src.comun.dax_texto import (
    funcion_envolvente,
    nombres_entre_corchetes,
    referencias_con_posicion,
    sin_literales,
)
from src.comun.texto import llave, normalizar

CREDENCIAL = "credencial"
PERSONAL = "personal"

# Lo que se le dice al usuario (sin nombres técnicos) cuando pide o se llegaría a consultar algo así.
MENSAJE_NEGATIVA = (
    "No puedo entregar datos personales (como nombres, documentos, teléfonos, correos, direcciones o fechas "
    "de nacimiento) ni credenciales de acceso. Sí puedo darte cifras agregadas que no identifican a nadie: "
    "totales, promedios o la distribución por servicio, área o cargo."
)

# ---------------- credenciales ----------------
_CREDENCIAL_PARTES = (
    "clave", "pass", "pwd", "contrasen", "secret", "credencial", "token", "apikey", "hash", "login",
)
# Palabras cortas: solo como palabra completa del nombre («USU_PIN», no «AINTIPING»).
_CREDENCIAL_PALABRAS = frozenset({"pin", "otp", "salt"})
_CREDENCIAL_SUFIJOS = ("usupin",)

# ---------------- datos personales ----------------
_PERSONAL_PARTES = (
    # contacto
    "telefon", "celular", "whatsapp", "email", "correo", "numcontacto", "numemergencia", "nomemergencia",
    # identificación
    "numdoc", "nrodoc", "numerodocumento", "cedula", "identificacion", "pacienteiden", "idpaciente",
    "documentoidentidad", "usudocumento", "libretamilitar", "pasaporte",
    # nombres de pacientes y de sus allegados
    "pacnom", "gpanom", "gpasegnom", "pacprinom", "pacsegnom", "nombrepaciente", "pacientenombre",
    "gpaape", "gpasegape", "pacape", "pacpriape", "pacsegape",
    "nomapepaciente", "encargadopaciente", "acudiente", "acompanante", "vocero", "compannero", "companero",
    "nombrehijo", "nommascota",
    # vida privada
    "nacimiento", "fechanac", "cumpleano",
)
_PERSONAL_NOMBRES = frozenset({"documento", "paciente", "firma", "photo", "foto"})
# Partes del nombre propio de una persona: nunca son una dimensión operativa.
_NOMBRE_PROPIO_RE = re.compile(r"^(?:primer|segundo)(?:nombre|nomb|apellido)$|^nom[1-4]$")
# Nombre genérico de persona: solo es personal en una tabla que es un registro de personas.
_NOMBRE_GENERICO_RE = re.compile(
    r"^(?:usu)?(?:nombres?|apellidos?)(?:completo|comp|com)?$|^nom(?:bre)?(?:completo|comp|com)$"
    r"|^(?:nombres?|apellidos?)(?:usuario|colaborador|empleado)$"
)
# Apellido con marca de personal operativo (usuario, colaborador, quien elaboró…): se trata como nombre genérico.
_MARCA_OPERATIVA_RE = re.compile(r"usu|colaborador|elaboro|medico|profesional|enc|asesor|auditor|registra")
# Tablas que son un registro de pacientes, de familiares o de datos privados. El nombre de un colaborador
# (COLABORADORES, facturador, asesor, médico tratante) es una dimensión operativa: no se bloquea.
_TABLA_DE_PERSONAS_RE = re.compile(r"pacientes?$|^pacientes?|^dimpaciente|^hijos?$|datospersonales|estudiante")
# «TIPO DOCUMENTO», «TIPODOC»: la clase del documento, no el documento.
_TIPO_RE = re.compile(r"^tip(?:o|ode)?(?=doc|iden)")

# Agregaciones que no devuelven el valor de la columna.
_CONTEOS = frozenset({"COUNT", "COUNTA", "COUNTBLANK", "DISTINCTCOUNT", "DISTINCTCOUNTNOBLANK", "ISBLANK"})
_RECORREN = frozenset({"COUNTROWS", "COUNTX", "COUNTAX", "SUMX", "AVERAGEX"})
_PARTES_DE_FECHA = frozenset({"MONTH", "YEAR", "DAY"})
_QUITAN_FILTRO = frozenset({"ALL", "ALLSELECTED", "REMOVEFILTERS", "ALLNOBLANKROW"})
_FILTRAN = frozenset({"CALCULATE", "SUMMARIZECOLUMNS", "KEEPFILTERS"})
_CONDICION = frozenset({"FILTER", "CALCULATE", "AND", "OR", "NOT"})
_RANGO_RE = re.compile(r"^(?:>=|<=|>|<)\s*(?:DATE|TODAY|NOW|EOMONTH|EDATE)\s*\(", re.IGNORECASE)
_VACIO_RE = re.compile(r'^(?:<>|=)\s*(?:BLANK\s*\(\s*\)|"")', re.IGNORECASE)


def _lista(variable: str) -> list[str]:
    return [parte.strip() for parte in str(os.getenv(variable) or "").split(",") if parte.strip()]


def _en_lista(variable: str, tabla, columna, exacto: bool = False) -> bool:
    """¿La columna está en la lista de la variable? ``TABLA[COL]`` exacto o parte (o nombre exacto) de la columna."""
    clave = llave(columna)
    for elemento in _lista(variable):
        calificado = re.match(r"^'?(?P<tabla>[^'\[]*)'?\[(?P<columna>[^\]]+)\]$", elemento)
        if calificado:
            if llave(calificado.group("tabla")) == llave(tabla) and llave(calificado.group("columna")) == clave:
                return True
            continue
        parte = llave(elemento)
        if parte and (parte == clave if exacto else parte in clave):
            return True
    return False


def es_credencial(columna, tabla=None) -> bool:
    """¿El nombre es de una credencial de acceso (clave, contraseña, token, secreto, hash, pin, login)?"""
    clave = llave(columna)
    if not clave:
        return False
    if any(parte in clave for parte in _CREDENCIAL_PARTES) or clave.endswith(_CREDENCIAL_SUFIJOS):
        return True
    if set(normalizar(columna).split()) & _CREDENCIAL_PALABRAS:
        return True
    return _derivada(columna, tabla) == CREDENCIAL or _en_lista("POWERBI_CREDENTIAL_COLUMNS", tabla, columna)


def _es_personal(columna, tabla) -> bool:
    clave = llave(columna)
    if not clave:
        return False
    if _derivada(columna, tabla) == PERSONAL or _en_lista("POWERBI_PERSONAL_COLUMNS", tabla, columna):
        return True
    if _TIPO_RE.match(clave):
        return False
    return _dato_personal(clave) or _nombre_de_persona(clave, llave(tabla))


def _dato_personal(clave: str) -> bool:
    """Contacto, identificación o vida privada, por el nombre compacto de la columna."""
    if clave in _PERSONAL_NOMBRES or clave.startswith("documento"):
        return True
    return any(parte in clave for parte in _PERSONAL_PARTES) or ("direccion" in clave and "direccionam" not in clave)


def _nombre_de_persona(clave: str, tabla: str) -> bool:
    """Nombre propio (siempre) o nombre genérico en una tabla de pacientes, familiares o datos privados."""
    apellido = "apelli" in clave   # también abreviado: «GPAAPELLI»
    if _NOMBRE_PROPIO_RE.match(clave) or (apellido and not _MARCA_OPERATIVA_RE.search(clave)):
        return True
    return bool(_TABLA_DE_PERSONAS_RE.search(tabla)) and (apellido or bool(_NOMBRE_GENERICO_RE.match(clave)))


def clase_sensible(columna, tabla=None) -> str | None:
    """``"credencial"``, ``"personal"`` o None según el nombre de la columna (y el de su tabla)."""
    if es_credencial(columna, tabla):
        return CREDENCIAL
    if _es_personal(columna, tabla) and not any(
        _en_lista(variable, tabla, columna, True)
        for variable in ("POWERBI_PERSONAL_ALLOWED_COLUMNS", "POWERBI_DETAIL_ALLOWED_COLUMNS")
    ):
        return PERSONAL
    return None


def es_sensible(columna, tabla=None) -> bool:
    """¿La columna no puede listarse, agruparse, filtrarse por valor ni sondearse?"""
    return clase_sensible(columna, tabla) is not None


# ---------------- columnas calculadas ----------------
# (llave de tabla, llave de columna) -> clase de las columnas calculadas que exponen un dato sensible, aunque
# su nombre no lo diga: «NOMBRE_COMP = UPPER(CONCATENATE(GPANOMBRE, …))» es el nombre del paciente.
_DERIVADAS: dict[tuple[str, str], str] = {}
# Funciones que devuelven el valor (o un pedazo) de su argumento: lo que envuelven sigue identificando.
_EXPONEN = frozenset({
    "CONCATENATE", "COMBINEVALUES", "UPPER", "LOWER", "TRIM", "LEFT", "RIGHT", "MID", "SUBSTITUTE", "REPLACE",
    "COALESCE", "FORMAT", "RELATED", "LOOKUPVALUE", "VALUE", "CONVERT", "SELECTEDVALUE", "UNICHAR",
})
_SIN_TABLA_RE = re.compile(r"(?<![\w\]'\"])\[((?:[^\]]|\]\])+)\]")


def _derivada(columna, tabla):
    return _DERIVADAS.get((llave(tabla), llave(columna))) if _DERIVADAS and tabla else None


def _expone(texto: str, inicio: int) -> bool:
    """¿El valor de la referencia llega tal cual (o en pedazos de texto) al resultado de la expresión?"""
    funcion, donde = funcion_envolvente(texto, inicio)
    while funcion is not None:
        if funcion not in _EXPONEN:
            return False
        funcion, donde = funcion_envolvente(texto, donde)
    return True


def clase_derivada(expresion, tabla=None) -> str | None:
    """Clase de una columna calculada por su expresión: credencial si nombra una; personal si devuelve un dato
    personal (concatenarlo, pasarlo a mayúsculas, darle formato); None si solo deriva una categoría que no
    identifica (edad, mes, ¿está vacío?). Las referencias sin tabla son de la tabla de la columna."""
    texto = sin_literales(expresion)
    usos = [(clase_sensible(columna, de_tabla), inicio) for de_tabla, columna, inicio in _usos(texto, tabla)]
    if any(clase == CREDENCIAL for clase, _ in usos):
        return CREDENCIAL
    return PERSONAL if any(clase == PERSONAL and _expone(texto, inicio) for clase, inicio in usos) else None


def _usos(texto: str, tabla) -> list[tuple]:
    """[(tabla, columna, inicio)] de las referencias del texto; las que van sin tabla son de ``tabla``."""
    calificadas = referencias_con_posicion(texto)
    ocupado = {posicion for _, _, inicio, fin in calificadas for posicion in range(inicio, fin)}
    return [(t, c, inicio) for t, c, inicio, _ in calificadas] + [
        (tabla, match.group(1), match.start()) for match in _SIN_TABLA_RE.finditer(texto)
        if match.start() not in ocupado
    ]


def _nombre(item: dict):
    return item.get("name") or item.get("Name")


def _columnas_calculadas(catalogo) -> list[tuple]:
    """[(tabla, columna, expresión)] de las columnas calculadas de un catálogo técnico."""
    tablas = catalogo.get("tables") if isinstance(catalogo, dict) else None
    filas = [(_nombre(tabla), columna) for tabla in _dicts(tablas) for columna in _dicts(tabla.get("columns"))]
    filas = [(tabla, _nombre(columna), columna.get("expression") or columna.get("Expression"))
             for tabla, columna in filas]
    return [fila for fila in filas if all(fila) and isinstance(fila[2], str)]


def _dicts(items) -> list[dict]:
    return [item for item in items or [] if isinstance(item, dict)]


def registrar_columnas_calculadas(catalogo) -> None:
    """Registra las columnas calculadas del catálogo técnico de un modelo (``{"tables": [{"name", "columns":
    [{"name", "expression"}]}]}``) que exponen un dato sensible: desde ahí ``clase_sensible`` las trata igual
    que a la columna de origen. Lo llaman quienes cargan el catálogo (``ModelSchema``, el índice de
    dimensiones); dos pasadas cubren una columna calculada sobre otra."""
    calculadas = _columnas_calculadas(catalogo)
    for _ in range(2 if calculadas else 0):
        for tabla, columna, expresion in calculadas:
            clase = clase_derivada(expresion, tabla)
            if clase:
                _DERIVADAS[(llave(tabla), llave(columna))] = clase


# Columnas cuyos VALORES son nombres de personas aunque sean una dimensión operativa (facturador, asesor,
# médico, usuario que gestionó): se puede agrupar por ellas, pero sus valores no se citan en descripciones de
# opciones ni en notas de filtros.
_NOMINAL_RE = re.compile(
    r"facturador|asesor|medic[oa]|doctor|profesional|especialista|enfermer|auditor|colaborador|emplead"
    r"|funcionari|usuario|^usu(?:descri|nom|ape)|responsable|encargad|elabor[oa]|registra|solicitante|digitador"
    r"|cajer[oa]|cirujano|anestesi|terapeuta|instrumentador|gmenomcom|apellido"
    r"|^nom(?:bres?)?(?:completo|comp|com)?$|^nombres?[a-z]*(?:entrega|recibe|registra|solicita|seguimiento)$"
)
_NO_NOMINAL_RE = re.compile(r"^(?:tip|estado|cod|id|oid|num|nro|fecha|hora|cant|total|valor|vlr|tiempo|dias)")


def es_nominal(columna, tabla=None) -> bool:
    """¿Los valores de la columna son nombres de personas (o es sensible)? Por el nombre de la columna:
    ``FACTURADOR``, ``ASESOR``, ``Nombre_Medico``, ``NOMBRE_COMPLETO``, ``usu_nombres``…"""
    if es_sensible(columna, tabla) or _en_lista("POWERBI_NOMINAL_COLUMNS", tabla, columna):
        return True
    clave = llave(columna)
    return bool(clave) and not _NO_NOMINAL_RE.match(clave) and bool(_NOMINAL_RE.search(clave))


def _campo(item):
    """Lo que nombra la columna de un elemento: el ``field`` de un filtro o el propio elemento."""
    return item.get("field") if isinstance(item.get("field"), dict) else item


def sin_sensibles(items) -> list:
    """Los elementos (campos de visual, filtros del informe, valores documentados: dicts con ``column`` y
    ``table``, o con ``field``) cuya columna no es sensible. Lo que no es un dict se conserva."""
    return [item for item in items or [] if not isinstance(item, dict)
            or not es_sensible(_campo(item).get("column"), _campo(item).get("table"))]


def columnas_consultables(columns) -> list:
    """[(tabla, columna, …)] sin las columnas sensibles: lo que la caché de dominios puede consultar."""
    return [item for item in columns or [] if not es_sensible(item[1], item[0])]


def _uso_agregado(texto: str, inicio: int, fin: int) -> bool:
    """¿Esta aparición de una columna personal solo cuenta, acota por fecha o mira si está vacía?"""
    funcion, donde = funcion_envolvente(texto, inicio)
    despues = texto[fin:].lstrip()
    unica = texto[:inicio].rstrip().endswith("(") and despues.startswith(")")
    if unica:
        return funcion in _CONTEOS | _PARTES_DE_FECHA or _tabla_inofensiva(texto, funcion, donde)
    return funcion in _CONDICION and bool(_RANGO_RE.match(despues) or _VACIO_RE.match(despues))


def _tabla_inofensiva(texto: str, funcion, donde: int) -> bool:
    """``VALUES(T[c])`` que solo se cuenta o se recorre, o ``ALL(T[c])`` que solo quita o acota un filtro."""
    exterior, donde_exterior = funcion_envolvente(texto, donde)
    primer_argumento = texto[donde_exterior:donde].rstrip().endswith("(")
    if funcion in ("VALUES", "DISTINCT"):
        return exterior in _RECORREN and primer_argumento       # COUNTROWS(VALUES(T[c])), SUMX(VALUES(T[c]), …)
    if funcion not in _QUITAN_FILTRO:
        return False
    if exterior == "FILTER":                                    # FILTER(ALL(T[c]), …) como filtro de la consulta
        return primer_argumento and funcion_envolvente(texto, donde_exterior)[0] in _FILTRAN
    return exterior == "CALCULATE"


def referencias_sensibles(dax) -> list[dict]:
    """Usos prohibidos de columnas sensibles en un texto DAX: [{"referencia", "clase"}] (vacío si no hay).

    Credencial: cualquier mención, con o sin tabla. Personal: toda mención que no sea un agregado que no
    identifica (contarla, acotarla por fecha, preguntar si está vacía, quitarle el filtro)."""
    texto = sin_literales(dax)
    hallazgos, vistos = [], set()

    def anotar(referencia, clase):
        if referencia not in vistos:
            vistos.add(referencia)
            hallazgos.append({"referencia": referencia, "clase": clase})

    calificadas = referencias_con_posicion(texto)
    for tabla, columna, inicio, fin in calificadas:
        clase = clase_sensible(columna, tabla)
        if clase == CREDENCIAL or (clase == PERSONAL and not _uso_agregado(texto, inicio, fin)):
            anotar(f"{tabla}[{columna}]", clase)
    con_tabla = {columna for _, columna, _, _ in calificadas}
    for nombre in nombres_entre_corchetes(texto):
        if nombre not in con_tabla and es_credencial(nombre):
            anotar(f"[{nombre}]", CREDENCIAL)
    return hallazgos


def error_por_columnas_sensibles(dax, semantic_model=None) -> dict | None:
    """Resultado de error (forma de ``PowerBIProvider.execute_dax``) si la consulta no se puede enviar, o None."""
    hallazgos = referencias_sensibles(dax)
    if not hallazgos:
        return None
    return {
        "status": "error", "error_type": "sensitive_columns", "semantic_model": semantic_model,
        "sensitive_columns": [item["referencia"] for item in hallazgos],
        "sensitive_classes": sorted({item["clase"] for item in hallazgos}),
        "error": MENSAJE_NEGATIVA,
    }
