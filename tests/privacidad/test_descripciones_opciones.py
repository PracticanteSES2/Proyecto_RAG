"""Las descripciones de las opciones de una contrapregunta y las notas de filtros del tablero nunca citan
nombres de personas ni valores de columnas nominales o sensibles (specs/017-columnas-sensibles).

Caso real (evaluación por perfiles, financiero-director): un indicador de la página FACTURADORES lleva el
filtro del visual «FACTURADOR IN {…nombres…}» dentro de su expresión y el LLM lo repetía en la descripción
de la opción. Los nombres de esta prueba son inventados.

    python -X utf8 -m unittest tests.privacidad.test_descripciones_opciones
"""
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.chatbot import option_describer as modulo  # noqa: E402
from src.chatbot.option_describer import OptionDescriber  # noqa: E402
from src.chatbot.valores_nominales import sin_nominales, sin_valores_nominales  # noqa: E402
from src.comun.columnas_sensibles import es_nominal  # noqa: E402
from src.semantic.resolucion.filtros_tablero import FiltrosTableroMixin  # noqa: E402

NOMBRES = ["Rosalba Quintero Mena", "Fabio Urrea Londono", "Yesenia Barco"]
EXPRESION = (
    "CALCULATE(SUM('FACTURADORES'[MONTO_FACTURADO]), "
    "KEEPFILTERS(FILTER(ALL('FACTURADORES'[FACTURADOR]), 'FACTURADORES'[FACTURADOR] IN {"
    + ", ".join(f'"{nombre}"' for nombre in NOMBRES) + "})), "
    "KEEPFILTERS(FILTER(ALL('FACTURADORES'[ESTADO_FACTURA]), 'FACTURADORES'[ESTADO_FACTURA] = \"RADICADA\")))"
)


def _opcion(**extra):
    return {"id": "m1", "label": "MONTO FACTURADO AMBULATORIO", "measure": None, "table": "FACTURADORES",
            "dax_expression": EXPRESION, "model_expression": None, "description": None,
            "report": "Tablero Control Facturacion", "page": "FACTURADORES", "visuals": "MONTO FACTURADO AMBULATORIO",
            "semantic_model": "TABLERO CONTROL FACTURACION", **extra}


class _LLM:
    model_name = "falso"


def _describir(respuesta, opcion=None):
    """(resultado de describe, prompts enviados al LLM) con un LLM que responde `respuesta`."""
    enviados = []

    def call_llm(provider, messages, **kwargs):
        enviados.append("\n".join(message["content"] for message in messages))
        return {"status": "success", "answer": respuesta, "model": "falso"}

    def sin_cache(clave, llamar, **kwargs):
        return llamar()

    with mock.patch.object(modulo, "call_llm", call_llm), \
            mock.patch.object(modulo.cache_llm, "llamar_con_cache", sin_cache), \
            mock.patch.object(modulo.cache_llm, "clave", lambda *a, **k: "k"), \
            mock.patch.object(modulo.cache_llm, "modelo_de", lambda provider: "falso"):
        outcome = OptionDescriber(_LLM()).describe("monto facturado", [opcion or _opcion()])
    return outcome, enviados


def _palabras_de_nombres():
    return {palabra for nombre in NOMBRES for palabra in nombre.split()}


class ColumnasNominalesTest(unittest.TestCase):
    def test_columnas_cuyos_valores_son_nombres_de_personas(self):
        for tabla, columna in (
            ("FACTURADORES", "FACTURADOR"), ("ULT_GESTION", "FACTURADOR"), ("ASESORES", "ASESOR"),
            ("AGENDA_ESPECIALISTAS", "Nombre_Medico"), ("FACTURACION PERFILES", "NOMBRE_COMPLETO"),
            ("GESTION_CAMAS", "usu_nombres"), ("TIEMPOS_DISPENSACION", "USUDESCRI"), ("EN_ESPERA", "gpanomcom"),
            ("CITAS", "NOMBRE_USUARIO"), ("AGENDA", "GMENOMCOM"), ("USUARIOS", "USUCLAVE"),
        ):
            self.assertTrue(es_nominal(columna, tabla), f"{tabla}[{columna}]")

    def test_dimensiones_de_negocio_no_son_nominales(self):
        for tabla, columna in (
            ("FACTURADORES", "ESTADO_FACTURA"), ("INGRESOS", "FACTURADO"), ("SERVICIOS", "HSUNOMBRE"),
            ("ASEGURADORA", "GDENOMBRE"), ("TERCEROS", "TERNOMCOM"), ("FACTURACION PERFILES", "PERFIL"),
            ("CITAS", "ESPECIALIDAD"), ("X", "TIPO_USUARIO"), ("ALMACENES", "IALNOMBRE"), ("X", "ESTADO_NOMBRE"),
        ):
            self.assertFalse(es_nominal(columna, tabla), f"{tabla}[{columna}]")


class DescripcionDeOpcionesTest(unittest.TestCase):
    def test_los_nombres_no_entran_al_prompt(self):
        _, enviados = _describir("Suma el monto facturado por los facturadores seleccionados en el tablero.")
        self.assertEqual(len(enviados), 1)
        for palabra in _palabras_de_nombres():
            self.assertNotIn(palabra, enviados[0])
        self.assertIn("RADICADA", enviados[0], "los valores de negocio sí ayudan a describir")
        self.assertIn("FACTURADOR", enviados[0], "la columna filtrada sí se nombra")

    def test_descripcion_sin_nombres_se_acepta(self):
        outcome, _ = _describir("Suma el monto facturado por los facturadores seleccionados en el tablero.")
        self.assertEqual(outcome["status"], "success", outcome)
        self.assertIn("facturadores seleccionados", outcome["descriptions"]["m1"])

    def test_descripcion_que_cita_un_nombre_se_descarta(self):
        for respuesta in (
            f"Suma el monto facturado por los facturadores {NOMBRES[0]} y {NOMBRES[1]}.",
            "Suma el monto facturado por Rosalba Quintero y otros facturadores.",
            "Suma el monto facturado de Yesenia Barco.",
        ):
            outcome, _ = _describir(respuesta)
            self.assertEqual(outcome["descriptions"], {}, respuesta)
            self.assertEqual(outcome["rejected"], {"m1": ["nombre de persona"]})

    def test_tampoco_en_treatas_ni_en_la_expresion_del_modelo(self):
        expresion = (f"CALCULATE([CITAS], TREATAS({{\"{NOMBRES[2]}\"}}, 'ASESORES'[ASESOR]), "
                     "TREATAS({\"UCI\"}, 'T'[SERVICIO]))")
        limpia, quitados = sin_valores_nominales(expresion)
        self.assertEqual(quitados, [NOMBRES[2]])
        self.assertIn('"UCI"', limpia)
        _, enviados = _describir("Cuenta las citas.", _opcion(dax_expression="[CITAS]", model_expression=expresion))
        self.assertNotIn("Yesenia", enviados[0])

    def test_el_complemento_por_dax_no_cita_valores_nominales(self):
        opcion = sin_nominales(_opcion(
            dax_expression="CALCULATE(COUNTROWS('FACTURADORES'), 'FACTURADORES'[FACTURADOR] = \"Yesenia Barco\")"))
        self.assertNotIn("Yesenia", OptionDescriber._dax_hint(opcion))

    def test_la_descripcion_del_catalogo_que_cita_un_nombre_no_se_usa_ni_entra_al_prompt(self):
        descripcion = "Muestra el monto facturado por Rosalba Quintero Mena en la página de facturadores"
        opcion = _opcion(description=descripcion)
        self.assertEqual(OptionDescriber(_LLM()).catalog_sufficient([sin_nominales(opcion)]), [])
        outcome, enviados = _describir("Suma el monto facturado por los facturadores seleccionados.", opcion)
        self.assertNotIn("Rosalba", enviados[0])
        self.assertNotIn("catalog", outcome.get("status"))
        sin_nombre = _opcion(description="Muestra el monto facturado por los facturadores del tablero de control")
        self.assertEqual(OptionDescriber(_LLM()).catalog_sufficient([sin_nominales(sin_nombre)]), ["m1"])

    def test_valores_de_columnas_sensibles_tampoco(self):
        expresion = ("CALCULATE([N], KEEPFILTERS(FILTER(ALL('EN_ESPERA'[gpanomcom]), "
                     "'EN_ESPERA'[gpanomcom] IN {\"PRUEBA UNO\"})))")
        limpia, quitados = sin_valores_nominales(expresion)
        self.assertEqual(quitados, ["PRUEBA UNO"])
        self.assertNotIn("PRUEBA UNO", limpia)


class _Filtros(FiltrosTableroMixin):
    """Lo mínimo de QueryPlanBuilder para _with_visual_filters."""

    def __init__(self, clauses):
        self._clauses = clauses

    def _visual_index(self):
        return {"x": {}}

    def _choose_board_filters(self, metric):
        return self._clauses, {"page_display_name": "FACTURADORES", "visual_type": "card", "visual_id": "v1"}


class NotaDeFiltrosDelTableroTest(unittest.TestCase):
    def test_el_filtro_se_aplica_pero_sus_nombres_no_se_citan(self):
        clauses = [
            ("FACTURADORES", "FACTURADOR", {"op": "in", "values": NOMBRES}, "visual"),
            ("FACTURADORES", "ESTADO_FACTURA", {"op": "in", "values": ["RADICADA"]}, "page"),
        ]
        metric = {"label": "MONTO", "source_type": "visual_aggregation", "appearances": [{"visual_id": "v1"}],
                  "dax_expression": "SUM('FACTURADORES'[MONTO_FACTURADO])"}
        builder = _Filtros(clauses)
        enriched = builder._with_visual_filters([metric])[0]
        self.assertIn(NOMBRES[0], enriched["dax_expression"], "la cifra del tablero conserva su filtro")
        note = builder.board_filters_text(enriched)
        for palabra in _palabras_de_nombres():
            self.assertNotIn(palabra, note)
            self.assertNotIn(palabra, " ".join(item["text"] for item in enriched["visual_filters"]))
        self.assertIn("RADICADA", note)
        self.assertIn("FACTURADOR", note)


if __name__ == "__main__":
    unittest.main()
