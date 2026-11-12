"""Un resultado vacío distingue «cero», «fuera del periodo con datos» y «sin datos en ningún periodo».

    python -X utf8 -m unittest tests.redaccion.test_resultado_vacio
"""
import unittest

from src.chatbot.response_formatter import (
    EMPTY_RESULT_MESSAGE,
    empty_result_sentence,
    format_empty_result,
    format_query_plan_answer,
)

TRANSICION = ("CALCULATE(DISTINCTCOUNT('CAMAS DISPONIBLES'[HCACODIGO]), KEEPFILTERS(FILTER(ALL('CAMAS DISPONIBLES'"
              "[ESTADOS_CAM]), 'CAMAS DISPONIBLES'[ESTADOS_CAM] IN {\"EN TRANSICIÓN\"})))")
OCTUBRE = {"type": "date_range", "table": "CALENDARIO", "column": "Date", "label": "octubre 2026 (mes pasado)",
           "start": "2026-10-01", "end": "2026-11-01"}
URGENCIAS = {"type": "categorical", "concept": "SERVICIO", "table": "SERVICIOS", "column": "HSUNOMBRE",
             "value": "URGENCIAS"}


def _vacio(etiqueta, metrica, filtros=(), **extra):
    plan = {"metric": {"label": etiqueta, **metrica}, "filters": list(filtros), "mode": "scalar",
            **{k: v for k, v in extra.items() if k in ("group_by", "mode")}}
    return {"status": "empty_result", "route": "powerbi", "metric": etiqueta, "query_plan": plan,
            "filters": list(filtros), **{k: v for k, v in extra.items() if k.startswith("data_until")}}


class ConteoVacioEsCeroTest(unittest.TestCase):
    def test_camas_en_transicion_sin_registros_es_cero(self):
        # Hospitalización n3: «No hay datos de EN TRANSICION para esos filtros».
        texto = format_empty_result(_vacio("EN TRANSICION", {"dax_expression": TRANSICION}))
        self.assertIn("**EN TRANSICION**: **0**", texto)
        self.assertNotIn("No hay datos", texto)

    def test_variantes_de_conteo(self):
        casos = [
            ("PAC_ACT", {"dax_expression": "[PAC_ACT]",
                         "model_expression": "CALCULATE(DISTINCTCOUNT(ANTIBIOTICOS[DOCUMENTO]), ANTIBIOTICOS[S] = \"A\")"}),
            ("SOLICITUDES", {"dax_expression": "COUNTROWS(EN_ESPERA)"}),
            ("TRIAGES", {"aggregation": "DistinctCount", "column": "OID_TRIAGE", "dax_expression": "[x]"}),
        ]
        for etiqueta, metrica in casos:
            with self.subTest(etiqueta=etiqueta):
                texto = format_empty_result(_vacio(etiqueta, metrica, [URGENCIAS]))
                self.assertIn("**0**", texto)
                self.assertIn("URGENCIAS", texto)
        contado = format_empty_result(_vacio("CANTIDAD DE PACIENTES", {"dax_expression": "COUNT(P[ID])"}, [URGENCIAS]))
        self.assertIn("hay **0** pacientes", contado)

    def test_lo_que_no_es_conteo_no_se_vuelve_cero(self):
        casos = [
            {"dax_expression": "SUM(F[MONTO])"},
            {"dax_expression": "DIVIDE(COUNT(A[X]), COUNT(B[Y]))"},
            {"dax_expression": "AVERAGE(T[MINUTOS])"},
            {"dax_expression": "[Total Visitas]"},
        ]
        for metrica in casos:
            with self.subTest(metrica=metrica):
                texto = format_empty_result(_vacio("Indicador", metrica, [URGENCIAS]))
                self.assertTrue(texto.startswith("No hay datos de **Indicador**"), texto)
                self.assertNotIn("**0**", texto)

    def test_tabla_vacia_no_se_vuelve_cero(self):
        vacio = _vacio("EN TRANSICION", {"dax_expression": TRANSICION}, mode="grouped",
                       group_by=[{"table": "SERVICIOS", "column": "HSUNOMBRE", "label": "SERVICIO"}])
        self.assertTrue(format_empty_result(vacio).startswith("No hay datos de **EN TRANSICION**"))

    def test_valor_vacio_dentro_de_una_respuesta_de_exito(self):
        vacio = _vacio("EN TRANSICION", {"dax_expression": TRANSICION}, [URGENCIAS])
        texto = format_query_plan_answer({**vacio, "status": "success", "value": None})
        self.assertIn("**0**", texto)


class FueraDeCoberturaTest(unittest.TestCase):
    def test_periodo_posterior_al_ultimo_dato_no_es_cero(self):
        # Un conteo de un mes sin cargar NO es cero: está fuera del periodo con datos.
        vacio = _vacio("EN TRANSICION", {"dax_expression": TRANSICION}, [OCTUBRE], data_until="2026-09-30")
        texto = format_empty_result(vacio)
        self.assertTrue(texto.startswith("No hay datos de **EN TRANSICION** en octubre de 2026"), texto)
        self.assertIn("La fuente tiene datos hasta el 30/09/2026", texto)
        self.assertIn("posterior", texto)
        self.assertNotIn("**0**", texto)

    def test_la_fecha_de_cobertura_dice_que_es_con_esos_filtros(self):
        # Referencia n23 / gerencia n28: la fecha describe la combinación de filtros, no la fuente.
        vacio = _vacio("Total Egresos", {"dax_expression": "[Total Egresos]"}, [URGENCIAS, OCTUBRE],
                       data_until="2026-09-30")
        texto = empty_result_sentence(vacio)
        self.assertIn("Con esos filtros, la fuente tiene datos hasta el 30/09/2026", texto)
        sin_filtros = empty_result_sentence(_vacio("Total Egresos", {}, [OCTUBRE], data_until="2026-09-30"))
        self.assertNotIn("Con esos filtros", sin_filtros)

    def test_sin_datos_en_ningun_periodo_tampoco_es_cero(self):
        vacio = _vacio("EN TRANSICION", {"dax_expression": TRANSICION}, [URGENCIAS, OCTUBRE], data_until_none=True)
        texto = format_empty_result(vacio)
        self.assertIn("ningún periodo", texto)
        self.assertNotIn("**0**", texto)

    def test_sin_indicador_ni_periodo_queda_el_generico(self):
        self.assertEqual(empty_result_sentence({}), EMPTY_RESULT_MESSAGE)


if __name__ == "__main__":
    unittest.main()
