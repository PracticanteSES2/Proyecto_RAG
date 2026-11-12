"""El payload `respuesta` lleva la procedencia y el botón «Abrir en Power BI» sale de ella."""
import json
import re
import unittest
from unittest import mock

from backend.app.schemas.turnos import Respuesta
from backend.app.services import presentacion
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
