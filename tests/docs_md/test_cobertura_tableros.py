"""Ningún tablero del área de trabajo queda sin documentación viva en docs_tableros/.

    python -m unittest tests.docs_md.test_cobertura_tableros

El catálogo de enlaces (`data/catalog/report_links.json`) está ignorado por git: si no está (CI, worktree
sin `DOCS_MD_DATA_ROOT`), la comparación con el catálogo se salta y queda la comprobación fija.
"""
import unittest

from src.comun.json_io import leer_json
from src.docs_md import diccionario as D
from src.docs_md import esqueleto_modelo as E
from src.docs_md import repositorio as R

RAIZ = R.DOCS_TABLEROS
MODELOS_DEL_AREA = 43  # modelos semánticos con informe en el área de trabajo (report_links.json, 2026-10-29)


class CoberturaTablerosTest(unittest.TestCase):
    def test_cada_modelo_del_catalogo_tiene_documentacion(self):
        if not (D.raiz_datos() / "data" / "catalog" / "report_links.json").exists():
            self.skipTest("sin data/catalog/report_links.json (use DOCS_MD_DATA_ROOT=<checkout principal>)")
        modelos = E.modelos_del_catalogo()
        self.assertGreaterEqual(len(modelos), MODELOS_DEL_AREA)
        sin_documentar = [m["semantic_model"] for m in E.faltantes(raiz_docs=RAIZ)]
        self.assertEqual(sin_documentar, [], "modelos sin carpeta en docs_tableros/ (python -m tools.documentar_tableros generar --faltantes --escribir)")

    def test_hay_un_grupo_por_modelo_y_no_se_repiten(self):
        claves = {}
        for grupo in sorted(p for p in RAIZ.iterdir() if p.is_dir()):
            manifest = leer_json(grupo / "manifest.json", {}, bom=True) or {}
            clave = manifest.get("semantic_model_key")
            self.assertTrue(clave, f"{grupo.name}: el manifest no trae semantic_model_key")
            self.assertNotIn(clave, claves, f"{grupo.name} y {claves.get(clave)} documentan el mismo modelo")
            claves[clave] = grupo.name
        self.assertGreaterEqual(len(claves), MODELOS_DEL_AREA)

    def test_cada_pagina_del_catalogo_tiene_su_md(self):
        if not (D.raiz_datos() / "data" / "catalog" / "report_links.json").exists():
            self.skipTest("sin data/catalog/report_links.json")
        hechos = E.grupos_documentados(RAIZ)
        for modelo in E.modelos_del_catalogo():
            grupo = hechos.get(modelo["semantic_model_key"])
            if grupo is None or "pbir_path" in (leer_json(RAIZ / grupo / "manifest.json", {}, bom=True) or {}):
                continue  # los grupos con PBIP se miden con `diccionario cobertura`
            documentadas = len([p for p in R.listar_paginas(grupo, RAIZ) if p["archivo"] != R.ARCHIVO_GENERAL])
            with self.subTest(grupo=grupo):
                self.assertGreaterEqual(documentadas, len(modelo["paginas"]))


if __name__ == "__main__":
    unittest.main()
