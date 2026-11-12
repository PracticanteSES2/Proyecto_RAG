"""Minimapa de la página: visual de origen resaltado y segmentadores que hay que tocar."""
import copy
import unittest

from src.chatbot.procedencia import procedencia_para_resultado
from src.chatbot.procedencia_minimapa import MAX_VISUALES, minimapa
from tests.procedencia import apoyo as A


def mapa(result, enlaces=None):
    return procedencia_para_resultado(result, A.CATALOGO, enlaces if enlaces is not None else {})["minimapa"]


class MinimapaTest(unittest.TestCase):
    def test_tamano_estimado_lleva_la_nota_de_esquema_aproximado(self):
        datos = mapa(A.caso_ocupacion_hoy())
        self.assertEqual((datos["ancho"], datos["alto"], datos["estimado"]), (1280.0, 720.0, True))
        self.assertIn("Esquema aproximado", datos["nota"])

    def test_con_el_lienzo_real_no_hay_nota_y_el_tamano_no_es_estimado(self):
        datos = procedencia_para_resultado(A.caso_ocupacion_hoy(), A.catalogo_con_lienzo(), {})["minimapa"]
        self.assertEqual((datos["ancho"], datos["alto"], datos["estimado"], datos["nota"]),
                         (1280.0, 720.0, False, None))

    def test_los_visuales_aparcados_fuera_del_lienzo_no_se_dibujan_ni_agrandan_la_pagina(self):
        catalogo = A.catalogo_con_lienzo()
        pagina = A.pagina_de(catalogo, "GESTIÓN CAMAS")
        pagina["visuals"].append({"visual_id": "v-aparcado", "visual_type": "tableEx", "is_hidden": False,
                                  "position": {"x": 0, "y": 2800, "z": 50, "width": 1280, "height": 459}})
        datos = procedencia_para_resultado(A.caso_ocupacion_hoy(), catalogo, {})["minimapa"]
        self.assertEqual((datos["ancho"], datos["alto"]), (1280.0, 720.0))
        self.assertNotIn("v-aparcado", [v["id"] for v in datos["visuales"]])
        # Sin lienzo real, el mismo visual estira la página estimada hasta 3259 de alto.
        sin_lienzo = copy.deepcopy(A.CATALOGO)
        A.pagina_de(sin_lienzo, "GESTIÓN CAMAS")["visuals"].append(pagina["visuals"][-1])
        estimado = procedencia_para_resultado(A.caso_ocupacion_hoy(), sin_lienzo, {})["minimapa"]
        self.assertEqual((estimado["alto"], estimado["estimado"]), (3259.0, True))

    def test_si_el_visual_de_origen_esta_fuera_del_lienzo_no_hay_esquema_ni_ubicacion(self):
        catalogo = A.catalogo_con_lienzo()
        tarjeta = next(v for v in A.pagina_de(catalogo, "GESTIÓN CAMAS")["visuals"] if v["visual_id"] == "v-camas-ocup")
        tarjeta["position"]["x"] = 4000
        datos = procedencia_para_resultado(A.caso_ocupacion_hoy(), catalogo, {})
        self.assertIsNone(datos["minimapa"])
        self.assertIsNone(datos["visual"]["ubicacion"])
        self.assertEqual(datos["nivel"], "aproximada")

    def test_la_descripcion_del_esquema_llega_redactada_con_su_articulo(self):
        datos = mapa(A.caso_ocupacion_hoy(filtros=[A.SERVICIO]))
        self.assertEqual(datos["descripcion"],
                         "Esquema de la página. Segmentador que debes usar: «SERVICIO» (paso 3). "
                         "El visual de la cifra es la tarjeta «OCUPACIÓN» (paso 4).")

    def test_papeles_origen_segmentador_a_usar_segmentador_dato_y_decoracion(self):
        datos = mapa(A.caso_ocupacion_hoy(filtros=[A.SERVICIO]))
        papeles = {v["id"]: v["papel"] for v in datos["visuales"]}
        self.assertEqual(papeles, {
            "d-fondo": "decoracion", "s-servicio": "segmentador_a_usar", "s-fecha": "segmentador",
            "v-camas-ocup": "origen", "v-camas-barras": "dato", "v-camas-tabla": "dato",
            "b-volver": "decoracion",
        })

    def test_el_origen_y_el_segmentador_llevan_el_numero_de_su_paso(self):
        procedencia = procedencia_para_resultado(A.caso_ocupacion_hoy(filtros=[A.SERVICIO]), A.CATALOGO, {})
        por_id = {v["id"]: v for v in procedencia["minimapa"]["visuales"]}
        pasos = {p["numero"]: p["texto"] for p in procedencia["pasos"]}
        self.assertIn("segmentador «SERVICIO»", pasos[por_id["s-servicio"]["paso"]])
        self.assertIn("tarjeta «OCUPACIÓN»", pasos[por_id["v-camas-ocup"]["paso"]])
        self.assertIsNone(por_id["s-fecha"]["paso"])

    def test_rotulos_visibles_y_geometria_sin_datos_internos(self):
        por_id = {v["id"]: v for v in mapa(A.caso_ocupacion_hoy())["visuales"]}
        origen = por_id["v-camas-ocup"]
        self.assertEqual((origen["x"], origen["y"], origen["ancho"], origen["alto"]), (980.0, 40.0, 280.0, 140.0))
        self.assertEqual((origen["tipo"], origen["rotulo"]), ("tarjeta", "OCUPACIÓN"))
        self.assertEqual(por_id["s-servicio"]["rotulo"], "SERVICIO")
        self.assertIsNone(por_id["d-fondo"]["rotulo"])
        self.assertEqual(set(origen), {"id", "x", "y", "ancho", "alto", "z", "tipo", "papel", "rotulo", "paso"})

    def test_los_visuales_ocultos_no_se_dibujan(self):
        self.assertNotIn("v-oculto", [v["id"] for v in mapa(A.caso_ocupacion_hoy())["visuales"]])

    def test_se_dibujan_de_atras_hacia_adelante(self):
        zs = [v["z"] for v in mapa(A.caso_ocupacion_hoy())["visuales"]]
        self.assertEqual(zs, sorted(zs))

    def test_sin_minimapa_si_el_visual_es_inferido_o_no_esta_en_el_catalogo(self):
        inferida = A.aparicion("PÁGINA DOCUMENTADA", "v-doc", "card", "OCUPACIÓN DOCUMENTADA", inferred=True)
        self.assertIsNone(mapa(A.resultado(apariciones=[inferida], pagina="PÁGINA DOCUMENTADA")))
        fantasma = A.aparicion("INICIO", "v-no-existe", "card", "X")
        self.assertIsNone(mapa(A.resultado(apariciones=[fantasma])))

    def test_tope_de_visuales_conserva_el_origen_y_los_segmentadores(self):
        pagina = copy.deepcopy(A.CATALOGO["reports"][0]["pages"][1])
        forma = pagina["visuals"][0]
        pagina["visuals"] = [{**forma, "visual_id": f"d-{i}"} for i in range(120)] + pagina["visuals"]
        datos = minimapa(pagina, "v-camas-ocup", {"s-servicio": 3}, 4)
        self.assertEqual(len(datos["visuales"]), MAX_VISUALES)
        ids = {v["id"] for v in datos["visuales"]}
        self.assertTrue({"v-camas-ocup", "s-servicio", "s-fecha", "v-camas-barras"} <= ids)


if __name__ == "__main__":
    unittest.main()
