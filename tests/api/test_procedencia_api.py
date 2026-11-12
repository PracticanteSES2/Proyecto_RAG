"""«¿De dónde sale este dato?» por la API v1: presente en datos y documentación, ausente en charla y
contrapregunta, sin datos internos, y un fallo al calcularla no rompe la respuesta."""
import json
import re
import unittest
from unittest import mock

from tests.api.test_api import V1, BaseAPI

PROHIBIDOS = ("source_file", "visual.json", "CALCULATE", "EVALUATE", "dax")


class ProcedenciaAPI(BaseAPI):
    def respuesta_de(self, mensaje, cid=None, **extra):
        cid = cid or self.conversacion()
        _, eventos = self.preguntar(cid, mensaje, **extra)
        return cid, self.de(eventos, "respuesta")[0]

    def test_respuesta_de_datos_trae_procedencia_sin_datos_internos(self):
        cid, respuesta = self.respuesta_de("total de atenciones")
        procedencia = respuesta["procedencia"]
        self.assertEqual([t["texto"] for t in procedencia["ruta"]], ["Tablero Quirurgico", "Cirugias"])
        self.assertEqual(procedencia["medida"]["nombre"], "Total atenciones")
        # El motor doble no trae plan ni visuales: se llega hasta la página y se dice que es un cálculo.
        self.assertEqual((procedencia["nivel"], procedencia["etiqueta_nivel"]),
                         ("calculada", "Calculada por el asistente"))
        self.assertTrue(procedencia["motivo"])
        self.assertEqual([p["numero"] for p in procedencia["pasos"]], list(range(1, len(procedencia["pasos"]) + 1)))
        texto = json.dumps(procedencia, ensure_ascii=False)
        for prohibido in PROHIBIDOS:
            self.assertNotIn(prohibido, texto)
        self.assertIsNone(re.search(r"[\w'’]\[[^\]]+\]", texto), texto)
        # El historial valida la respuesta guardada contra el esquema `Respuesta`.
        historial = self.cliente.get(f"{V1}/conversaciones/{cid}")
        self.assertEqual(historial.status_code, 200, historial.text)
        self.assertEqual(historial.json()["mensajes"][1]["respuesta"]["procedencia"]["nivel"], "calculada")

    def test_respuesta_de_documentacion_trae_procedencia_documental(self):
        _, respuesta = self.respuesta_de("documentacion de camas")
        procedencia = respuesta["procedencia"]
        self.assertEqual(procedencia["nivel"], "documental")
        self.assertEqual(procedencia["documentos"], [{"documento": None, "pagina": "Ocupación", "seccion": None}])
        self.assertIsNone(procedencia["minimapa"])

    def test_charla_y_contrapregunta_no_traen_procedencia(self):
        _, charla = self.respuesta_de("hola")
        self.assertIsNone(charla["procedencia"])
        _, pregunta = self.respuesta_de("cirugias 2024")
        self.assertEqual(pregunta["ruta"], "contrapregunta")
        self.assertIsNone(pregunta["procedencia"])

    def test_un_fallo_al_calcular_la_procedencia_no_rompe_la_respuesta(self):
        with mock.patch("src.chatbot.procedencia.procedencia_para_resultado", side_effect=RuntimeError("roto")):
            _, respuesta = self.respuesta_de("total de atenciones")
        self.assertEqual((respuesta["ruta"], respuesta["estado"]), ("datos", "success"))
        self.assertIn("42", respuesta["texto_markdown"])
        self.assertIsNone(respuesta["procedencia"])

    def test_openapi_documenta_la_procedencia(self):
        esquemas = self.cliente.get(f"{V1}/openapi.json").json()["components"]["schemas"]
        self.assertIn("procedencia", esquemas["Respuesta"]["properties"])
        self.assertEqual(esquemas["Procedencia"]["properties"]["nivel"]["enum"],
                         ["exacta", "aproximada", "calculada", "documental"])


class ProcedenciaMemoriaTest(ProcedenciaAPI, unittest.TestCase):
    modo = "memoria"


class ProcedenciaRedisTest(ProcedenciaAPI, unittest.TestCase):
    modo = "redis"


if __name__ == "__main__":
    unittest.main()
