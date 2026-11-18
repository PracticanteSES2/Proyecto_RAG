"""Lienzo real de las páginas leído de un PBIR sintético: tamaño, orden, páginas ocultas, textos y marcadores."""
import copy
import tempfile
import unittest
from pathlib import Path

from src.catalogo import lienzo as L
from src.catalogo import visuales
from src.comun.json_io import leer_json
from tools import sync_lienzo_paginas as herramienta

TABLEROS = Path(__file__).with_name("fixtures") / "tableros"
CATALOGO = {"reports": [{"semantic_model": "MODELO HOSPITAL", "report": "INFORME HOSPITAL", "pages": [
    {"page_name": "p-inicio", "page_display_name": "INICIO", "visuals": [
        {"visual_id": "v-inicio-ocup", "visual_type": "card", "visual_title": None,
         "position": {"x": 900, "y": 100, "width": 300, "height": 150}},
        {"visual_id": "v-aparcado", "visual_type": "card", "visual_title": "BORRADOR",
         "position": {"x": 100, "y": 3000, "width": 300, "height": 150}}]},
    {"page_name": "p-camas", "page_display_name": "GESTIÓN CAMAS", "visuals": []},
    {"page_name": "p-sin-pbir", "page_display_name": "OTRA", "visuals": [
        {"visual_id": "v-otra", "visual_type": "card", "position": {"x": 0, "y": 0, "width": 640, "height": 360}}]},
]}]}


def paginas(lienzo):
    return {p["id"]: p for p in lienzo["informes"][0]["paginas"]}


class LecturaDelPbirTest(unittest.TestCase):
    def setUp(self):
        self.lienzo = L.leer_lienzo_de_tableros(TABLEROS)

    def test_solo_salen_los_informes_con_paginas_y_sin_rutas_absolutas(self):
        self.assertEqual([i["informe"] for i in self.lienzo["informes"]], ["INFORME HOSPITAL"])
        self.assertNotIn(str(TABLEROS.parent), str(self.lienzo))

    def test_tamano_ajuste_y_orden_de_cada_pagina(self):
        por_id = paginas(self.lienzo)
        self.assertEqual(list(por_id), ["p-inicio", "p-camas", "p-alta"])  # el orden de pages.json
        self.assertEqual([(p["ancho"], p["alto"], p["ajuste"], p["orden"]) for p in por_id.values()],
                         [(1280.0, 720.0, "FitToPage", 1), (1280.0, 720.0, "FitToPage", 2),
                          (1280.0, 3259.0, "ActualSize", 3)])
        self.assertEqual(por_id["p-camas"]["nombre"], "GESTIÓN CAMAS")

    def test_pagina_oculta_en_modo_lectura(self):
        ocultas = {pagina_id: p["oculta"] for pagina_id, p in paginas(self.lienzo).items()}
        self.assertEqual(ocultas, {"p-inicio": False, "p-camas": True, "p-alta": False})

    def test_cuadros_de_texto_visibles_con_su_texto_y_posicion(self):
        textos = {t["id"]: t for t in paginas(self.lienzo)["p-inicio"]["textos"]}
        self.assertEqual(set(textos), {"t-ocupacion", "t-largo"})  # el oculto y la tarjeta no
        self.assertEqual(textos["t-ocupacion"], {"id": "t-ocupacion", "texto": "Ocupación del hospital",
                                                 "x": 900.0, "y": 60.0, "ancho": 300.0, "alto": 36.0})
        self.assertEqual(textos["t-largo"]["texto"], "Primera línea / Segunda línea")

    def test_marcadores_por_pagina_en_el_orden_del_informe(self):
        por_id = paginas(self.lienzo)
        self.assertEqual(por_id["p-camas"]["marcadores"],
                         [{"id": "m-uci", "nombre": "SOLO UCI"}, {"id": "m-todo", "nombre": "TODO"}])
        self.assertEqual(por_id["p-inicio"]["marcadores"], [])

    def test_resumen_para_el_informe_del_script(self):
        self.assertEqual(L.resumen(self.lienzo), {"informes": 1, "paginas": 3, "con_tamano": 3, "ocultas": 1,
                                                  "textos": 2, "marcadores": 2})


class FusionConElCatalogoTest(unittest.TestCase):
    def setUp(self):
        self.catalogo = copy.deepcopy(CATALOGO)
        self.anotadas = L.fusionar(self.catalogo, L.leer_lienzo_de_tableros(TABLEROS))
        self.inicio, self.camas, self.otra = self.catalogo["reports"][0]["pages"]

    def test_con_lienzo_el_tamano_es_real_y_sin_el_sigue_estimado(self):
        self.assertEqual(self.anotadas, 2)
        self.assertEqual(visuales.tamano_pagina(self.inicio), {"ancho": 1280.0, "alto": 720.0, "estimado": False})
        self.assertEqual(visuales.tamano_pagina(self.otra), {"ancho": 640.0, "alto": 360.0, "estimado": True})
        self.assertNotIn("lienzo", self.otra)

    def test_un_visual_aparcado_fuera_del_lienzo_no_agranda_la_pagina(self):
        dentro, aparcado = self.inicio["visuals"]
        self.assertFalse(visuales.fuera_del_lienzo(dentro, self.inicio))
        self.assertTrue(visuales.fuera_del_lienzo(aparcado, self.inicio))
        # Sin lienzo real no se puede saber: el estimado lo envuelve.
        self.assertFalse(visuales.fuera_del_lienzo(aparcado, CATALOGO["reports"][0]["pages"][0]))

    def test_la_pagina_oculta_queda_marcada(self):
        self.assertTrue(visuales.lienzo_de(self.camas)["oculta"])
        self.assertFalse(visuales.lienzo_de(self.inicio)["oculta"])
        self.assertEqual(visuales.lienzo_de(self.otra), {})

    def test_el_texto_de_encima_rotula_a_la_tarjeta_sin_titulo(self):
        sin_titulo, con_titulo = self.inicio["visuals"]
        self.assertEqual(visuales.texto_cercano(self.inicio, sin_titulo), "Ocupación del hospital")
        self.assertIsNone(visuales.texto_cercano(self.inicio, con_titulo))
        self.assertIsNone(visuales.texto_cercano(self.otra, self.otra["visuals"][0]))

    def test_el_informe_se_empareja_tambien_por_la_carpeta_del_pbip(self):
        catalogo = copy.deepcopy(CATALOGO)
        catalogo["reports"][0].update(semantic_model="OTRO MODELO", report="OTRO NOMBRE",
                                      report_definition_dir="C:\\x\\INFORME HOSPITAL.Report\\definition")
        self.assertEqual(L.fusionar(catalogo, L.leer_lienzo_de_tableros(TABLEROS)), 2)
        self.assertEqual(L.fusionar(copy.deepcopy(CATALOGO), None), 0)


class ArchivoGeneradoTest(unittest.TestCase):
    def test_el_script_escribe_el_archivo_y_no_lo_reescribe_si_nada_cambio(self):
        with tempfile.TemporaryDirectory() as carpeta:
            salida = Path(carpeta) / "catalog" / "lienzo_paginas.json"
            self.assertEqual(herramienta.main(["--tableros", str(TABLEROS), "--output", str(salida), "--dry-run"]), 0)
            self.assertFalse(salida.exists())
            datos, escrito = herramienta.sincronizar(TABLEROS, salida)
            self.assertTrue(escrito)
            self.assertEqual(datos["con_tamano"], 3)
            self.assertEqual(leer_json(salida), L.leer_lienzo_de_tableros(TABLEROS))
            self.assertEqual(L.cargar_lienzo(salida)["schema_version"], L.VERSION_ESQUEMA)
            self.assertFalse(herramienta.sincronizar(TABLEROS, salida)[1])

    def test_sin_carpeta_de_tableros_o_sin_informes_termina_con_error(self):
        with tempfile.TemporaryDirectory() as carpeta:
            salida = Path(carpeta) / "lienzo.json"
            self.assertEqual(herramienta.main(["--tableros", str(Path(carpeta) / "no"), "--output", str(salida)]), 1)
            self.assertEqual(herramienta.main(["--tableros", carpeta, "--output", str(salida)]), 1)
            self.assertFalse(salida.exists())
            self.assertIsNone(L.cargar_lienzo(salida))

    def test_el_script_tiene_ayuda(self):
        with self.assertRaises(SystemExit) as salida:
            herramienta.main(["--help"])
        self.assertEqual(salida.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
