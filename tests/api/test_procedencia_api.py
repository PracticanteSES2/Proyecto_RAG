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

    def test_la_verificacion_llega_tipada_y_la_calcula_el_motor_del_turno(self):
        from backend.app.services import presentacion

        with mock.patch.object(presentacion, "procedencia", wraps=presentacion.procedencia) as calcular:
            _, respuesta = self.respuesta_de("total de atenciones")
        # El motor doble no trae visuales: no hay con qué comparar, y se dice sin romper nada.
        verificacion = respuesta["procedencia"]["verificacion"]
        self.assertEqual((verificacion["estado"], verificacion["valor_tablero"]), ("no_verificada", None))
        self.assertTrue(verificacion["detalle"])
        self.assertEqual(calcular.call_count, 1)
        motor = calcular.call_args.args[1]
        self.assertIs(motor, self.piscina.principal.engine)

    def test_la_respuesta_en_cache_trae_la_misma_verificacion_sin_volver_a_comprobar(self):
        from backend.app.services import presentacion

        _, primera = self.respuesta_de("total de atenciones")
        with mock.patch.object(presentacion, "procedencia") as calcular:
            _, segunda = self.respuesta_de("Total de Atenciones")
        self.assertTrue(segunda["cacheada"])
        calcular.assert_not_called()
        self.assertEqual(segunda["procedencia"]["verificacion"], primera["procedencia"]["verificacion"])

    def test_con_el_interruptor_apagado_no_hay_verificacion(self):
        with mock.patch.dict("os.environ", {"PROCEDENCIA_VERIFICAR": "0"}):
            _, respuesta = self.respuesta_de("total de atenciones")
        self.assertIsNone(respuesta["procedencia"]["verificacion"])
        self.assertEqual(respuesta["procedencia"]["nivel"], "calculada")

    def test_openapi_documenta_la_procedencia(self):
        esquemas = self.cliente.get(f"{V1}/openapi.json").json()["components"]["schemas"]
        self.assertIn("procedencia", esquemas["Respuesta"]["properties"])
        self.assertEqual(esquemas["Verificacion"]["properties"]["estado"]["enum"],
                         ["coincide", "difiere", "no_verificada"])
        self.assertEqual(esquemas["Procedencia"]["properties"]["nivel"]["enum"],
                         ["exacta", "aproximada", "calculada", "documental"])


class ProcedenciaMemoriaTest(ProcedenciaAPI, unittest.TestCase):
    modo = "memoria"


class ProcedenciaRedisTest(ProcedenciaAPI, unittest.TestCase):
    modo = "redis"


if __name__ == "__main__":
    unittest.main()
