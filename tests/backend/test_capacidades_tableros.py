"""Capacidades: «tableros_documentacion» lista los tableros que tienen
documentación .md en docs_tableros/, también los que además son consultables."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from backend.app.services.capacidades import capacidades


def _raiz_docs(grupos: dict[str, list[str]]) -> Path:
    raiz = Path(tempfile.mkdtemp())
    for grupo, archivos in grupos.items():
        carpeta = raiz / grupo / "md"
        carpeta.mkdir(parents=True)
        for archivo in archivos:
            (carpeta / archivo).write_text("# Página\n", encoding="utf-8")
        informe = grupo.replace("_", " ").upper()  # como los manifest.json reales: «TABLERO CVC»
        (raiz / grupo / "manifest.json").write_text(json.dumps({"report": informe}), encoding="utf-8")
    return raiz


class _Router:
    models = [{"semantic_model": "TABLERO FARMACIA", "semantic_model_key": "tablero_farmacia"}]
    _documentation_dashboards = [("TABLERO FARMACIA", "tablero_farmacia")]


def _instancia():
    return SimpleNamespace(engine=SimpleNamespace(source_router=_Router()))


class TablerosDocumentacionTest(unittest.TestCase):
    def setUp(self):
        self.raiz_datos = Path(tempfile.mkdtemp())

    def test_incluye_los_documentados_aunque_sean_consultables(self):
        docs = _raiz_docs({"tablero_farmacia": ["_general.md", "inventario.md"],
                           "tablero_cvc": ["_general.md"]})
        r = capacidades(_instancia(), self.raiz_datos, raiz_docs=docs)
        self.assertEqual(len(r["tableros_datos"]), 1)
        self.assertEqual(r["tableros_documentacion"], ["CVC", "Farmacia"])
        self.assertIn("¿Qué muestra el tablero CVC?", r["ejemplos"])

    def test_ignora_grupos_sin_md_y_los_diccionarios(self):
        docs = _raiz_docs({"tablero_vacio": [], "tablero_eps": ["_general.md", "diccionario.md"]})
        (docs / "suelto.md").write_text("x", encoding="utf-8")
        r = capacidades(_instancia(), self.raiz_datos, raiz_docs=docs)
        self.assertEqual(r["tableros_documentacion"], ["EPS"])

    def test_raiz_inexistente_da_lista_vacia_sin_fallar(self):
        r = capacidades(_instancia(), self.raiz_datos, raiz_docs=self.raiz_datos / "no_existe")
        self.assertEqual(r["tableros_documentacion"], [])
        self.assertTrue(r["listo"])


if __name__ == "__main__":
    unittest.main()
