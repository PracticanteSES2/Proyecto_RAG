"""El índice de visuales y páginas es seguro entre hilos: si otro hilo lo reconstruye para un catálogo nuevo
(el archivo cambió), quien ya tomó el índice del catálogo anterior sigue leyendo SUS visuales, nunca una mezcla."""
import threading
import unittest

from src.catalogo import visuales as V


def catalogo(visual_id: str, pagina: str) -> dict:
    return {"reports": [{"semantic_model": "MODELO", "pages": [
        {"page_name": pagina, "page_display_name": pagina, "visuals": [{"visual_id": visual_id}]}]}]}


class IndiceEntreHilosTest(unittest.TestCase):
    def test_el_indice_tomado_no_cambia_si_otro_hilo_indexa_otro_catalogo(self):
        viejo, nuevo = catalogo("v-viejo", "INICIO"), catalogo("v-nuevo", "CAMAS")
        tomado = V._indices(viejo)
        V._indices(nuevo)   # otro hilo recargó el catálogo
        visuales, paginas = tomado[1], tomado[2]
        self.assertIn(("modelo", "v-viejo"), visuales)
        self.assertNotIn(("modelo", "v-nuevo"), visuales)
        self.assertIn(("modelo", "inicio"), paginas)

    def test_busquedas_simultaneas_en_dos_catalogos_no_se_cruzan(self):
        viejo, nuevo = catalogo("v-viejo", "INICIO"), catalogo("v-nuevo", "CAMAS")
        errores = []

        def buscar(cat, visual_id, otro_id):
            for _ in range(2000):
                if V.visual_de(cat, "MODELO", visual_id) is None or V.visual_de(cat, "MODELO", otro_id):
                    errores.append(visual_id)
                    return

        hilos = [threading.Thread(target=buscar, args=(viejo, "v-viejo", "v-nuevo")),
                 threading.Thread(target=buscar, args=(nuevo, "v-nuevo", "v-viejo"))]
        for hilo in hilos:
            hilo.start()
        for hilo in hilos:
            hilo.join()
        self.assertEqual(errores, [])


if __name__ == "__main__":
    unittest.main()
