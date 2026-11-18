"""Credenciales y datos personales: clasificación por nombre y guardianes (specs/017-columnas-sensibles).

Sin Power BI, catálogos ni LLM: los nombres de columna son los del inventario de los 43 modelos (solo nombres).

    python -X utf8 -m unittest tests.privacidad.test_columnas_sensibles
"""
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.chatbot.query_engine import QueryEngine  # noqa: E402
from src.comun.columnas_sensibles import (  # noqa: E402
    CREDENCIAL,
    MENSAJE_NEGATIVA,
    PERSONAL,
    clase_sensible,
    referencias_sensibles,
    registrar_columnas_calculadas,
)
from src.dax.column_guard import GuardedQueryPlanDAXGenerator, sensitive_plan_columns  # noqa: E402
from src.dax.guardian_sensibles import respuesta_bloqueo, revisar_dax  # noqa: E402
from src.dax.query_plan_dax_generator import QueryPlanDAXGenerator  # noqa: E402
from src.providers.domain_cache import DomainCache  # noqa: E402
from src.semantic.detail_list import is_private_column, rank_dimension_columns  # noqa: E402
from src.semantic.resolucion.dimensiones import DimensionesMixin  # noqa: E402

MODELO = "TABLERO GESTION HUMANA"

# (tabla, columna) del inventario real.
CREDENCIALES = [
    ("usuario", "usu_clave"), ("usuario", "usu_password"), ("usuariosolicitante", "usu_clave"),
    ("USUARIOS", "USUCLAVE"), ("USUARIOS", "USUULTCLAVE"), ("USUARIOS", "USURECPWDCOD"),
    ("USUARIOS", "USUPLATLOGIN"), ("ASESORES", "USUCLAVE"), ("DIM_USUARIOS", "usu_clave"),
    ("CITAS MEDICAS", "CMCLAVEPAGO"), ("X", "Contraseña"), ("X", "API_TOKEN"), ("X", "USU_PIN"),
    ("X", "password_hash"), ("X", "ClientSecret"),
]
PERSONALES = [
    # contacto
    ("CITAS_ASIGNADAS", "TELEFONO_PACIENTE"), ("EN_ESPERA", "pactelefono"), ("PACIENTES", "GPAEMAIL"),
    ("DATOS PERSONALES", "Celular"), ("DATOS PERSONALES", "TelefonoEmergencia"), ("DATOS PERSONALES", "Email"),
    ("DATOS PERSONALES", "Direccion"), ("AMBULATORIO", "PACDIRECCION"), ("usuario", "usu_correo"),
    ("Enviadas", "Celular"), ("ENCUESTAS_2026", "PACTELEFONO"), ("DISPONIBILIDAD", "NumContacto"),
    # identificación
    ("PACIENTES", "pacnumdoc"), ("EGRESOS", "Cedula"), ("INGRESOS", "DOCUMENTO"),
    ("CITAS_ASIGNADAS", "DOCUMENTO_PACIENTE"), ("COLABORADORES", "usu_documento"), ("Eventos", "Documento de Identidad"),
    ("EGRESOS_HOSPI", "IDENTIFICACION"), ("ASESORES", "NumeroDocumento"), ("FACTURACION", "NUMDOCPACIENTE"),
    # nombres de pacientes y allegados
    ("PACIENTES", "gpanomcom"), ("CITAS MEDICAS", "CCMPACNOM"), ("INTERCONSULTAS", "NOMBRE_PACIENTE"),
    ("ANTIBIOTICOS", "PACIENTE"), ("CIRUGIAS", "PRIMER_APELLIDO"), ("CONSULTAS URGENCIAS", "NOM1"),
    ("HIJOS", "NOMBRE_HIJO"), ("HIJOS", "PrimerNombre"), ("Base de datos", "NOMBRE DEL ACUDIENTE"),
    ("PACIENTES EMERGENCIA", "TELEFONO ACOMPAÑANTE"), ("DATOS PERSONALES", "NomCompannero"),
    # vida privada
    ("COLABORADORES", "FECHANACIMIENTO"), ("COLABORADORES", "DIA_CUMPLEAÑOS"), ("COLABORADORES", "FECHA CUMPLEAÑOS"),
    ("Base de datos", "FECHA DE NACIMIENTO"), ("DATOS PERSONALES", "photo"),
    # nombres en un registro de personas
    ("ESTUDIANTES", "NOMBRE COMPLETO"), ("PACIENTES_OBSERVADOS", "NOMBRE"), ("DIM_PACIENTE", "NOMBRE_COMPLETO"),
]
# No se bloquean: dimensiones operativas y categorías que solo dan distribuciones.
PERMITIDAS = [
    ("CITAS_ASIGNADAS", "NOMBRE_MEDICO"), ("AGENDA_ESPECIALISTAS", "GMENOMCOM"), ("LAVANDERIA", "usu_apellidos"),
    ("GESTION_CAMAS", "usu_nombres"), ("BOLETIN", "APELLIDOS_USUARIO"), ("FACTURACION", "NOM_AUDITOR_MED"),
    ("CITAS_ASIGNADAS", "NOMBRE_USUARIO"), ("ASEGURADORA", "TERNOMCOM"), ("ASEGURADORAS", "NOMBRE"),
    ("CAMAS DISPONIBLES", "HSUNOMBRE"), ("CARGOS", "carnombre"), ("COLABORADORES", "gdpnombre"),
    ("COLABORADORES", "EDAD"), ("COLABORADORES", "RANGO_EDAD"), ("COLABORADORES", "Estadocivil"),
    ("COLABORADORES", "TIENE_HIJOS"), ("COLABORADORES", "Cantidad_Hijos"), ("COLABORADORES", "profesion"),
    ("DATOS PERSONALES", "Genero"), ("ESQUEMAS VACUNACION", "NOMBREVACUNA"), ("ESQUEMAS VACUNACION", "Nom_vacuna"),
    ("CONTROL DOCUMENTOS", "TIPDOCUMENTO"), ("PACIENTES EMERGENCIA", "TIPO DOCUMENTO"), ("CARTERA", "ESTADODOCUMENTO"),
    ("CIRUGIAS", "AINTIPING"), ("CITAS MEDICAS", "CCMREPINS"), ("ENCUESTAS_2026", "Llave_Pregunta"),
    ("CONSULTAS", "ATENCIONES_CUMPLEN"), ("TIEMPOS", "CUMPLE"), ("EGRESOS", "SEXO"), ("CIRUGIAS", "EPS"),
    ("CERTIFICADOS", "nombre"),
    # Decisión del usuario: el nombre de un colaborador es una dimensión operativa (agrupar, ranking, filtro).
    ("COLABORADORES", "NOMBRE_COMPLETO"), ("COLABORADORES", "usu_nombres"), ("COLABORADORES", "usu_apellidos"),
    ("FACTURADORES", "FACTURADOR"), ("ASESORES", "ASESOR"), ("TIEMPOS_DISPENSACION", "USUDESCRI"),
    ("Asistentes", "Nombre"), ("REFERENCIA", "DIRECCIONAMIENTO"), ("CITAS", "FECHA_FIRMA"),
]


def _refs(dax):
    return [item["referencia"] for item in referencias_sensibles(dax)]


class ClasificacionTest(unittest.TestCase):
    def test_credenciales_del_inventario(self):
        for tabla, columna in CREDENCIALES:
            self.assertEqual(clase_sensible(columna, tabla), CREDENCIAL, f"{tabla}[{columna}]")
            self.assertEqual(clase_sensible(columna), CREDENCIAL, f"[{columna}] sin tabla")

    def test_credencial_incrustada_en_el_nombre(self):
        """«clave», «pwd» y «pass» dentro del nombre, con cualquier prefijo o sufijo."""
        for columna in ("ULTCLAVE", "USUULTCLAVE", "RECPWDCOD", "USURECPWDCOD", "USUPASS", "PASSUSU", "usu_pwd",
                        "CLAVEANTERIOR", "FECHA_CAMBIO_CLAVE", "PWD", "clave", "Password2", "UsuPasswd"):
            self.assertEqual(clase_sensible(columna), CREDENCIAL, columna)
            self.assertEqual(clase_sensible(columna, "USUARIOS"), CREDENCIAL, columna)
        for tabla, columna in (("usuario", "usu_clave"), ("usuario", "usu_password"),
                               ("usuariosolicitante", "usu_clave"), ("usuariosolicitante", "usu_password"),
                               ("DIM_USUARIOS", "usu_clave"), ("USUARIOS", "USUCLAVE"),
                               ("USUARIOS", "USUULTCLAVE"), ("USUARIOS", "USURECPWDCOD")):
            self.assertTrue(_refs(f"EVALUATE VALUES('{tabla}'[{columna}])"), f"{tabla}[{columna}]")
            self.assertTrue(_refs(f"EVALUATE ROW(\"n\", DISTINCTCOUNT('{tabla}'[{columna}]))"), f"{tabla}[{columna}]")

    def test_datos_personales_del_inventario(self):
        for tabla, columna in PERSONALES:
            self.assertEqual(clase_sensible(columna, tabla), PERSONAL, f"{tabla}[{columna}]")

    def test_dimensiones_operativas_y_categorias_no_se_bloquean(self):
        for tabla, columna in PERMITIDAS:
            self.assertIsNone(clase_sensible(columna, tabla), f"{tabla}[{columna}]")

    def test_apellidos_abreviados_del_paciente(self):
        for tabla, columna in (("TRIAGES_DIA", "GPAAPELLI"), ("TRIAGES_DIA", "GPASEGAPE"),
                               ("ESPERA_ADMISION", "GPAAPELLI"), ("X", "PACPRIAPE"), ("X", "PACSEGAPE")):
            self.assertEqual(clase_sensible(columna, tabla), PERSONAL, f"{tabla}[{columna}]")

    def test_columna_calculada_que_expone_un_dato_personal_lo_hereda(self):
        """NOMBRE_COMP = UPPER(CONCATENATE(GPANOMBRE, …)) es el nombre del paciente aunque su nombre no lo diga
        (caso real de Tiempos Urgencias). Lo que solo deriva una categoría (edad, mes, ¿tiene teléfono?) no."""
        catalogo = {"tables": [{"name": "TRIAGES_DIA_PRUEBA", "columns": [
            {"name": "GPANOMBRE", "expression": None},
            {"name": "NOMBRE_COMP", "expression":
                'UPPER(CONCATENATE(TRIAGES_DIA_PRUEBA[GPANOMBRE],CONCATENATE(" ",TRIAGES_DIA_PRUEBA[GPAAPELLI])))'},
            {"name": "CONTACTO", "expression": '[PACTELEFONO] & " / " & [GPAEMAIL]'},
            {"name": "CUMPLE_TXT", "expression": 'FORMAT(TRIAGES_DIA_PRUEBA[FECHANACIMIENTO], "dd/mm")'},
            {"name": "CLAVE_VISIBLE", "expression": "UPPER('USUARIOS'[USUCLAVE])"},
            {"name": "EDAD_CALC", "expression": "DATEDIFF(TRIAGES_DIA_PRUEBA[FECHANACIMIENTO], TODAY(), YEAR)"},
            {"name": "TIENE_TEL", "expression": 'IF(ISBLANK(TRIAGES_DIA_PRUEBA[PACTELEFONO]), "NO", "SI")'},
            {"name": "MES_TRIAGE", "expression": "MONTH(TRIAGES_DIA_PRUEBA[FECHA])"},
        ]}]}
        tabla = "TRIAGES_DIA_PRUEBA"
        self.assertIsNone(clase_sensible("NOMBRE_COMP", tabla), "antes de conocer el catálogo")
        registrar_columnas_calculadas(catalogo)
        for columna in ("NOMBRE_COMP", "CONTACTO", "CUMPLE_TXT"):
            self.assertEqual(clase_sensible(columna, tabla), PERSONAL, columna)
        self.assertEqual(clase_sensible("CLAVE_VISIBLE", tabla), CREDENCIAL)
        for columna in ("EDAD_CALC", "TIENE_TEL", "MES_TRIAGE"):
            self.assertIsNone(clase_sensible(columna, tabla), columna)
        self.assertTrue(_refs(f"EVALUATE VALUES('{tabla}'[NOMBRE_COMP])"))
        self.assertFalse(_refs(f"EVALUATE ROW(\"n\", DISTINCTCOUNT('{tabla}'[NOMBRE_COMP]))"))

    def test_el_esquema_del_modelo_registra_sus_columnas_calculadas(self):
        from src.dax.column_guard import ModelSchema
        ModelSchema({"tables": [{"name": "ESPERA_PRUEBA", "columns": [
            {"name": "NOM_COM", "expression": "UPPER(ESPERA_PRUEBA[GPANOMBRE] & \" \" & ESPERA_PRUEBA[GPAAPELLI])"},
        ]}]})
        self.assertEqual(clase_sensible("NOM_COM", "ESPERA_PRUEBA"), PERSONAL)

    def test_nombre_generico_solo_es_personal_en_un_registro_de_personas(self):
        self.assertEqual(clase_sensible("NOMBRE_COMPLETO", "PACIENTES URGENCIAS"), PERSONAL)
        self.assertIsNone(clase_sensible("NOMBRE_COMPLETO", "COLABORADORES"))
        self.assertIsNone(clase_sensible("NOMBRE_COMPLETO", "GESTION_CAMAS"))
        self.assertIsNone(clase_sensible("NOMBRE_COMPLETO"))

    def test_listas_configurables(self):
        with mock.patch.dict(os.environ, {"POWERBI_CREDENTIAL_COLUMNS": "USUARIOS[CODIGO_ACCESO], llavemaestra"}):
            self.assertEqual(clase_sensible("CODIGO_ACCESO", "USUARIOS"), CREDENCIAL)
            self.assertIsNone(clase_sensible("CODIGO_ACCESO", "OTRA"))
            self.assertEqual(clase_sensible("Llave Maestra SIS", "X"), CREDENCIAL)
        with mock.patch.dict(os.environ, {"POWERBI_PERSONAL_COLUMNS": "REFERENCIA[NOMBRECOMPLETO], salario"}):
            self.assertEqual(clase_sensible("NOMBRECOMPLETO", "REFERENCIA"), PERSONAL)
            self.assertEqual(clase_sensible("SALARIO_BASE", "NOMINA"), PERSONAL)
        self.assertIsNone(clase_sensible("SALARIO_BASE", "NOMINA"))

    def test_excepciones_solo_para_datos_personales(self):
        permitir = {"POWERBI_PERSONAL_ALLOWED_COLUMNS": "CARTERA[DOCUMENTO], USUCLAVE, usu_password"}
        with mock.patch.dict(os.environ, permitir):
            self.assertIsNone(clase_sensible("DOCUMENTO", "CARTERA"))
            self.assertEqual(clase_sensible("DOCUMENTO", "INGRESOS"), PERSONAL)
            self.assertEqual(clase_sensible("USUCLAVE", "USUARIOS"), CREDENCIAL, "ninguna variable habilita una clave")
            self.assertEqual(clase_sensible("usu_password", "usuario"), CREDENCIAL)

    def test_el_listado_de_detalle_nunca_habilita_una_credencial(self):
        permitir = "USUARIOS[USUCLAVE], USUCLAVE, 'PACIENTES X ASEGURADORA'[GPANOMCOM]"
        with mock.patch.dict(os.environ, {"POWERBI_DETAIL_ALLOWED_COLUMNS": permitir}):
            self.assertTrue(is_private_column("USUCLAVE", "CLAVE", "USUARIOS"))
            self.assertEqual(clase_sensible("USUCLAVE", "USUARIOS"), CREDENCIAL)
            # Decisión del propietario que ya existía: un dato de paciente que él habilita se lista, y el
            # guardián del DAX deja pasar esa consulta.
            self.assertFalse(is_private_column("GPANOMCOM", "PACIENTE", "PACIENTES X ASEGURADORA"))
            self.assertEqual(_refs("EVALUATE VALUES('PACIENTES X ASEGURADORA'[GPANOMCOM])"), [])
            self.assertTrue(is_private_column("GPANOMCOM", "PACIENTE", "OTRA TABLA"))
            self.assertTrue(_refs("EVALUATE VALUES('OTRA TABLA'[GPANOMCOM])"))
        self.assertTrue(is_private_column("Celular", "CELULAR", "DATOS PERSONALES"))
        self.assertTrue(is_private_column("FECHA CUMPLEAÑOS", None, "COLABORADORES"))
        self.assertFalse(is_private_column("HSUNOMBRE", "SERVICIO", "CAMAS DISPONIBLES"))


class GuardianDaxTest(unittest.TestCase):
    def test_credencial_prohibida_en_cualquier_forma(self):
        for dax in (
            "EVALUATE VALUES('usuario'[usu_clave])",
            "EVALUATE ROW(\"n\", COUNTROWS(VALUES('usuario'[usu_clave])))",                 # ni contarla
            "EVALUATE ROW(\"n\", DISTINCTCOUNT(USUARIOS[USUCLAVE]))",
            "EVALUATE SUMMARIZECOLUMNS('USUARIOS'[USUULTCLAVE], \"__value\", [TOTAL])",     # agrupar
            "EVALUATE ROW(\"v\", CALCULATE([TOTAL], TREATAS({\"abc\"}, 'usuario'[usu_password])))",  # filtrar
            "EVALUATE ROW(\"v\", CALCULATE([TOTAL], NOT ISBLANK('USUARIOS'[USURECPWDCOD])))",
            "EVALUATE TOPN(5, SUMMARIZECOLUMNS('ASESORES'[USUPLATLOGIN], \"v\", [CITAS]), [v], DESC)",  # ranking
            "EVALUATE SELECTCOLUMNS(usuario, \"x\", [usu_password])",                       # sin tabla
            "EVALUATE ROW(\"__card0\", COUNTROWS(VALUES('ASESORES'[USUCLAVE])))",           # sondeo de cardinalidad
        ):
            self.assertTrue(_refs(dax), dax)

    def test_dato_personal_no_se_lista_agrupa_ni_filtra_por_valor(self):
        for dax in (
            "EVALUATE VALUES('CITAS_ASIGNADAS'[TELEFONO_PACIENTE])",
            "EVALUATE TOPN(2500, FILTER(SELECTCOLUMNS(VALUES('EN_ESPERA'[pactelefono]), \"Value\", "
            "'EN_ESPERA'[pactelefono]), NOT ISBLANK([Value])), [Value], ASC)",
            "EVALUATE SUMMARIZECOLUMNS('PACIENTES'[GPAEMAIL], \"__value\", [TOTAL])",
            "EVALUATE ROW(\"v\", CALCULATE([TOTAL], TREATAS({\"3001234567\"}, 'EN_ESPERA'[pactelefono])))",
            "EVALUATE ROW(\"v\", CALCULATE([TOTAL], 'PACIENTES'[NOMBRE_COMPLETO] = \"ANA PEREZ\"))",
            "EVALUATE ROW(\"v\", CALCULATE([TOTAL], 'EGRESOS'[Cedula] IN {\"1\", \"2\"}))",
            "EVALUATE ROW(\"v\", MAX('COLABORADORES'[FECHANACIMIENTO]))",
            "EVALUATE ROW(\"v\", CONCATENATEX(VALUES('HIJOS'[NOMBRE_HIJO]), 'HIJOS'[NOMBRE_HIJO], \", \"))",
            "EVALUATE FILTER(ALL('COLABORADORES'[FECHANACIMIENTO]), 'COLABORADORES'[FECHANACIMIENTO] >= DATE(1900, 1, 1))",
            "EVALUATE TOPN(10, FILTER(ALL('DATOS PERSONALES'[Celular]), 'DATOS PERSONALES'[Celular] <> \"\"))",
            "EVALUATE TOPN(51, SUMMARIZECOLUMNS('EN_ESPERA'[gpanomcom], 'EN_ESPERA'[HSUNOMBRE], \"__value\", [N]), "
            "'EN_ESPERA'[gpanomcom], ASC)",
        ):
            self.assertTrue(_refs(dax), dax)

    def test_agregados_que_no_identifican_si_pasan(self):
        cumple = "'COLABORADORES'[FECHA CUMPLEAÑOS]"
        for dax in (
            "EVALUATE ROW(\"__value\", CALCULATE(DISTINCTCOUNT('PACIENTES'[PACNUMDOC]), "
            "TREATAS({\"UCI\"}, 'PACIENTES'[SERVICIO])))",
            "EVALUATE ROW(\"__value\", COUNTROWS(VALUES('PACIENTES'[PACNUMDOC])))",
            "EVALUATE ROW(\"__value\", COUNT('EN_ESPERA'[pactelefono]))",
            f"EVALUATE ROW(\"__value\", CALCULATE([COLABORADORES], FILTER(ALL({cumple}), {cumple} >= DATE(2026, 11, 1) "
            f"&& {cumple} < DATE(2026, 12, 1))))",
            f"EVALUATE SUMMARIZECOLUMNS('COLABORADORES'[gdpnombre], FILTER(ALL({cumple}), MONTH({cumple}) = 11), "
            "\"__value\", [COLABORADORES])",
            "EVALUATE ROW(\"v\", CALCULATE(COUNTROWS('ENCUESTAS'), NOT ISBLANK('ENCUESTAS'[PACTELEFONO])))",
            "EVALUATE ROW(\"v\", CALCULATE(COUNTROWS('ENCUESTAS'), 'ENCUESTAS'[PACTELEFONO] <> \"\"))",
            "EVALUATE SUMMARIZECOLUMNS('COLABORADORES'[Estadocivil], \"__value\", [COLABORADORES])",
            "EVALUATE TOPN(5, SUMMARIZECOLUMNS('CITAS_ASIGNADAS'[NOMBRE_MEDICO], \"__value\", [CITAS]), [__value], DESC)",
            "EVALUATE ROW(\"v\", \"usu_clave y [usu_password] dentro de un texto\")",
            "EVALUATE SUMMARIZECOLUMNS('FACTURADORES'[FACTURADOR], \"__value\", [MONTO])",
            "EVALUATE ROW(\"v\", CALCULATE([N], TREATAS({\"ANA PEREZ\"}, 'COLABORADORES'[NOMBRE_COMPLETO])))",
        ):
            self.assertEqual(_refs(dax), [], dax)

    def test_revisar_dax_devuelve_un_error_amable_sin_nombres_tecnicos(self):
        blocked = revisar_dax("EVALUATE VALUES('usuario'[usu_clave])", None, "CASOS SIGIBIOMEDICA")
        self.assertEqual((blocked["status"], blocked["error_type"]), ("error", "sensitive_columns"))
        self.assertEqual(blocked["error"], MENSAJE_NEGATIVA)
        self.assertNotIn("usu_clave", blocked["error"])
        self.assertIsNone(revisar_dax("EVALUATE ROW(\"v\", [TOTAL])", None))
        answer = respuesta_bloqueo({"semantic_model": "X"}, blocked, "query_plan_powerbi")
        self.assertEqual(answer["answer"], MENSAJE_NEGATIVA)
        self.assertNotIn("usu_clave", str(answer))


def _plan(**extra):
    return {
        "status": "ready", "mode": "scalar", "semantic_model": MODELO,
        "metric": {"label": "COLABORADORES", "table": "COLABORADORES", "dax_expression": "[COLABORADORES]",
                   "validation_status": "approved", "semantic_model": MODELO},
        "filters": [], **extra,
    }


def _categorical(table, column, value):
    return {"type": "categorical", "table": table, "column": column, "value": value, "data_type": "text"}


class _Provider:
    default_semantic_model = MODELO

    def __init__(self):
        self.calls = []

    def execute_dax(self, dax, semantic_model=None, **kwargs):
        self.calls.append(dax)
        return {"status": "success", "rows": [{"[__value]": 7}]}


class _Builder:
    dimension_fields = []

    def _technical_catalog(self, model):
        return {}


def _engine(provider):
    return QueryEngine(
        conversation_manager=None, master_metric_resolver=None, master_metric_dax_generator=None,
        metric_resolver=None, filter_resolver=None, business_filter_resolver=None,
        dax_generator=None, dax_validator=None, powerbi_provider=provider,
        rag_answer_engine=None, query_plan_builder=_Builder(),
        query_plan_dax_generator=GuardedQueryPlanDAXGenerator(QueryPlanDAXGenerator(), lambda model: {}),
    )


class GuardianPlanYMotorTest(unittest.TestCase):
    def test_plan_con_agrupacion_filtro_o_listado_sensible(self):
        self.assertEqual(sensitive_plan_columns(_plan(mode="grouped", group_by=[
            {"table": "USUARIOS", "column": "USUCLAVE"}])), ["USUARIOS[USUCLAVE]"])
        self.assertEqual(sensitive_plan_columns(_plan(filters=[
            _categorical("DATOS PERSONALES", "Celular", "3001234567")])), ["DATOS PERSONALES[Celular]"])
        self.assertEqual(sensitive_plan_columns(_plan(), [{"table": "EN_ESPERA", "column": "pactelefono"}]),
                         ["EN_ESPERA[pactelefono]"])
        self.assertEqual(sensitive_plan_columns(_plan(share_dimension={"table": "PACIENTES", "column": "GPAEMAIL"})),
                         ["PACIENTES[GPAEMAIL]"])
        por_fecha = {"type": "date_range", "table": "COLABORADORES", "column": "FECHA CUMPLEAÑOS",
                     "start": "2026-11-01", "end": "2026-12-01"}
        self.assertEqual(sensitive_plan_columns(_plan(filters=[por_fecha])), [], "acotar por fecha es un agregado")
        self.assertEqual(sensitive_plan_columns(_plan(filters=[{**por_fecha, "column": "USUCLAVE"}])),
                         ["COLABORADORES[USUCLAVE]"], "una credencial, ni por fecha")

    def test_generador_rechaza_el_plan_antes_de_armar_el_dax(self):
        generator = GuardedQueryPlanDAXGenerator(QueryPlanDAXGenerator(), lambda model: {})
        grouped = generator.generate(_plan(mode="grouped", group_by=[{"table": "USUARIOS", "column": "USUCLAVE"}]))
        self.assertEqual((grouped["status"], grouped["reason"]), ("rejected", "sensitive_columns"))
        detail = generator.generate_detail(_plan(), [{"table": "EN_ESPERA", "column": "pactelefono"}], 51)
        self.assertEqual((detail["status"], detail["reason"]), ("rejected", "sensitive_columns"))
        legit = generator.generate(_plan(mode="grouped", group_by=[{"table": "COLABORADORES", "column": "gdpnombre"}]))
        self.assertEqual(legit["status"], "generated", legit)

    def test_motor_no_envia_y_responde_con_la_negativa(self):
        for plan in (
            _plan(mode="grouped", group_by=[{"table": "ASESORES", "column": "USUCLAVE"}]),
            _plan(mode="grouped", group_by=[{"table": "EN_ESPERA", "column": "pactelefono"}]),
            _plan(filters=[_categorical("PACIENTES", "NOMBRE_COMPLETO", "ANA PEREZ")]),
        ):
            provider = _Provider()
            result = _engine(provider)._execute_query_plan(plan)
            self.assertEqual(provider.calls, [], "no se consulta Power BI")
            self.assertEqual(result["answer"], MENSAJE_NEGATIVA, result)
            self.assertNotRegex(result["answer"], r"USUCLAVE|pactelefono|NOMBRE_COMPLETO|\[")

    def test_execute_dax_bloquea_cualquier_dax_venga_de_donde_venga(self):
        provider = _Provider()
        engine = _engine(provider)
        blocked = engine._execute_dax("EVALUATE VALUES('ASESORES'[USUCLAVE])", MODELO)
        self.assertEqual(blocked["error_type"], "sensitive_columns")
        self.assertEqual(provider.calls, [])
        ok = engine._execute_dax("EVALUATE ROW(\"__value\", DISTINCTCOUNT('PACIENTES'[PACNUMDOC]))", MODELO)
        self.assertEqual(ok["status"], "success")
        self.assertEqual(len(provider.calls), 1, "el conteo legítimo sí se consulta")


class SondeoDeDominiosTest(unittest.TestCase):
    def test_la_cache_de_dominios_nunca_consulta_columnas_sensibles(self):
        provider = _Provider()
        cache = DomainCache(provider, card_probe=True)
        for tabla, columna in (("usuario", "usu_clave"), ("USUARIOS", "USUCLAVE"), ("EN_ESPERA", "pactelefono"),
                               ("COLABORADORES", "FECHA CUMPLEAÑOS"), ("PACIENTES", "NOMBRE_COMPLETO")):
            self.assertEqual(cache.get(MODELO, tabla, columna, essential=True), [], f"{tabla}[{columna}]")
        cache.prefetch(MODELO, [
            ("usuario", "usu_clave", "Text"), ("usuario", "usu_password", "Text"), ("USUARIOS", "USUPLATLOGIN", "Text"),
            ("DATOS PERSONALES", "Celular", "Text"), ("DATOS PERSONALES", "Email", "Text"),
        ])
        self.assertEqual(provider.calls, [], "ni dominio, ni lote, ni cardinalidad")

    def test_las_columnas_de_negocio_si_se_consultan(self):
        provider = _Provider()
        DomainCache(provider).get(MODELO, "COLABORADORES", "gdpnombre", essential=True)
        self.assertEqual(len(provider.calls), 1)


class _Indice(DimensionesMixin):
    def __init__(self, reports):
        self.reports = reports


def _campo(table, column, name=None, visual="tableEx"):
    return {"kind": "column", "table": table, "column": column, "display_name": name or column, "role": "Values"}


class IndiceDeDimensionesTest(unittest.TestCase):
    REPORTS = [{
        "report": "ASIGNACION DE CITAS", "semantic_model": "ASIGNACION DE CITAS",
        "pages": [{"page_name": "p1", "page_display_name": "EN ESPERA", "filters": {"f1": {
            "field": {"table": "EN_ESPERA", "column": "pactelefono"}, "values": ["3001234567"]}},
            "visuals": [{"visual_id": "v1", "visual_type": "tableEx", "fields": [
                _campo("EN_ESPERA", "pactelefono", "TELEFONO"), _campo("EN_ESPERA", "gpanomcom", "PACIENTE"),
                _campo("PACIENTES", "GPAEMAIL", "CORREO"), _campo("ASESORES", "USUCLAVE", "CLAVE"),
                _campo("EN_ESPERA", "ESPECIALIDAD"), _campo("EN_ESPERA", "NOMBRE_MEDICO", "MEDICO"),
            ]}]}],
    }]

    def test_los_campos_sensibles_de_los_visuales_no_entran_al_indice(self):
        index = _Indice(self.REPORTS)
        columnas = {field["column"] for field in index._build_dimension_index()}
        self.assertEqual(columnas, {"ESPECIALIDAD", "NOMBRE_MEDICO"})
        self.assertEqual(index._build_static_value_index(), {}, "ni sus valores de filtros del informe")

    def test_no_se_ofrecen_para_listar_una_dimension(self):
        fields = [{"semantic_model": "M", "table": "USUARIOS", "column": "USUCLAVE", "aliases": ["servicio"],
                   "display_name": "SERVICIO"}]
        self.assertEqual(rank_dimension_columns(fields, {"concept": "servicio", "entity": "servicios"}), [])


if __name__ == "__main__":
    unittest.main()
