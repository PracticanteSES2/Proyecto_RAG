"""Filtros y pasos para comprobar la cifra en Power BI (dónde hacer clic)."""
import json
import re
import unittest

from src.chatbot import procedencia_pasos as textos
from src.chatbot.procedencia import procedencia_para_resultado
from src.providers.powerbi_links import enlace_para_resultado
from tests.procedencia import apoyo as A


def procedencia(result, enlaces=A.ENLACES):
    return procedencia_para_resultado(result, A.CATALOGO, enlaces)


class FiltrosTest(unittest.TestCase):
    def test_separa_lo_que_pidio_el_usuario_de_lo_que_el_tablero_ya_filtra(self):
        filtros = procedencia(A.caso_ocupacion_hoy(filtros=[A.SERVICIO]), enlaces={})["filtros"]
        pedido, tablero = filtros
        self.assertEqual(pedido, {"etiqueta": "SERVICIO", "valor": "UCI ADULTOS", "origen": "pregunta",
                                  "ambito": None, "como_aplicarlo": "segmentador",
                                  "segmentador_id": "s-servicio"})
        self.assertEqual((tablero["origen"], tablero["ambito"], tablero["como_aplicarlo"]),
                         ("tablero", "pagina", "ya_aplicado"))
        self.assertEqual(tablero["etiqueta"], "SERVICIO")  # rótulo de la página, no HSUNOMBRE
        self.assertEqual(tablero["valor"], "no es BLOQUEAR, ATENCION DOMICILIARIA")

    def test_filtro_simple_va_en_el_enlace_cuando_hay_enlace(self):
        datos = procedencia(A.caso_ocupacion_hoy(filtros=[A.SERVICIO]))
        self.assertEqual(datos["filtros"][0]["como_aplicarlo"], "enlace")
        self.assertIsNone(datos["filtros"][0]["segmentador_id"])
        self.assertIn("?filter=CAMAS/HSUNOMBRE", datos["enlace"]["url"])

    def test_periodo_de_anio_y_mes_sale_una_sola_vez_y_usa_el_segmentador_de_fechas(self):
        mes = {**A.ANIO, "concept": "mes", "column": "MES", "value": 1, "temporal": "month"}
        partes = [{**A.ANIO, "label": "enero 2024"}, {**mes, "label": "enero 2024"}]
        datos = procedencia(A.caso_ocupacion_hoy(filtros=partes), enlaces={})
        self.assertEqual(datos["periodo"], "enero 2024")
        pedidos = [f for f in datos["filtros"] if f["origen"] == "pregunta"]
        self.assertEqual([(f["etiqueta"], f["valor"], f["como_aplicarlo"], f["segmentador_id"]) for f in pedidos],
                         [("Periodo", "enero 2024", "segmentador", "s-fecha")])

    def test_filtro_sin_segmentador_ni_enlace_queda_no_disponible(self):
        datos = procedencia(A.caso_ocupacion_hoy(filtros=[A.SEDE]), enlaces={})
        self.assertEqual(datos["filtros"][0]["como_aplicarlo"], "no_disponible")


class PasosTest(unittest.TestCase):
    def test_pasos_numerados_abrir_restablecer_segmentador_visual_y_comparar(self):
        pasos = procedencia(A.caso_ocupacion_hoy(filtros=[A.SERVICIO]), enlaces={})["pasos"]
        self.assertEqual([p["numero"] for p in pasos], [1, 2, 3, 4, 5])
        self.assertEqual(pasos[0]["texto"],
                         "Abre en Power BI el informe INFORME HOSPITAL y ve a la página GESTIÓN CAMAS.")
        self.assertIn("«Restablecer»", pasos[1]["texto"])
        self.assertEqual(pasos[2]["texto"],
                         "En el segmentador «SERVICIO» (arriba a la izquierda) elige UCI ADULTOS.")
        self.assertEqual(pasos[3]["texto"], "Mira la tarjeta «OCUPACIÓN», arriba a la derecha.")
        self.assertIn("misma cifra de la respuesta", pasos[4]["texto"])

    def test_pagina_oculta_avisa_que_no_esta_en_las_pestanas_del_informe(self):
        catalogo = A.catalogo_con_lienzo()
        con_enlace = procedencia_para_resultado(A.caso_ocupacion_hoy(), catalogo, A.ENLACES)["pasos"][0]["texto"]
        self.assertIn("no aparece en las pestañas del informe: se llega con este enlace", con_enlace)
        sin_enlace = procedencia_para_resultado(A.caso_ocupacion_hoy(), catalogo, {})["pasos"][0]["texto"]
        self.assertIn("se llega con los botones de navegación del tablero", sin_enlace)
        visible = procedencia_para_resultado(A.resultado(apariciones=[A.TARJETA_INICIO]), catalogo, A.ENLACES)
        self.assertNotIn("pestañas", visible["pasos"][0]["texto"])

    def test_la_tarjeta_sin_titulo_se_ubica_por_el_texto_que_tiene_encima(self):
        datos = procedencia_para_resultado(A.resultado(apariciones=[A.TARJETA_INICIO]), A.catalogo_con_lienzo(), {})
        self.assertIn("(junto al texto «Ocupación del hospital»), arriba a la derecha", datos["pasos"][-2]["texto"])

    def test_un_segmentador_aparcado_fuera_del_lienzo_no_sirve_para_poner_el_filtro(self):
        catalogo = A.catalogo_con_lienzo()
        segmentador = next(v for v in A.pagina_de(catalogo, "GESTIÓN CAMAS")["visuals"] if v["visual_id"] == "s-servicio")
        segmentador["position"]["y"] = 2000
        datos = procedencia_para_resultado(A.caso_ocupacion_hoy(filtros=[A.SERVICIO]), catalogo, {})
        self.assertEqual(datos["filtros"][0]["como_aplicarlo"], "no_disponible")
        self.assertEqual(datos["nivel"], "calculada")

    def test_con_enlace_aclara_que_el_filtro_aparece_en_el_panel_filtros_y_no_mueve_segmentadores(self):
        pasos = [p["texto"] for p in procedencia(A.caso_ocupacion_hoy(filtros=[A.SERVICIO]))["pasos"]]
        self.assertEqual(pasos[0], "Pulsa «Abrir en Power BI»: se abre el informe INFORME HOSPITAL en la "
                                   "página GESTIÓN CAMAS.")
        self.assertIn("vuelve a abrir el enlace", pasos[1])
        self.assertIn("El enlace ya aplica SERVICIO: UCI ADULTOS", pasos[2])
        self.assertIn("panel «Filtros»", pasos[2])
        self.assertIn("segmentadores de la página no cambian", pasos[2])

    def test_si_no_es_exacta_el_ultimo_paso_explica_por_que(self):
        datos = procedencia(A.resultado(apariciones=[]))
        self.assertIn("no hay un visual con esta cifra", datos["pasos"][-2]["texto"])
        self.assertTrue(datos["pasos"][-1]["texto"].endswith(datos["motivo"]))
        aproximada = procedencia(A.resultado(apariciones=[A.LINEA_INICIO]))
        self.assertIn("Mira el gráfico de líneas «OCUPACIÓN POR DÍA»", aproximada["pasos"][-2]["texto"])
        self.assertIn("referencia", aproximada["pasos"][-1]["texto"])

    def test_agrupada_pide_comparar_con_la_tabla_de_la_respuesta(self):
        datos = procedencia(A.resultado(pagina="GESTIÓN CAMAS", grupo=[A.POR_SERVICIO]))
        self.assertEqual(datos["agrupacion"], ["SERVICIO"])
        self.assertIn("gráfico de barras", datos["pasos"][-2]["texto"])
        self.assertIn("por SERVICIO", datos["pasos"][-1]["texto"])


class TextosTest(unittest.TestCase):
    def test_tipo_legible_de_los_visuales_de_power_bi(self):
        casos = {"card": "tarjeta", "tableEx": "tabla", "pivotTable": "matriz", "slicer": "segmentador",
                 "clusteredBarChart": "gráfico de barras", "lineClusteredColumnComboChart": "gráfico combinado",
                 "donutChart": "gráfico de anillo", "gauge": "medidor", "PBI_CV_123": "visual", None: "visual"}
        for tipo, esperado in casos.items():
            self.assertEqual(textos.tipo_legible(tipo), esperado, tipo)

    def test_ubicacion_en_rejilla_de_tres_por_tres_sobre_el_centro_del_visual(self):
        tamano = {"ancho": 1200, "alto": 600}
        caja = {"ancho": 100, "alto": 100}
        self.assertEqual(textos.ubicacion({**caja, "x": 0, "y": 0}, tamano), "arriba a la izquierda")
        self.assertEqual(textos.ubicacion({**caja, "x": 550, "y": 250}, tamano), "en el centro")
        self.assertEqual(textos.ubicacion({**caja, "x": 1100, "y": 500}, tamano), "abajo a la derecha")
        self.assertEqual(textos.ubicacion({**caja, "x": 550, "y": 0}, tamano), "arriba, al centro")
        self.assertIsNone(textos.ubicacion(None, tamano))

    def test_medida_y_nota_de_actualizacion_del_tablero(self):
        datos = procedencia(A.caso_ocupacion_hoy())
        self.assertEqual(datos["medida"], {"nombre": "% OCUPACIÓN", "origen": "Medida del tablero",
                                           "unidad": None})
        self.assertEqual(datos["nota"], "La cifra puede cambiar cuando el tablero se actualiza.")
        self.assertNotIn("permisos", datos["nota"])

    def test_el_enlace_no_queda_vacio_si_la_aparicion_no_trae_pagina_ni_esta_en_el_catalogo(self):
        suelta = {"report": A.INFORME, "visual_id": "v-no-existe", "visual_type": "card"}
        datos = procedencia(A.resultado(apariciones=[suelta], pagina="GESTIÓN CAMAS"))
        self.assertEqual(datos["enlace"], enlace_para_resultado(A.resultado(pagina="GESTIÓN CAMAS"), links=A.ENLACES))
        self.assertTrue(datos["enlace"]["url"].endswith("/p-camas"))

    def test_y_n_mas_lo_calcula_el_backend(self):
        muchas = [A.aparicion("INICIO", f"v-{n}", "card", f"TARJETA {n}") for n in range(9)]
        datos = procedencia(A.resultado(apariciones=muchas))
        self.assertEqual((len(datos["otras_apariciones"]), datos["total_apariciones"], datos["apariciones_restantes"]),
                         (5, 9, 3))
        self.assertEqual(procedencia(A.caso_ocupacion_hoy())["apariciones_restantes"], 0)


class SinDatosInternosTest(unittest.TestCase):
    def test_no_salen_rutas_de_archivo_dax_ni_nombres_tecnicos(self):
        resultados = [A.caso_ocupacion_hoy(filtros=[A.SERVICIO, A.ANIO, A.SEDE]),
                      A.resultado(pagina="GESTIÓN CAMAS", grupo=[A.POR_SERVICIO]),
                      A.resultado(apariciones=[])]
        for result in resultados:
            texto = json.dumps(procedencia(result), ensure_ascii=False)
            for prohibido in ("source_file", "visual.json", "interno", "CALCULATE", "EVALUATE", "dax"):
                self.assertNotIn(prohibido, texto)
            self.assertIsNone(re.search(r"[\w'’]\[[^\]]+\]", texto), texto)  # Tabla[Columna]


if __name__ == "__main__":
    unittest.main()
