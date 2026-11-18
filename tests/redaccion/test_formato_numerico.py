"""Formato de cifras: el porcentaje se decide por columna/medida, y nan/inf nunca tumban el turno.

    python -X utf8 -m unittest tests.redaccion.test_formato_numerico
"""
import unittest

from src.chatbot.formato_numerico import (
    SIN_DATO,
    format_series_es,
    format_value_es,
    percent_is_fraction,
)
from src.chatbot.query_engine import QueryEngine
from src.chatbot.response_formatter import (
    format_currency_es,
    format_number_es,
    format_percent_es,
    format_query_plan_answer,
    is_blank_value,
)

SERVICIO = {"table": "SERVICIOS", "column": "HSUNOMBRE", "label": "SERVICIO"}
RAZON = "DIVIDE(SUM('CAMAS DISPONIBLES'[OCUPADAS]), COUNT('CAMAS DISPONIBLES'[HCACODIGO]))"


def _tabla(filas, etiqueta, metrica=None, grupo=SERVICIO):
    """Resultado de tabla tal como lo arma QueryEngine (misma tabla markdown)."""
    plan = {"metric": {"label": etiqueta, **(metrica or {})}, "group_by": [grupo], "filters": [], "mode": "grouped"}
    rows = [{f"SERVICIOS[{grupo['column']}]": nombre, "[__value]": valor} for nombre, valor in filas]
    motor = QueryEngine.__new__(QueryEngine)
    return {"status": "success", "route": "powerbi", "result_type": "table", "metric": etiqueta, "rows": rows,
            "filters": [], "group_by": [grupo], "answer": motor._format_grouped_answer(plan, rows),
            "total_rows": len(rows), "query_plan": plan}


def _celdas(texto):
    filas = [linea for linea in texto.splitlines() if linea.startswith("| ")][2:]
    return {c[0]: c[-1] for c in ([celda.strip() for celda in fila.strip("|").split("|")] for fila in filas)}


class PorcentajePorColumnaTest(unittest.TestCase):
    def test_ocupacion_mayor_que_cien_queda_en_la_escala_de_su_columna(self):
        # Gerencia n18: 1,2258 salía «1,23 %» encima de filas de 100 % y 95,65 %.
        filas = [("URGENCIAS", 1.2258), ("NEONATOS", 1.12), ("CUARTO PISO SUR", 1), ("CUARTO PISO NORTE", 0.9565),
                 ("SALA TUCAN", 0.1333), ("QUIROFANO", 0)]
        celdas = _celdas(format_query_plan_answer(_tabla(filas, "%OCUPACION")))
        self.assertEqual(celdas["URGENCIAS"], "122,58 %")
        self.assertEqual(celdas["NEONATOS"], "112 %")
        self.assertEqual(celdas["CUARTO PISO SUR"], "100 %")
        self.assertEqual(celdas["CUARTO PISO NORTE"], "95,65 %")
        self.assertEqual(celdas["QUIROFANO"], "0 %")

    def test_columna_que_ya_viene_en_porcentaje_no_se_multiplica(self):
        # Un valor suelto menor que 1 («0,5 %») no convierte en fracciones a los demás.
        filas = [("A", 80.5), ("B", 50), ("C", 0.5), ("D", 0)]
        celdas = _celdas(format_query_plan_answer(_tabla(filas, "PORCENTAJE DE CUMPLIMIENTO")))
        self.assertEqual(celdas, {"A": "80,5 %", "B": "50 %", "C": "0,5 %", "D": "0 %"})

    def test_todas_por_encima_de_cien_se_reconocen_por_la_formula(self):
        # Sin ningún valor <= 1 la serie no basta: decide la fórmula de la medida (razón sin «* 100»).
        filas = [("URGENCIAS", 1.2258), ("NEONATOS", 1.12)]
        tabla = _tabla(filas, "%OCUPACION", {"dax_expression": "[%OCUPACION]", "model_expression": RAZON})
        self.assertEqual(_celdas(format_query_plan_answer(tabla)),
                         {"URGENCIAS": "122,58 %", "NEONATOS": "112 %"})
        ya_en_cien = _tabla(filas, "% VARIACION", {"model_expression": "DIVIDE([A], [B]) * 100"})
        self.assertEqual(_celdas(format_query_plan_answer(ya_en_cien)),
                         {"URGENCIAS": "1,23 %", "NEONATOS": "1,12 %"})

    def test_valor_unico_usa_la_formula_de_la_medida(self):
        plan = {"metric": {"label": "%OCUPACION", "model_expression": RAZON}, "filters": [], "mode": "scalar"}
        texto = format_query_plan_answer({"value": 1.2258, "metric": "%OCUPACION", "query_plan": plan})
        self.assertIn("122,58 %", texto)
        plan = {"metric": {"label": "%OCUPACION", "model_expression": RAZON}, "filters": [], "mode": "scalar"}
        self.assertIn("85 %", format_query_plan_answer({"value": 85, "metric": "%OCUPACION", "query_plan": plan}))

    def test_formato_de_power_bi_manda_sobre_la_serie(self):
        self.assertTrue(percent_is_fraction([2.5, 3.1], fmt="0.0%"))
        self.assertEqual(format_series_es([2.5, 0.31], "Crecimiento", "0.0%"), ["250 %", "31 %"])
        self.assertFalse(percent_is_fraction([0, 0]))
        self.assertEqual(format_series_es([0, None], "% X"), ["0 %", None])

    def test_lo_que_ya_pasaba_sigue_pasando(self):
        self.assertEqual(format_percent_es(12.5), "12,5 %")
        self.assertEqual(format_percent_es(0.125), "12,5 %")
        self.assertEqual(format_value_es(0.5, "% de ocupación"), "50 %")
        self.assertEqual(format_currency_es(4952786591), "$ 4.952.786.591")
        self.assertEqual(format_value_es(1234567.4, "MONTO", "currency"), "$ 1.234.567")
        self.assertEqual(format_number_es(3906.4), "3.906,4")
        self.assertEqual(format_number_es(-0.004), "0")


class NoFinitosTest(unittest.TestCase):
    NO_FINITOS = (float("nan"), float("inf"), float("-inf"), "NaN", "nan", "Infinity", "-Infinity", "inf", "∞")

    def test_ningun_formato_falla_con_nan_o_infinito(self):
        # error_motor de «atenciones por EPS»: int('nan') / int('inf') en format_number_es.
        for valor in self.NO_FINITOS:
            with self.subTest(valor=valor):
                self.assertEqual(format_number_es(valor), SIN_DATO)
                self.assertEqual(format_percent_es(valor), SIN_DATO)
                self.assertEqual(format_currency_es(valor), SIN_DATO)
                self.assertIsNone(format_value_es(valor, "% X"))
                self.assertTrue(is_blank_value(valor))

    def test_tabla_con_division_por_cero_se_muestra_sin_dato(self):
        for malo in self.NO_FINITOS:
            with self.subTest(malo=malo):
                tabla = _tabla([("SURA", 120), ("NUEVA EPS", malo), ("SANITAS", 30)], "ATENCIONES",
                               {"dax_expression": "SUM(ATENCIONES[TOTAL])"})
                texto = format_query_plan_answer(tabla)
                celdas = _celdas(texto)
                self.assertEqual(celdas["NUEVA EPS"], SIN_DATO)
                self.assertEqual(celdas["SURA"], "120")
                self.assertIn("**150**", texto)  # el total ignora la fila sin dato
                self.assertNotRegex(texto.lower(), r"\b(nan|inf|infinity)\b")

    def test_atenciones_por_eps_con_nan_devuelve_la_tabla(self):
        # Cuentas n28/n29: una fila nan vuelve nan el peso del grupo en blanco
        # (query_engine._mostly_blank_group) y format_number_es fallaba en la línea 1862.
        from src.dax.query_plan_dax_generator import QueryPlanDAXGenerator

        plan = {"status": "ready", "mode": "grouped", "semantic_model": "BRIEFING", "filters": [],
                "metric": {"label": "ATENCIONES", "dax_expression": "[ATENCIONES]", "validation_status": "approved"},
                "group_by": [{"table": "ATENCIONES", "column": "EPS", "label": "EPS"}]}
        for malo in (float("nan"), "NaN", float("inf")):
            with self.subTest(malo=malo):
                rows = [{"ATENCIONES[EPS]": "SURA", "[__value]": 120}, {"ATENCIONES[EPS]": "NUEVA EPS", "[__value]": malo},
                        {"ATENCIONES[EPS]": None, "[__value]": 30}]
                motor = QueryEngine.__new__(QueryEngine)
                motor._trace = None
                motor.query_plan_builder = None
                motor.query_plan_dax_generator = QueryPlanDAXGenerator()
                motor._execute_dax = lambda dax, semantic_model=None, rows=rows: {"status": "success", "rows": rows}
                motor._trace_dax = lambda *args, **kwargs: None
                motor._think = lambda *args, **kwargs: None
                result = motor._execute_query_plan(plan)
                self.assertEqual(result["status"], "success")
                celdas = _celdas(format_query_plan_answer(result))
                self.assertEqual(celdas, {"SURA": "120", "NUEVA EPS": SIN_DATO, "(sin eps)": "30"})

    def test_grupo_en_blanco_con_nan_respeta_el_ranking_y_no_busca_otro_tablero(self):
        # Revisión de la rama: con una fila nan el peso del grupo en blanco salía nan, el
        # aviso falso se convertía en tabla antes del ranking y «los primeros 2» traía 4 filas.
        from src.dax.query_plan_dax_generator import QueryPlanDAXGenerator

        class Planificador:
            llamadas = []

            def blank_group_alternative(self, plan, share):
                self.llamadas.append(share)

        plan = {"status": "ready", "mode": "grouped", "semantic_model": "BRIEFING", "filters": [],
                "metric": {"label": "Atenciones", "dax_expression": "[ATENCIONES]", "validation_status": "approved"},
                "group_by": [{"table": "ATENCIONES", "column": "EPS", "label": "eps"}],
                "ranking": {"limit": 2, "direction": "desc"}}
        for orden, esperado in (("desc", ["C", "D"]), ("asc", ["A", "D"])):
            with self.subTest(orden=orden):
                rows = [{"ATENCIONES[EPS]": "A", "[__value]": 1}, {"ATENCIONES[EPS]": "", "[__value]": float("nan")},
                        {"ATENCIONES[EPS]": "C", "[__value]": 9}, {"ATENCIONES[EPS]": "D", "[__value]": 5}]
                motor = QueryEngine.__new__(QueryEngine)
                motor._trace = None
                motor.query_plan_builder = Planificador()
                motor.query_plan_dax_generator = QueryPlanDAXGenerator()
                motor._execute_dax = lambda dax, semantic_model=None, rows=rows: {"status": "success", "rows": rows}
                motor._trace_dax = lambda *args, **kwargs: None
                motor._think = lambda *args, **kwargs: None
                consulta = {**plan, "ranking": {"limit": 2, "direction": orden}}
                result = motor._execute_query_plan(consulta)
                self.assertNotIn("blank_group", result)
                self.assertEqual(Planificador.llamadas, [])
                self.assertEqual(list(_celdas(format_query_plan_answer(result))), esperado)

    def test_valor_unico_no_finito_dice_que_no_se_puede_calcular(self):
        plan = {"metric": {"label": "GIRO CAMA"}, "filters": [], "mode": "scalar"}
        texto = format_query_plan_answer({"value": float("inf"), "metric": "GIRO CAMA", "query_plan": plan})
        self.assertIn("GIRO CAMA", texto)
        self.assertIn(SIN_DATO, texto)
        self.assertNotIn("inf", texto.lower().replace("sin dato", ""))


if __name__ == "__main__":
    unittest.main()
