"""Verificación automática: «Comprobado en el tablero» sin consulta extra, las dos cifras cuando difieren
(una sola consulta escalar) y, si no se puede comprobar, la respuesta sale igual."""
import os
import unittest
from unittest import mock

from src.chatbot import procedencia_verificacion as V
from src.chatbot.procedencia import procedencia_para_resultado
from src.dax.column_guard import GuardedQueryPlanDAXGenerator
from src.dax.query_plan_dax_generator import QueryPlanDAXGenerator
from tests.procedencia import apoyo as A

ESQUEMA = {"tables": [
    {"name": "CAMAS", "columns": [{"name": "HSUNOMBRE", "data_type": "string"}],
     "measures": [{"name": "%OCUPACION"}]},
    {"name": "SEDES", "columns": [{"name": "SEDE", "data_type": "string"}]},
    {"name": "Calendario", "columns": [{"name": "AÑO", "data_type": "int64"}]},
]}


class ProveedorDoble:
    """Proveedor de Power BI de mentira: anota cada consulta y responde lo que se le diga."""

    def __init__(self, valor=0.91, respuesta=None):
        self.consultas = []
        self.respuesta = respuesta or {"status": "success", "rows": [{"[__value]": valor}]}

    def execute_dax(self, dax, semantic_model=None, timeout_s=None):
        self.consultas.append({"dax": dax, "modelo": semantic_model, "limite": timeout_s})
        return self.respuesta


class MotorDoble:
    def __init__(self, proveedor, esquema=ESQUEMA):
        self.powerbi_provider = proveedor
        self.query_plan_dax_generator = GuardedQueryPlanDAXGenerator(QueryPlanDAXGenerator(), lambda modelo: esquema)


def verificada(result, proveedor=None, enlaces=None, catalogo=A.CATALOGO):
    consultar = V.consultor_de(MotorDoble(proveedor)) if proveedor else None
    return procedencia_para_resultado(result, catalogo, {} if enlaces is None else enlaces, consultar)


class CoincideSinConsultaExtraTest(unittest.TestCase):
    def test_ruta_exacta_queda_comprobada_sin_consultar_power_bi(self):
        proveedor = ProveedorDoble()
        datos = verificada(A.caso_ocupacion_hoy(filtros=[A.SERVICIO]), proveedor)
        self.assertEqual(datos["verificacion"], {
            "estado": "coincide", "valor_tablero": "87 %",
            "detalle": "Comprobado: el tablero muestra 87 %, la misma cifra de la respuesta."})
        self.assertEqual(datos["etiqueta_nivel"], "Comprobado en el tablero")
        self.assertEqual(datos["pasos"][-1]["texto"], datos["verificacion"]["detalle"])
        self.assertEqual(proveedor.consultas, [])

    def test_tabla_que_el_visual_desglosa_igual_coincide_sin_cifra_suelta(self):
        proveedor = ProveedorDoble()
        datos = verificada(A.resultado(pagina="GESTIÓN CAMAS", grupo=[A.POR_SERVICIO]), proveedor)
        self.assertEqual((datos["verificacion"]["estado"], datos["verificacion"]["valor_tablero"]),
                         ("coincide", None))
        self.assertIn("por SERVICIO", datos["pasos"][-1]["texto"])  # se sigue comparando valor por valor
        self.assertEqual(proveedor.consultas, [])


class DifiereConUnaConsultaExtraTest(unittest.TestCase):
    def setUp(self):
        self.proveedor = ProveedorDoble(valor=0.91)
        # SEDE no tiene segmentador en la página ni enlace: solo el asistente pudo filtrarla.
        self.datos = verificada(A.caso_ocupacion_hoy(filtros=[A.SERVICIO, A.SEDE]), self.proveedor)

    def test_explica_las_dos_cifras_y_por_que_difieren(self):
        self.assertEqual(self.datos["verificacion"], {
            "estado": "difiere", "valor_tablero": "91 %",
            "detalle": "En el tablero verás 91 %; el asistente calculó 87 % porque además filtró por "
                       "sede (NORTE)."})
        self.assertEqual((self.datos["nivel"], self.datos["etiqueta_nivel"]),
                         ("calculada", "Calculada por el asistente"))
        self.assertEqual(self.datos["pasos"][-1]["texto"], self.datos["verificacion"]["detalle"])

    def test_hace_una_sola_consulta_escalar_con_los_filtros_que_el_usuario_si_puede_poner(self):
        self.assertEqual(len(self.proveedor.consultas), 1)
        consulta = self.proveedor.consultas[0]
        self.assertTrue(consulta["dax"].startswith('EVALUATE\nROW(\n    "__value",'))
        self.assertIn("'CAMAS'[HSUNOMBRE]", consulta["dax"])  # filtro reproducible: se conserva
        self.assertIn("UCI ADULTOS", consulta["dax"])
        self.assertNotIn("SEDES", consulta["dax"])             # el que solo puso el asistente: fuera
        self.assertNotIn("SUMMARIZECOLUMNS", consulta["dax"])  # nunca filas ni columnas
        self.assertEqual((consulta["modelo"], consulta["limite"]), (A.MODELO, 5.0))

    def test_si_la_cifra_es_la_misma_queda_comprobada(self):
        datos = verificada(A.caso_ocupacion_hoy(filtros=[A.SEDE]), ProveedorDoble(valor=0.87))
        self.assertEqual(datos["verificacion"]["estado"], "coincide")
        self.assertEqual(datos["etiqueta_nivel"], "Comprobado en el tablero")

    def test_el_tiempo_limite_se_configura_por_entorno(self):
        proveedor = ProveedorDoble()
        with mock.patch.dict(os.environ, {"PROCEDENCIA_VERIFICAR_TIMEOUT_S": "2"}):
            verificada(A.caso_ocupacion_hoy(filtros=[A.SEDE]), proveedor)
        self.assertEqual(proveedor.consultas[-1]["limite"], 2.0)

    def test_la_consulta_extra_pasa_por_el_validador_de_dax(self):
        """Los patrones que el validador del motor prohíbe (DEFINE, INFO., EVALUATEANDLOG) no salen nunca."""
        generador = mock.Mock()
        generador.generate.return_value = {"status": "generated", "mode": "scalar",
                                           "dax": 'EVALUATE\nROW("__value", INFO.TABLES())'}
        proveedor = ProveedorDoble()
        self.assertEqual(V.consultar_escalar({"semantic_model": A.MODELO}, proveedor, generador),
                         {"status": "error"})
        self.assertEqual(proveedor.consultas, [])


class CacheTest(unittest.TestCase):
    """La misma comprobación (mismo proveedor, modelo y DAX, el mismo día) no vuelve a consultar Power BI
    mientras dure `PROCEDENCIA_VERIFICAR_CACHE_S`; los errores y tiempos vencidos no se guardan."""

    def test_la_misma_comprobacion_no_se_repite(self):
        proveedor = ProveedorDoble(valor=0.91)
        primera = verificada(A.caso_ocupacion_hoy(filtros=[A.SERVICIO, A.SEDE]), proveedor)
        segunda = verificada(A.caso_ocupacion_hoy(filtros=[A.SERVICIO, A.SEDE]), proveedor)
        self.assertEqual(len(proveedor.consultas), 1)
        self.assertEqual(primera["verificacion"], segunda["verificacion"])

    def test_otro_proveedor_o_cache_vencida_si_consultan(self):
        proveedor, otro = ProveedorDoble(), ProveedorDoble()
        verificada(A.caso_ocupacion_hoy(filtros=[A.SEDE]), proveedor)
        verificada(A.caso_ocupacion_hoy(filtros=[A.SEDE]), otro)
        self.assertEqual((len(proveedor.consultas), len(otro.consultas)), (1, 1))
        with mock.patch.dict(os.environ, {"PROCEDENCIA_VERIFICAR_CACHE_S": "0"}):
            verificada(A.caso_ocupacion_hoy(filtros=[A.SEDE]), proveedor)
        self.assertEqual(len(proveedor.consultas), 2)

    def test_leer_no_crea_entradas_y_borra_las_vencidas(self):
        cache, proveedor = V._CacheComprobaciones(), ProveedorDoble()
        self.assertIsNone(cache.leer(proveedor, "k"))
        self.assertNotIn(proveedor, cache._por_proveedor)
        cache.guardar(proveedor, "k", {"status": "success", "value": 1})
        with mock.patch.object(V.time, "monotonic", return_value=V.time.monotonic() + 10_000):
            self.assertIsNone(cache.leer(proveedor, "k"))
        self.assertEqual(cache._por_proveedor[proveedor], {})

    def test_un_fallo_no_se_guarda(self):
        proveedor = ProveedorDoble(respuesta={"status": "error", "timed_out": True})
        verificada(A.caso_ocupacion_hoy(filtros=[A.SEDE]), proveedor)
        verificada(A.caso_ocupacion_hoy(filtros=[A.SEDE]), proveedor)
        self.assertEqual(len(proveedor.consultas), 2)


class NoVerificadaTest(unittest.TestCase):
    def no_verificada(self, datos):
        self.assertEqual((datos["verificacion"]["estado"], datos["verificacion"]["valor_tablero"]),
                         ("no_verificada", None))
        self.assertTrue(datos["verificacion"]["detalle"])
        self.assertNotEqual(datos["etiqueta_nivel"], "Comprobado en el tablero")
        self.assertIn("No esperes ver la misma cifra", datos["pasos"][-1]["texto"])

    def test_tiempo_vencido_no_rompe_la_respuesta(self):
        proveedor = ProveedorDoble(respuesta={"status": "error", "timed_out": True, "error": "timeout"})
        datos = verificada(A.caso_ocupacion_hoy(filtros=[A.SEDE]), proveedor)
        self.no_verificada(datos)
        self.assertIn("tardó demasiado", datos["verificacion"]["detalle"])
        self.assertEqual(len(proveedor.consultas), 1)

    def test_esperar_la_conexion_no_cuenta_como_tiempo_vencido(self):
        """Un error lento por esperar el candado o abrir la conexión (`wait_s`, `connect_s` del proveedor) es un
        error, no un tiempo vencido: el CommandTimeout solo mide la ejecución."""
        proveedor = ProveedorDoble(respuesta={"status": "error", "error": "rechazada", "wait_s": 4.0,
                                              "connect_s": 1.5})
        with mock.patch.object(V.time, "monotonic", side_effect=[100.0, 106.0]):
            self.assertEqual(V._ejecutar("EVALUATE\nROW(1)", A.MODELO, proveedor, 5.0), {"status": "error"})
        sin_espera = ProveedorDoble(respuesta={"status": "error", "error": "rechazada"})
        with mock.patch.object(V.time, "monotonic", side_effect=[100.0, 106.0]):
            self.assertEqual(V._ejecutar("EVALUATE\nROW(1)", A.MODELO, sin_espera, 5.0), {"status": "tiempo"})

    def test_error_de_power_bi_o_excepcion_del_proveedor(self):
        self.no_verificada(verificada(A.caso_ocupacion_hoy(filtros=[A.SEDE]),
                                      ProveedorDoble(respuesta={"status": "error", "error": "rechazada"})))
        roto = ProveedorDoble()
        roto.execute_dax = mock.Mock(side_effect=RuntimeError("sin conexión"))
        self.no_verificada(verificada(A.caso_ocupacion_hoy(filtros=[A.SEDE]), roto))

    def test_sin_motor_no_se_consulta(self):
        self.no_verificada(verificada(A.caso_ocupacion_hoy(filtros=[A.SEDE])))

    def test_el_guardian_de_columnas_bloquea_la_consulta_extra(self):
        proveedor = ProveedorDoble()
        sin_camas = {"tables": [t for t in ESQUEMA["tables"] if t["name"] != "CAMAS"]}
        consultar = V.consultor_de(MotorDoble(proveedor, sin_camas))
        datos = procedencia_para_resultado(A.caso_ocupacion_hoy(filtros=[A.SEDE]), A.CATALOGO, {}, consultar)
        self.no_verificada(datos)
        self.assertEqual(proveedor.consultas, [])

    def test_filtro_del_tablero_reemplazado_no_se_compara_ni_consulta(self):
        """Si la pregunta reemplazó un filtro del tablero, la expresión del plan ya no trae el del visual: la
        consulta extra no reproduciría lo que muestra el tablero, así que no se afirma ninguna cifra."""
        from src.chatbot.response_formatter import REPLACED_FILTER_NOTE_PREFIX

        proveedor = ProveedorDoble(valor=0.91)
        nota = f"{REPLACED_FILTER_NOTE_PREFIX} SEDES[SEDE]."
        for result in (A.caso_ocupacion_hoy(filtros=[A.SERVICIO, A.SEDE], plan={"notes": [nota]}),
                       A.caso_ocupacion_hoy(filtros=[A.SERVICIO, A.SEDE], notes=[nota])):
            with self.subTest(notas=bool(result.get("notes"))):
                datos = verificada(result, proveedor)
                self.assertEqual(datos["verificacion"]["estado"], "no_verificada")
                self.assertIn("mismos filtros", datos["verificacion"]["detalle"])
                self.assertNotEqual(datos["etiqueta_nivel"], "Comprobado en el tablero")
        self.assertEqual(proveedor.consultas, [])

    def test_valor_general_con_filtro_sin_segmentador_no_se_compara_ni_consulta(self):
        """«Valor general»: la expresión del plan no trae los filtros del visual (cada visual filtra distinto),
        así que quitar el filtro de la pregunta no reproduce lo que muestra el tablero: no se afirma cifra."""
        proveedor = ProveedorDoble(valor=0.91)
        por_nota = A.resultado(apariciones=[A.TARJETA_CAMAS], filtros=[A.SEDE],
                               plan={"notes": ["Es el valor general, sin los filtros de cada página."]})
        por_metrica = A.resultado(apariciones=[A.TARJETA_CAMAS], filtros=[A.SEDE])
        por_metrica["query_plan"]["metric"].update(board_filters_note="filtros distintos en cada visual",
                                                   dax_expression="[%OCUPACION]")
        for nombre, result in {"nota": por_nota, "board_filters_note": por_metrica}.items():
            with self.subTest(nombre):
                datos = verificada(result, proveedor)
                self.assertEqual((datos["verificacion"]["estado"], datos["verificacion"]["valor_tablero"]),
                                 ("no_verificada", None))
                self.assertIn("valor general", datos["verificacion"]["detalle"])
        self.assertEqual(proveedor.consultas, [])

    def test_lo_que_no_es_una_cifra_de_una_tarjeta_visible_no_gasta_consulta(self):
        proveedor = ProveedorDoble()
        casos = {
            "sin visual": A.resultado(apariciones=[], filtros=[A.SEDE]),
            "tabla": A.resultado(origen=A.TARJETA_CAMAS, grupo=[A.POR_CAMA], filtros=[A.SEDE]),
            "gráfico": A.resultado(apariciones=[A.LINEA_INICIO], filtros=[A.SERVICIO]),
            "valor general": A.resultado(apariciones=[A.TARJETA_CAMAS], filtros=[A.SEDE],
                                         plan={"notes": ["Es el valor general, sin los filtros de cada página."]}),
            "sin datos": A.caso_ocupacion_hoy(status="empty_result", value=None),
        }
        for nombre, result in casos.items():
            with self.subTest(nombre):
                datos = verificada(result, proveedor)
                self.assertEqual(datos["verificacion"]["estado"], "no_verificada")
        self.assertEqual(proveedor.consultas, [])


class InterruptorTest(unittest.TestCase):
    def test_apagado_no_verifica_ni_consulta(self):
        proveedor = ProveedorDoble()
        with mock.patch.dict(os.environ, {"PROCEDENCIA_VERIFICAR": "0"}):
            exacta = verificada(A.caso_ocupacion_hoy(), proveedor)
            calculada = verificada(A.caso_ocupacion_hoy(filtros=[A.SEDE]), proveedor)
        self.assertIsNone(exacta["verificacion"])
        self.assertEqual(exacta["etiqueta_nivel"], "Ruta exacta")
        self.assertIn("debe ser la misma", exacta["pasos"][-1]["texto"])
        self.assertIsNone(calculada["verificacion"])
        self.assertEqual(proveedor.consultas, [])

    def test_activo_por_defecto(self):
        with mock.patch.dict(os.environ):
            os.environ.pop("PROCEDENCIA_VERIFICAR", None)
            self.assertTrue(V.activa())
            os.environ["PROCEDENCIA_VERIFICAR"] = "off"
            self.assertFalse(V.activa())


if __name__ == "__main__":
    unittest.main()
