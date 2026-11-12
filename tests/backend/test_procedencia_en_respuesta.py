"""El payload `respuesta` lleva la procedencia y el botón «Abrir en Power BI» sale de ella."""
import json
import re
import unittest
from unittest import mock

from backend.app.schemas.turnos import Respuesta
from backend.app.services import presentacion
from src.dax.query_plan_dax_generator import QueryPlanDAXGenerator
from tests.backend import apoyo  # noqa: F401
from tests.procedencia import apoyo as A


def construir(result):
    with mock.patch("src.chatbot.procedencia.cargar_catalogo", return_value=A.CATALOGO), \
            mock.patch("src.providers.powerbi_links.cargar_enlaces", return_value=A.ENLACES):
        respuesta, _, _ = presentacion.construir_respuesta(result, None, "t1")
    return respuesta


class ProcedenciaEnRespuestaTest(unittest.TestCase):
    def test_boton_y_panel_comparten_la_pagina_del_visual_de_origen(self):
        respuesta = construir(A.caso_ocupacion_hoy(filtros=[A.SERVICIO]))
        procedencia = respuesta["procedencia"]
        self.assertEqual(respuesta["enlaces_powerbi"], [procedencia["enlace"]])
        self.assertEqual(procedencia["enlace"]["titulo"],
                         "INFORME HOSPITAL › GESTIÓN CAMAS · con los filtros de la consulta")
        self.assertIn("/r-hospital/p-camas?filter=", procedencia["enlace"]["url"])
        self.assertEqual(set(procedencia["enlace"]), {"titulo", "url"})

    def test_cumple_el_esquema_del_contrato_y_no_expone_datos_internos(self):
        casos = [A.caso_ocupacion_hoy(filtros=[A.SERVICIO, A.ANIO, A.SEDE]),
                 A.resultado(pagina="GESTIÓN CAMAS", grupo=[A.POR_SERVICIO]),
                 A.resultado(apariciones=[])]
        for result in casos:
            respuesta = construir(result)
            validada = Respuesta.model_validate(respuesta).model_dump()
            self.assertEqual(validada["procedencia"], respuesta["procedencia"])
            texto = json.dumps(respuesta["procedencia"], ensure_ascii=False)
            for prohibido in ("source_file", "visual.json", "interno", "CALCULATE", "EVALUATE", "dax"):
                self.assertNotIn(prohibido, texto)
            self.assertIsNone(re.search(r"[\w'’]\[[^\]]+\]", texto), texto)

    def test_fuente_detalles_boton_y_panel_nombran_la_pagina_del_visual_de_origen(self):
        # La pregunta se resolvió en INICIO, pero la cifra es la tarjeta de GESTIÓN CAMAS.
        respuesta = construir(A.caso_ocupacion_hoy())
        self.assertEqual(respuesta["fuentes"], [{"titulo": "INFORME HOSPITAL › GESTIÓN CAMAS",
                                                 "tablero": "INFORME HOSPITAL", "pagina": "GESTIÓN CAMAS"}])
        self.assertEqual(respuesta["detalles"]["tablero"], "GESTIÓN CAMAS")
        self.assertEqual([t["texto"] for t in respuesta["procedencia"]["ruta"]][:2],
                         ["INFORME HOSPITAL", "GESTIÓN CAMAS"])
        self.assertTrue(respuesta["enlaces_powerbi"][0]["titulo"].startswith("INFORME HOSPITAL › GESTIÓN CAMAS"))

    def test_los_filtros_del_tablero_de_los_detalles_van_en_lenguaje_de_negocio(self):
        respuesta = construir(A.caso_ocupacion_hoy())
        self.assertEqual(respuesta["detalles"]["filtros_tablero"],
                         ["SERVICIO: no es BLOQUEAR, ATENCION DOMICILIARIA"])
        # Sin procedencia siguen sin nombres técnicos (sin el rótulo de la página, el nombre de la columna).
        with mock.patch("src.chatbot.procedencia.procedencia_para_resultado", side_effect=RuntimeError("roto")):
            sin_panel, _, _ = presentacion.construir_respuesta(A.caso_ocupacion_hoy(), None, "t1")
        self.assertEqual(sin_panel["detalles"]["filtros_tablero"],
                         ["HSUNOMBRE: no es BLOQUEAR, ATENCION DOMICILIARIA"])
        self.assertEqual(sin_panel["detalles"]["tablero"], "INICIO")
        # Los nombres técnicos quedan solo en el diagnóstico.
        diagnostico = presentacion.diagnostico(A.caso_ocupacion_hoy(), "texto", {}, cacheada=False)
        self.assertEqual(diagnostico["plan_consulta"]["metric"]["visual_filters"][0]["table"], "CAMAS")

    def test_el_documento_se_llama_igual_en_las_fuentes_y_en_el_panel(self):
        result = {"status": "success", "route": "rag", "answer": "Texto",
                  "sources": [{"source_file": "C:\\interno\\docs\\gestion_camas.md"}]}
        respuesta = construir(result)
        self.assertEqual([f["titulo"] for f in respuesta["fuentes"]], ["gestion_camas"])
        self.assertEqual(respuesta["procedencia"]["documentos"][0]["documento"], "gestion_camas")

    def test_una_procedencia_que_no_cumple_el_contrato_no_rompe_la_respuesta(self):
        invalida = {"nivel": "inventado", "etiqueta_nivel": "X", "enlace": None}
        no_json = {"nivel": "exacta", "etiqueta_nivel": "Ruta exacta", "enlace": None, "pasos": [object()]}
        for datos in (invalida, no_json):
            with mock.patch("src.chatbot.procedencia.procedencia_para_resultado", return_value=datos):
                respuesta, _, texto = presentacion.construir_respuesta(A.caso_ocupacion_hoy(), None, "t1")
            self.assertIsNone(respuesta["procedencia"])
            self.assertEqual(respuesta["estado"], "success")
            self.assertTrue(texto)
            Respuesta.model_validate(respuesta)

    def test_la_verificacion_sale_tipada_y_la_ejecuta_el_motor_del_turno(self):
        proveedor = mock.Mock()
        proveedor.execute_dax = mock.Mock(return_value={"status": "success", "rows": [{"[__value]": 0.91}]})
        motor = mock.Mock(powerbi_provider=proveedor, query_plan_dax_generator=QueryPlanDAXGenerator())
        with mock.patch("src.chatbot.procedencia.cargar_catalogo", return_value=A.CATALOGO), \
                mock.patch("src.providers.powerbi_links.cargar_enlaces", return_value={}):
            origen = presentacion.procedencia(A.caso_ocupacion_hoy(filtros=[A.SEDE]), motor)
            respuesta, _, _ = presentacion.construir_respuesta(A.caso_ocupacion_hoy(filtros=[A.SEDE]), None, "t1",
                                                               origen=origen)
        self.assertIs(respuesta["procedencia"], origen)
        self.assertEqual(origen["verificacion"]["estado"], "difiere")
        self.assertEqual(origen["verificacion"]["valor_tablero"], "91 %")
        self.assertEqual(proveedor.execute_dax.call_count, 1)
        Respuesta.model_validate(respuesta)

    def test_sin_procedencia_el_boton_sigue_saliendo_del_enlace_del_resultado(self):
        enlace = {"url": "https://app.powerbi.com/x", "etiqueta": "Abrir Tablero"}
        with mock.patch("src.chatbot.procedencia.procedencia_para_resultado", side_effect=RuntimeError("roto")), \
                mock.patch("src.providers.powerbi_links.enlace_para_resultado", return_value=enlace):
            respuesta, _, texto = presentacion.construir_respuesta(A.caso_ocupacion_hoy(), None, "t1")
        self.assertIsNone(respuesta["procedencia"])
        self.assertEqual(respuesta["enlaces_powerbi"], [{"titulo": "Tablero", "url": "https://app.powerbi.com/x"}])
        self.assertTrue(texto)

    def test_contrapregunta_y_charla_no_llevan_procedencia(self):
        for result in ({"status": "success", "route": "conversacion", "answer": "Hola"},
                       {"status": "needs_clarification", "route": "clarification", "prompt": "¿Cuál?",
                        "clarification_options": [{"id": "a", "label": "A"}]}):
            self.assertIsNone(construir(result)["procedencia"])


if __name__ == "__main__":
    unittest.main()
