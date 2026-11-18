"""Qué visual del tablero se señala como origen de la cifra."""
import unittest

from src.catalogo import visuales
from src.chatbot.procedencia import procedencia_para_resultado, visual_de_origen
from tests.procedencia import apoyo as A


class VisualDeOrigenTest(unittest.TestCase):
    def test_usa_el_visual_cuyos_filtros_aplico_el_motor_aunque_sea_de_otra_pagina(self):
        origen = visual_de_origen(A.caso_ocupacion_hoy(), A.CATALOGO)
        self.assertEqual((origen["visual_id"], origen["pagina_nombre"]), ("v-camas-ocup", "GESTIÓN CAMAS"))
        self.assertEqual(origen["pagina_id"], "p-camas")

    def test_sin_filtros_del_tablero_prefiere_la_tarjeta_de_la_pagina_de_la_respuesta(self):
        origen = visual_de_origen(A.resultado(pagina="GESTIÓN CAMAS"), A.CATALOGO)
        self.assertEqual(origen["visual_id"], "v-camas-ocup")
        origen = visual_de_origen(A.resultado(pagina="INICIO"), A.CATALOGO)
        self.assertEqual(origen["visual_id"], "v-inicio-ocup")

    def test_si_la_pagina_de_la_respuesta_no_tiene_el_indicador_gana_la_tarjeta_de_la_pagina_principal(self):
        origen = visual_de_origen(A.resultado(pagina="OTRA"), A.CATALOGO)
        self.assertEqual(origen["visual_id"], "v-inicio-ocup")

    def test_con_agrupacion_elige_el_visual_que_desglosa_por_esa_columna(self):
        origen = visual_de_origen(A.resultado(pagina="GESTIÓN CAMAS", grupo=[A.POR_SERVICIO]), A.CATALOGO)
        self.assertEqual(origen["visual_id"], "v-camas-barras")

    def test_con_agrupacion_cambia_la_tarjeta_del_plan_por_el_grafico_de_su_misma_pagina(self):
        result = A.resultado(origen=A.TARJETA_CAMAS, grupo=[A.POR_SERVICIO])
        self.assertEqual(visual_de_origen(result, A.CATALOGO)["visual_id"], "v-camas-barras")
        sin_desglose = A.resultado(origen=A.TARJETA_CAMAS, grupo=[A.POR_CAMA])
        self.assertEqual(visual_de_origen(sin_desglose, A.CATALOGO)["visual_id"], "v-camas-ocup")

    def test_sin_titulo_usa_el_rotulo_del_campo_como_nombre_del_visual(self):
        procedencia = procedencia_para_resultado(A.resultado(pagina="INICIO"), A.CATALOGO, A.ENLACES)
        self.assertEqual(procedencia["visual"]["titulo"], "% OCUPACIÓN")
        self.assertEqual(procedencia["ruta"], [
            {"tipo": "tablero", "texto": "INFORME HOSPITAL"}, {"tipo": "pagina", "texto": "INICIO"},
            {"tipo": "visual", "texto": "% OCUPACIÓN"}])

    def test_indicador_sin_apariciones_no_tiene_visual_y_llega_hasta_la_pagina(self):
        procedencia = procedencia_para_resultado(A.resultado(apariciones=[]), A.CATALOGO, A.ENLACES)
        self.assertIsNone(procedencia["visual"])
        self.assertIsNone(procedencia["minimapa"])
        self.assertEqual([p["tipo"] for p in procedencia["ruta"]], ["tablero", "pagina"])

    def test_el_enlace_abre_la_pagina_del_visual_de_origen(self):
        procedencia = procedencia_para_resultado(A.caso_ocupacion_hoy(), A.CATALOGO, A.ENLACES)
        self.assertTrue(procedencia["enlace"]["url"].endswith("/r-hospital/p-camas"))
        self.assertEqual(procedencia["enlace"]["pagina"], "GESTIÓN CAMAS")

    def test_otras_apariciones_no_repiten_el_origen_y_tienen_tope(self):
        muchas = A.TODAS + [A.aparicion("GESTIÓN CAMAS", f"v-extra-{i}", "card", f"EXTRA {i}") for i in range(8)]
        procedencia = procedencia_para_resultado(A.resultado(apariciones=muchas), A.CATALOGO, A.ENLACES)
        self.assertEqual(procedencia["total_apariciones"], 12)
        self.assertEqual(len(procedencia["otras_apariciones"]), 5)
        self.assertNotIn("INFORME HOSPITAL › INICIO › % OCUPACIÓN",
                         [o["texto"] for o in procedencia["otras_apariciones"]])

    def test_sin_catalogo_de_visuales_sigue_dando_la_ruta_con_lo_que_trae_el_plan(self):
        procedencia = procedencia_para_resultado(A.caso_ocupacion_hoy(), {}, A.ENLACES)
        self.assertEqual(procedencia["ruta"][1]["texto"], "GESTIÓN CAMAS")
        self.assertIsNone(procedencia["minimapa"])


class CatalogoDeVisualesTest(unittest.TestCase):
    def test_busca_visuales_y_paginas_por_modelo_sin_importar_tildes(self):
        informe, pagina, visual = visuales.visual_de(A.CATALOGO, "modelo hospital", "v-camas-ocup")
        self.assertEqual((informe["report"], pagina["page_name"], visual["visual_type"]),
                         ("INFORME HOSPITAL", "p-camas", "card"))
        self.assertEqual(visuales.pagina_de(A.CATALOGO, A.MODELO, "gestion camas")[1]["page_name"], "p-camas")
        self.assertEqual(visuales.pagina_de(A.CATALOGO, A.MODELO, "p-camas")[1]["page_name"], "p-camas")
        self.assertIsNone(visuales.visual_de(A.CATALOGO, "OTRO MODELO", "v-camas-ocup"))

    def test_el_tamano_de_la_pagina_es_la_caja_de_los_visuales_visibles_y_se_marca_estimado(self):
        _, pagina = visuales.pagina_de(A.CATALOGO, A.MODELO, "p-camas")
        self.assertEqual(visuales.tamano_pagina(pagina), {"ancho": 1280.0, "alto": 720.0, "estimado": True})
        self.assertIsNone(visuales.tamano_pagina({"visuals": []}))

    def test_catalogo_ausente_devuelve_none_y_el_existente_se_lee(self):
        self.assertIsNone(visuales.cargar_catalogo(A.FIXTURES / "no_existe.json"))
        self.assertEqual(visuales.cargar_catalogo(A.FIXTURES / "catalogo_visuales.json")["schema_version"], "2")


if __name__ == "__main__":
    unittest.main()
