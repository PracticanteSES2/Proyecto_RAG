"""Qué tan reproducible es la cifra en el tablero: exacta, aproximada o calculada."""
import os
import unittest
from unittest import mock

from src.chatbot.procedencia import procedencia_para_resultado
from tests.procedencia import apoyo as A


def nivel(result, enlaces=A.ENLACES):
    procedencia = procedencia_para_resultado(result, A.CATALOGO, enlaces)
    return procedencia["nivel"], procedencia["motivo"]


class NivelExactaTest(unittest.TestCase):
    def test_tarjeta_con_los_filtros_del_tablero_es_ruta_exacta(self):
        with mock.patch.dict(os.environ, {"PROCEDENCIA_VERIFICAR": "0"}):
            procedencia = procedencia_para_resultado(A.caso_ocupacion_hoy(), A.CATALOGO, A.ENLACES)
        self.assertEqual((procedencia["nivel"], procedencia["motivo"]), ("exacta", None))
        # Sin verificación automática no se promete que «coincide».
        self.assertEqual(procedencia["etiqueta_nivel"], "Ruta exacta")
        self.assertIsNone(procedencia["verificacion"])

    def test_filtro_que_va_en_el_enlace_sigue_siendo_exacta(self):
        self.assertEqual(nivel(A.caso_ocupacion_hoy(filtros=[A.ANIO]))[0], "exacta")

    def test_filtro_con_segmentador_en_la_pagina_es_exacta_aunque_no_haya_enlace(self):
        self.assertEqual(nivel(A.caso_ocupacion_hoy(filtros=[A.SERVICIO]), enlaces={})[0], "exacta")

    def test_agrupada_con_un_visual_que_desglosa_por_esa_columna_es_exacta(self):
        self.assertEqual(nivel(A.resultado(pagina="GESTIÓN CAMAS", grupo=[A.POR_SERVICIO]))[0], "exacta")


class NivelAproximadaTest(unittest.TestCase):
    def test_agrupacion_que_el_tablero_no_desglosa(self):
        valor, motivo = nivel(A.resultado(origen=A.TARJETA_CAMAS, grupo=[A.POR_CAMA]))
        self.assertEqual(valor, "aproximada")
        self.assertIn("cama", motivo)

    def test_cifra_suelta_leida_de_un_grafico(self):
        valor, motivo = nivel(A.resultado(apariciones=[A.LINEA_INICIO]))
        self.assertEqual(valor, "aproximada")
        self.assertIn("desglosada", motivo)

    def test_visual_inferido_de_la_documentacion(self):
        inferida = A.aparicion("PÁGINA DOCUMENTADA", "v-doc", "card", "OCUPACIÓN DOCUMENTADA", inferred=True)
        valor, motivo = nivel(A.resultado(apariciones=[inferida], pagina="PÁGINA DOCUMENTADA"))
        self.assertEqual(valor, "aproximada")
        self.assertIn("documentación", motivo)

    def test_valor_general_sin_los_filtros_de_cada_pagina(self):
        nota = {"notes": ["Es el valor general, sin los filtros de cada página del tablero."]}
        self.assertEqual(nivel(A.resultado(plan=nota))[0], "aproximada")

    def test_parte_de_la_pregunta_sin_aplicar(self):
        valor, motivo = nivel(A.caso_ocupacion_hoy(unapplied_terms=["turno noche"]))
        self.assertEqual(valor, "aproximada")
        self.assertIn("turno noche", motivo)


class NivelCalculadaTest(unittest.TestCase):
    def test_indicador_que_no_esta_en_ningun_visual(self):
        self.assertEqual(nivel(A.resultado(apariciones=[]))[0], "calculada")

    def test_filtro_sin_segmentador_y_sin_enlace(self):
        valor, motivo = nivel(A.caso_ocupacion_hoy(filtros=[A.SEDE]), enlaces={})
        self.assertEqual(valor, "calculada")
        self.assertIn("sede", motivo)

    def test_rango_de_fechas(self):
        rango = {"type": "date_range", "table": "Calendario", "column": "Fecha", "operator": "between",
                 "label": "1 al 15 de marzo de 2024"}
        self.assertEqual(nivel(A.caso_ocupacion_hoy(filtros=[rango]))[0], "calculada")

    def test_comparacion_y_ranking(self):
        self.assertEqual(nivel(A.caso_ocupacion_hoy(comparison_text="Subió 2 puntos."))[0], "calculada")
        ranking = {"ranking": {"direction": "desc", "limit": 1}}
        self.assertEqual(nivel(A.resultado(pagina="GESTIÓN CAMAS", grupo=[A.POR_SERVICIO], plan=ranking))[0],
                         "calculada")

    def test_filtro_del_tablero_reemplazado_por_el_de_la_pregunta(self):
        nota = {"notes": ["Filtro del tablero reemplazado por el de la pregunta: HSUNOMBRE."]}
        valor, motivo = nivel(A.resultado(origen=A.TARJETA_CAMAS, filtros=[A.SERVICIO], plan=nota))
        self.assertEqual(valor, "calculada")
        self.assertIn("excluye", motivo)

    def test_calculada_gana_sobre_aproximada(self):
        self.assertEqual(nivel(A.resultado(apariciones=[A.LINEA_INICIO], comparison_text="x"))[0], "calculada")


class SinProcedenciaTest(unittest.TestCase):
    def test_conversacion_contrapregunta_fuera_de_alcance_y_errores_no_tienen_procedencia(self):
        casos = [
            {"status": "success", "route": "conversacion", "answer": "¡Hola!"},
            {"status": "needs_clarification", "route": "clarification", "clarification_options": []},
            {"status": "success", "route": "out_of_scope", "answer": "No puedo ayudarte con eso."},
            {"status": "powerbi_error", "route": "powerbi"},
            {"status": "metric_not_resolved", "route": "powerbi"},
            None, "texto",
        ]
        for caso in casos:
            self.assertIsNone(procedencia_para_resultado(caso, A.CATALOGO, A.ENLACES), caso)

    def test_dato_sin_tablero_conocido_no_tiene_procedencia(self):
        result = {"status": "success", "route": "powerbi", "metric": "Cirugías", "value": 12}
        self.assertIsNone(procedencia_para_resultado(result, A.CATALOGO, A.ENLACES))


if __name__ == "__main__":
    unittest.main()
