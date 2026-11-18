"""El rechazo nombra en lenguaje de negocio qué indicador, dimensión y valor no se pudo aplicar.

    python -X utf8 -m unittest tests.redaccion.test_rechazos
"""
import unittest

from backend.app.services import presentacion
from src.chatbot.rechazos import texto_rechazo


def _rechazo(reason, indicador="NPS", **details):
    resolucion = {"status": "resolved", "metric": {"label": indicador}} if indicador else None
    return {"status": "unsupported_filter", "route": "powerbi",
            "details": {"status": "unsupported_filter", "reason": reason, "metric_resolution": resolucion, **details}}


class PeriodoQueElTableroNoTieneTest(unittest.TestCase):
    def test_nps_de_octubre_no_aconseja_un_mes(self):
        # Calidad n6: tras pedir «NPS de octubre de 2026» se respondía «Prueba con un año o un mes».
        texto = texto_rechazo(_rechazo("date_dimension_not_found_in_report", requested_period="octubre 2026",
                                       semantic_model="TABLERO ENCUESTAS"))
        self.assertNotIn("Prueba con un año o un mes", texto)
        self.assertIn("**NPS**", texto)
        self.assertIn("«octubre 2026»", texto)
        self.assertIn("sin periodo", texto)

    def test_variantes_de_periodo(self):
        for periodo in ("noviembre 2026 hasta hoy", "2026", "ayer", "semana 45 de 2026"):
            with self.subTest(periodo=periodo):
                texto = texto_rechazo(_rechazo("date_dimension_not_found_in_report", requested_period=periodo))
                self.assertIn(f"«{periodo}»", texto)
                self.assertNotIn("Prueba con", texto)

    def test_la_explicacion_del_motor_tiene_prioridad(self):
        texto = texto_rechazo(_rechazo("date_dimension_not_found_in_report", requested_period="2026",
                                       explanation="CAMAS es una foto de hoy: no tiene historia."))
        self.assertEqual(texto, "CAMAS es una foto de hoy: no tiene historia.")

    def test_sin_periodo_ni_indicador_no_falla(self):
        texto = texto_rechazo(_rechazo("date_dimension_not_found_in_report", indicador=None))
        self.assertIn("fecha", texto)


class ValorQueNoExisteTest(unittest.TestCase):
    def test_nombra_indicador_dimension_y_valor(self):
        # 21 turnos recibían «no pude verificar el valor del filtro solicitado».
        texto = texto_rechazo(_rechazo("requested_value_not_found", indicador="PACIENTES ACTIVOS",
                                       requested_value="activo",
                                       dimension={"table": "ANTIBIOTICOS", "column": "ANTIBIOTICO"}))
        self.assertNotIn("no pude verificar el valor del filtro solicitado", texto)
        for parte in ("**PACIENTES ACTIVOS**", "«activo»", "antibiotico"):
            self.assertIn(parte, texto)
        self.assertIn("PACIENTES ACTIVOS por antibiotico", texto)

    def test_variantes(self):
        casos = [
            ("ASIGNADAS", "ORDENADO", {"table": "ASESORES", "column": "ASESOR"}, "asesor"),
            ("TRIAGES", "2 de nueva eps", {"table": "TRIAGES", "column": "TIPO_TRIAGE"}, "TIPO_TRIAGE"),
            ("CUENTAS", "y yo miro", {"table": "CUENTAS", "column": "ESTADO_NOMBRE", "label": "ESTADO"}, "estado"),
        ]
        for indicador, valor, dimension, nombre in casos:
            with self.subTest(valor=valor):
                texto = texto_rechazo(_rechazo("requested_value_not_found", indicador=indicador,
                                               requested_value=valor, dimension=dimension))
                self.assertIn(f"«{valor}»", texto)
                self.assertIn(nombre, texto)
                self.assertIn(f"**{indicador}**", texto)

    def test_sin_dimension_ni_valor_sigue_siendo_claro(self):
        texto = texto_rechazo(_rechazo("requested_value_not_found", indicador="CUENTAS"))
        self.assertIn("**CUENTAS**", texto)
        self.assertNotIn("None", texto)
        self.assertNotIn("«»", texto)

    def test_el_indicador_puede_venir_del_plan(self):
        result = {"status": "unsupported_filter", "query_plan": {"metric": {"label": "SOLICITUDES"}},
                  "details": {"reason": "requested_value_not_found", "requested_value": "x",
                              "dimension": {"table": "T", "column": "SEDE"}}}
        self.assertIn("**SOLICITUDES**", texto_rechazo(result))


class OtrosRechazosTest(unittest.TestCase):
    def test_dimension_que_el_tablero_no_tiene(self):
        con = texto_rechazo(_rechazo("requested_dimension_not_found_in_report", requested_dimension="asegurador",
                                     explanation="ATENCIONES no se puede desglosar por asegurador."))
        self.assertEqual(con, "ATENCIONES no se puede desglosar por asegurador.")
        sin = texto_rechazo(_rechazo("requested_dimension_not_found_in_report", indicador="ATENCIONES",
                                     requested_dimension="asegurador"))
        self.assertIn("**ATENCIONES**", sin)
        self.assertIn("«asegurador»", sin)

    def test_proporcion_sin_la_parte(self):
        result = {"status": "unsupported_filter", "details": {
            "reason": "share_requires_dimension_value", "query_plan": {"metric": {"label": "TRIAGES"}}}}
        texto = texto_rechazo(result)
        self.assertIn("**TRIAGES**", texto)
        self.assertIn("proporción", texto)

    def test_power_bi_caido(self):
        for result in ({"powerbi_unavailable": True, "details": {"reason": "requested_value_not_found"}},
                       {"details": {"reason": "requested_value_not_found", "domain_error": "timeout"}}):
            self.assertIn("no pude consultar Power BI", texto_rechazo(result))

    def test_motivo_desconocido(self):
        texto = texto_rechazo(_rechazo("algo_nuevo", indicador="CAMAS"))
        self.assertIn("**CAMAS**", texto)
        self.assertNotIn("None", texto_rechazo({"status": "unsupported_filter"}))

    def test_el_backend_usa_el_mismo_texto(self):
        result = _rechazo("date_dimension_not_found_in_report", requested_period="octubre 2026")
        _, _, texto = presentacion.construir_respuesta(result, None, "t1")
        self.assertEqual(texto, texto_rechazo(result))


if __name__ == "__main__":
    unittest.main()
