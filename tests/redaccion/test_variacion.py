"""
Cálculo propio de la respuesta: la diferencia entre dos cifras (C11).

Solo se calcula entre dos cifras del mismo indicador con los mismos filtros (salvo el
periodo), y se rotula con los dos periodos y la unidad. Si las cifras no son
comparables, o una no se pudo calcular, no se inventa ninguna diferencia.
"""
import unittest

from src.chatbot.response_formatter import format_query_plan_answer

_METRIC = {"metric_id": "camas", "label": "CAMAS OCUPADAS", "format": "number"}


def _filtro(label, start):
    return {"type": "date_range", "temporal": True, "label": label, "start": start, "end": start}


def _plan(period, metric=None, extra=()):
    return {"metric": dict(metric or _METRIC), "filters": [*extra, period], "notes": []}


def _comparacion(v1, v2, plans=None, fmt="number", label="CAMAS OCUPADAS", note="Diferencia: +2 (+25,0 %)."):
    plans = plans or [_plan(_filtro("octubre 2026", "2026-10-01")), _plan(_filtro("octubre 2025", "2025-10-01"))]
    # Como el motor: el plan base solo lleva los filtros comunes (los periodos van en cada medida).
    base = {**plans[0], "filters": [], "notes": [note] if note else []}
    return {
        "status": "success", "result_type": "scalar", "composite": True, "metric": f"{label} (octubre 2026)",
        "value": v1, "filters": [], "query_plan": base, "query_plans": plans,
        "measures": [
            {"label": f"{label} (octubre 2026)", "value": v1, "format": fmt},
            {"label": f"{label} (octubre 2025)", "value": v2, "format": fmt},
        ],
    }


class DiferenciaRotuladaTest(unittest.TestCase):
    def test_nombra_los_dos_periodos(self):
        text = format_query_plan_answer(_comparacion(10, 8))
        self.assertIn("Diferencia de octubre 2026 frente a octubre 2025: +2 (+25 %).", text)
        self.assertNotIn("Diferencia: +2", text)

    def test_lleva_la_unidad_del_indicador(self):
        result = _comparacion(10.5, 12)
        for plan in result["query_plans"]:
            plan["metric"]["unit"] = "minutos"
        result["query_plan"]["metric"]["unit"] = "minutos"
        text = format_query_plan_answer(result)
        self.assertIn("frente a octubre 2025: −1,5 minutos (−12,5 %).", text)

    def test_porcentaje_en_puntos_con_la_escala_de_la_medida(self):
        # Ocupación 1,2258 frente a 0,9565: razón, más de 100 %; la diferencia es en puntos.
        text = format_query_plan_answer(_comparacion(1.2258, 0.9565, fmt="0.00%", label="% OCUPACION"))
        self.assertIn("frente a octubre 2025: +26,93 puntos porcentuales.", text)

    def test_moneda(self):
        text = format_query_plan_answer(_comparacion(1500000, 1000000, fmt="$ #,##0", label="FACTURACION"))
        self.assertIn("frente a octubre 2025: +$ 500.000 (+50 %).", text)

    def test_periodo_del_plan_si_el_filtro_no_trae_etiqueta(self):
        plans = [{**_plan(_rango_sin_etiqueta("2026-10")), "period": {"label": "octubre 2026"}},
                 {**_plan(_rango_sin_etiqueta("2025-10")), "period": {"label": "octubre 2025"}}]
        text = format_query_plan_answer(_comparacion(10, 8, plans=plans))
        self.assertIn("Diferencia de octubre 2026 frente a octubre 2025: +2 (+25 %).", text)

    def test_sin_periodos_conserva_la_diferencia(self):
        # Antes la nota del motor se borraba y la persona perdía la cifra.
        plans = [_plan(_rango_sin_etiqueta("2026-10")), _plan(_rango_sin_etiqueta("2025-10"))]
        text = format_query_plan_answer(_comparacion(10, 8, plans=plans))
        self.assertIn("Diferencia: +2 (+25 %).", text)

    def test_escala_del_formato_del_modelo(self):
        # El motor reduce el formato de la medida a "number"; el del modelo dice que es porcentaje.
        metric = {**_METRIC, "label": "% OCUPACION", "format_string": "0.0%"}
        plans = [_plan(_filtro("octubre 2026", "2026-10-01"), metric), _plan(_filtro("octubre 2025", "2025-10-01"), metric)]
        text = format_query_plan_answer(_comparacion(1.2, 0.9, plans=plans, label="% OCUPACION"))
        self.assertIn("frente a octubre 2025: +30 puntos porcentuales.", text)
        # Las dos cifras con la misma escala (antes «1,2 %» y «90 %»).
        self.assertIn("**% OCUPACION (octubre 2026)**: 120 %", text)
        self.assertIn("**% OCUPACION (octubre 2025)**: 90 %", text)


def _rango_sin_etiqueta(month):
    return {"type": "date_range", "temporal": True, "start": f"{month}-03", "end": f"{month}-17"}


class SinCifrasComparablesNoHayDiferenciaTest(unittest.TestCase):
    def test_indicadores_distintos(self):
        otro = {"metric_id": "egresos", "label": "EGRESOS", "format": "number"}
        plans = [_plan(_filtro("octubre 2026", "2026-10-01")), _plan(_filtro("octubre 2025", "2025-10-01"), otro)]
        text = format_query_plan_answer(_comparacion(10, 8, plans=plans))
        self.assertNotIn("Diferencia", text)

    def test_filtros_distintos_fuera_del_periodo(self):
        urgencias = {"type": "categorical", "column": "SERVICIO", "value": "URGENCIAS"}
        plans = [
            _plan(_filtro("octubre 2026", "2026-10-01"), extra=[urgencias]),
            _plan(_filtro("octubre 2025", "2025-10-01")),
        ]
        text = format_query_plan_answer(_comparacion(10, 8, plans=plans))
        self.assertNotIn("Diferencia", text)

    def test_una_cifra_no_calculable(self):
        text = format_query_plan_answer(_comparacion(10, float("nan")))
        self.assertNotIn("Diferencia", text)
        self.assertNotIn("nan", text)

    def test_sin_nota_del_motor_no_se_agrega(self):
        text = format_query_plan_answer(_comparacion(10, 8, note=None))
        self.assertNotIn("Diferencia", text)


if __name__ == "__main__":
    unittest.main()
