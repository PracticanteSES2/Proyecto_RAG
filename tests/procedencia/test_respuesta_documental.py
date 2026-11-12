"""Procedencia de una respuesta redactada con la documentación (documento › página › sección)."""
import json
import unittest

from src.chatbot.procedencia import procedencia_para_resultado
from tests.procedencia import apoyo as A


def fuente(archivo, pagina, seccion, **extra):
    return {"score": 0.6, "chunk_type": "visual", "dashboard": pagina, "semantic_model": A.MODELO,
            "source_file": archivo, "relative_path": f"tablero_hospital\\md\\{archivo}", "section": seccion,
            "technical_catalog": "data\\catalog\\hospital_rag.json", "text": "Texto del fragmento.", **extra}


RESULTADO = {
    "status": "success", "route": "rag", "answer": "La página muestra la ocupación.",
    "dashboard": "GESTIÓN CAMAS",
    "sources": [fuente("gestion_camas.md", "GESTIÓN CAMAS", "visuals"),
                fuente("gestion_camas.md", "GESTIÓN CAMAS", "visuals"),
                fuente("C:\\interno\\docs\\inicio.md", "INICIO", "Columnas clave")],
}


class RespuestaDocumentalTest(unittest.TestCase):
    def setUp(self):
        self.procedencia = procedencia_para_resultado(RESULTADO, A.CATALOGO, A.ENLACES)

    def test_nivel_documental_con_ruta_documento_pagina_seccion(self):
        self.assertEqual((self.procedencia["nivel"], self.procedencia["etiqueta_nivel"]),
                         ("documental", "Documentación"))
        self.assertEqual(self.procedencia["ruta"], [
            {"tipo": "documento", "texto": "gestion_camas.md"}, {"tipo": "pagina", "texto": "GESTIÓN CAMAS"},
            {"tipo": "seccion", "texto": "Visualizaciones"}])

    def test_documentos_sin_repetir_y_solo_con_el_nombre_del_archivo(self):
        self.assertEqual(self.procedencia["documentos"], [
            {"documento": "gestion_camas.md", "pagina": "GESTIÓN CAMAS", "seccion": "Visualizaciones"},
            {"documento": "inicio.md", "pagina": "INICIO", "seccion": "Columnas clave"}])
        texto = json.dumps(self.procedencia, ensure_ascii=False)
        for prohibido in ("interno", "tablero_hospital", "technical_catalog", "source_file", "Texto del fragmento"):
            self.assertNotIn(prohibido, texto)

    def test_no_tiene_visual_pasos_ni_minimapa_y_avisa_que_no_consulto_power_bi(self):
        self.assertIsNone(self.procedencia["visual"])
        self.assertIsNone(self.procedencia["minimapa"])
        self.assertEqual(self.procedencia["pasos"], [])
        self.assertIn("documentación", self.procedencia["nota"])

    def test_enlaza_la_pagina_que_cita_la_documentacion(self):
        self.assertTrue(self.procedencia["enlace"]["url"].endswith("/p-camas"))

    def test_sin_fuentes_no_hay_procedencia(self):
        self.assertIsNone(procedencia_para_resultado({**RESULTADO, "sources": []}, A.CATALOGO, A.ENLACES))


if __name__ == "__main__":
    unittest.main()
