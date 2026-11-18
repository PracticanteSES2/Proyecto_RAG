"""Documentación inicial de un tablero sin PBIP (`src/docs_md/esqueleto_modelo.py`), con un catálogo sintético.

    python -m unittest tests.docs_md.test_esqueleto_modelo
"""
import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from src.comun import columnas_sensibles as C
from src.docs_md import diccionario as D
from src.docs_md import esqueleto_modelo as E
from src.docs_md import formato as F
from src.docs_md import refresco_modelo
from src.docs_md import repositorio as R

TABLAS = "[ID],[Name],[Description],[IsHidden],[StorageMode],[Expression]\n1,CAMAS,,False,Import,\n2,usuario,,False,DirectQuery,\n"
COLUMNAS = (
    "[ID],[Name],[Table],[DataType],[Description],[IsHidden],[Type],[Expression],[SummarizeBy],[FormatString]\n"
    "1,CODIGO,CAMAS,String,,False,Data,,,\n"
    "2,OCUPADA,CAMAS,Integer,,False,Calculated,\"IF(CAMAS[ESTADO]=2,1,0)\",Sum,\n"
    "3,ESTADO,CAMAS,Integer,,False,Data,,,\n"
    "4,usu_clave,usuario,String,,False,Data,,,\n"
    "5,usu_nombres,usuario,String,,False,Data,,,\n"
    "6,usu_correo,usuario,String,,False,Data,,,\n"
)
MEDIDAS = (
    "[ID],[Name],[Table],[Description],[DataType],[Expression],[FormatString],[IsHidden],[DisplayFolder]\n"
    "1,%OCUPACION,CAMAS,,Double,SUM(CAMAS[OCUPADA])/COUNT(CAMAS[CODIGO]),,False,\n"
)
RELACIONES = "[ID],[IsActive],[CrossFilteringBehavior],[FromTable],[FromColumn],[FromCardinality],[ToTable],[ToColumn],[ToCardinality]\n"


def _catalogo(raiz: Path, paginas: list[str], clave: str = "tablero_camas", modelo: str = "TABLERO_CAMAS") -> None:
    (raiz / "data" / "catalog").mkdir(parents=True, exist_ok=True)
    (raiz / "data" / "catalog" / "report_links.json").write_text(json.dumps({
        "workspace": {"name": "Area"},
        "models": {modelo: {"semantic_model": modelo, "reports": [{"name": modelo, "pages": [
            {"name": f"ReportSection{i}", "display_name": nombre, "order": i} for i, nombre in enumerate(paginas)]}]}},
    }), encoding="utf-8")
    (raiz / "data" / "catalog" / "model_registry.json").write_text(json.dumps(
        {"models": [{"semantic_model": modelo, "semantic_model_key": clave}]}), encoding="utf-8")
    carpeta = raiz / "data" / "model_metadata" / clave
    carpeta.mkdir(parents=True, exist_ok=True)
    for nombre, texto in (("tables.csv", TABLAS), ("columns.csv", COLUMNAS), ("measures.csv", MEDIDAS),
                          ("relationships.csv", RELACIONES)):
        (carpeta / nombre).write_text(texto, encoding="utf-8")
    (carpeta / "_metadata_sync.json").write_text(json.dumps({"synced_at": "2026-10-29T19:39:48+00:00"}), encoding="utf-8")


class EsqueletoModeloTest(unittest.TestCase):
    def setUp(self):
        self.raiz = Path(tempfile.mkdtemp())
        self.docs = self.raiz / "docs_tableros"
        self.docs.mkdir()
        self.addCleanup(shutil.rmtree, self.raiz, ignore_errors=True)
        _catalogo(self.raiz, ["INICIO", "General", "GIRO CAMA ", "OCUPACION DIA", "Duplicado de INICIO"])
        self.info = E.modelos_del_catalogo(self.raiz)[0]

    def _generar(self, **opciones):
        return E.generar(self.info, self.raiz, fecha="2026-11-12", **opciones)

    def test_manifest_y_grupo(self):
        manifest = self._generar()["manifest"]
        self.assertEqual(manifest["source_group"], "tablero_camas")
        self.assertEqual(manifest["report"], "TABLERO CAMAS")
        self.assertEqual(manifest["semantic_model"], "TABLERO_CAMAS")
        self.assertEqual(manifest["aliases"], ["TABLERO CAMAS"])  # sin alias de una sola palabra
        self.assertEqual(E.grupo_de("dashboard_gestion"), "tablero_dashboard_gestion")

    def test_documentos_validos_y_una_pagina_por_pagina_del_informe(self):
        documentos = self._generar()["documentos"]
        self.assertEqual([d.pagina for d in documentos],
                         ["GENERAL", "INICIO", "PÁGINA GENERAL", "GIRO CAMA", "OCUPACION DIA", "Duplicado de INICIO"])
        for doc in documentos:
            self.assertEqual(F.validar(doc), [], doc.pagina)
            self.assertEqual(F.validar(F.serializar(doc)), [], doc.pagina)
        self.assertEqual(len({R.archivo_para(d) for d in documentos}), len(documentos))

    def test_pagina_solo_dice_lo_que_consta(self):
        documentos = {d.pagina: d for d in self._generar()["documentos"]}
        ocupacion = documentos["OCUPACION DIA"]
        self.assertEqual(ocupacion.meta["bloque"], "Día")
        self.assertEqual(ocupacion.meta["id_pagina"], "ReportSection3")
        self.assertEqual(ocupacion.meta["tablas"], [])
        self.assertIn("por confirmar", ocupacion.proposito)
        self.assertEqual(set(ocupacion.secciones), {"Observaciones", F.SECCION_HISTORIAL})  # ni Indicadores ni Visuales
        self.assertIn("la medida %OCUPACION", ocupacion.buscar("Observaciones", "Coincidencia por nombre").texto)
        self.assertNotIn("[%OCUPACION]", F.serializar(ocupacion))  # no se cita como medida documentada de la página
        general = documentos["PÁGINA GENERAL"]
        self.assertEqual(general.meta["pagina_pbip"], "General")
        self.assertIsNotNone(documentos["Duplicado de INICIO"].buscar("Observaciones", "Copia de otra página"))

    def test_general_describe_el_modelo_y_marca_credenciales_y_datos_personales(self):
        general = self._generar(resumen="Resumen redactado.", nombre_funcional="Camas")["documentos"][0]
        self.assertTrue(general.proposito.startswith("Resumen redactado.\n\n"))
        self.assertIn("tiene 5 páginas en Power BI", general.proposito)
        self.assertIn("2 tablas, 1 medida, 1 columna calculada y 0 relaciones", general.proposito)
        self.assertEqual(general.meta["nombre_funcional"], "Camas")
        self.assertIn("modo DirectQuery", general.buscar("Fuentes de datos", "usuario").texto)
        medida = general.buscar("Definiciones", "Medida %OCUPACION").texto
        self.assertTrue(medida.startswith("Calcula la división de la suma de la columna OCUPADA de CAMAS entre"))
        self.assertIn("por confirmar", medida)
        credenciales = general.buscar("Observaciones", "Credenciales").texto
        self.assertIn("usuario[usu_clave]", credenciales)
        self.assertNotIn("consultable", credenciales)  # el motor no lo impide: la documentación no lo promete
        self.assertNotIn("usu_clave", general.buscar("Fuentes de datos", "usuario").texto)
        personales = general.buscar("Observaciones", "Datos personales").texto
        self.assertIn("usuario[usu_correo]", personales)
        self.assertNotIn("usu_nombres", personales)  # nombres de colaboradores permitidos (decisión 2026-11-12)
        self.assertNotIn("no se deben mostrar", personales)
        self.assertIsNone(general.buscar("Observaciones", "Sin medidas"))

    def test_modelo_sin_medidas_lo_dice(self):
        (self.raiz / "data" / "model_metadata" / "tablero_camas" / "measures.csv").write_text(MEDIDAS.split("\n")[0] + "\n", encoding="utf-8")
        general = self._generar()["documentos"][0]
        self.assertNotIn("Definiciones", general.secciones)
        self.assertIn("no define medidas", general.buscar("Observaciones", "Sin medidas").texto)

    def test_escribir_no_pisa_y_el_diccionario_hereda_la_descripcion(self):
        res = E.escribir(self.info, self.raiz, raiz_docs=self.docs, fecha="2026-11-12")
        carpeta = self.docs / "tablero_camas"
        self.assertTrue((carpeta / "manifest.json").exists())
        self.assertEqual(len(res["escritos"]), 1 + 6 + 1)  # manifest, general + 5 páginas, diccionario
        diccionario = R.leer_diccionario("tablero_camas", raiz=self.docs)
        medida = diccionario.buscar("Medidas", "[%OCUPACION]").texto
        self.assertTrue(medida.startswith("Medida %OCUPACION. Calcula la división de la suma de la columna OCUPADA de CAMAS"), medida)
        self.assertIn("Cálculo: `SUM(CAMAS[OCUPADA])/COUNT(CAMAS[CODIGO])`", medida)
        self.assertTrue(diccionario.buscar("Columnas calculadas", "CAMAS[OCUPADA]").texto.startswith(D.POR_CONFIRMAR))

        (carpeta / "md" / "inicio.md").write_text((carpeta / "md" / "inicio.md").read_text(encoding="utf-8").replace(
            "contenido está por confirmar", "contenido ya fue revisado"), encoding="utf-8")
        otra = E.escribir(self.info, self.raiz, raiz_docs=self.docs, fecha="2026-11-13")
        self.assertEqual(otra["escritos"], [])
        self.assertEqual(len(otra["omitidos"]), 7)
        self.assertIn("ya fue revisado", (carpeta / "md" / "inicio.md").read_text(encoding="utf-8"))

    def test_faltantes_deja_de_listar_lo_documentado(self):
        self.assertEqual([m["semantic_model_key"] for m in E.faltantes(self.raiz, self.docs)], ["tablero_camas"])
        E.escribir(self.info, self.raiz, raiz_docs=self.docs, con_diccionario=False)
        self.assertEqual(E.faltantes(self.raiz, self.docs), [])

    def test_refrescar_corrige_lo_generado_y_respeta_lo_redactado(self):
        def clase_anterior(col, tabla=None):
            return C.PERSONAL if re.search(r"nombres|correo", col) else None

        with mock.patch.object(E, "es_credencial", lambda *_: False), mock.patch.object(D, "es_credencial", lambda *_: False), \
                mock.patch.object(E, "clase_sensible", clase_anterior):
            E.escribir(self.info, self.raiz, raiz_docs=self.docs, fecha="2026-11-12")  # como lo dejaba la versión anterior
        general = R.leer_pagina("tablero_camas", "GENERAL", self.docs)
        self.assertIn("usu_clave", general.buscar("Fuentes de datos", "usuario").texto)
        general.proposito = "Resumen redactado por el área."
        general.buscar("Fuentes de datos", "CAMAS").texto = "Camas habilitadas por servicio (revisado)."
        R.guardar_pagina("tablero_camas", general, self.docs)

        res = refresco_modelo.refrescar(self.info, self.raiz, raiz_docs=self.docs, fecha="2026-11-18")
        self.assertEqual(len(res["escritos"]), 2)  # _general.md y _diccionario.md
        general = R.leer_pagina("tablero_camas", "GENERAL", self.docs)
        self.assertEqual(general.proposito, "Resumen redactado por el área.")
        self.assertEqual(general.buscar("Fuentes de datos", "CAMAS").texto, "Camas habilitadas por servicio (revisado).")
        self.assertNotIn("usu_clave", general.buscar("Fuentes de datos", "usuario").texto)
        self.assertIn("usuario[usu_clave]", general.buscar("Observaciones", "Credenciales").texto)
        self.assertNotIn("usu_nombres", general.buscar("Observaciones", "Datos personales").texto)
        self.assertEqual(general.meta["version"], 2)
        self.assertEqual(general.entradas(F.SECCION_HISTORIAL)[-1].nombre, "2026-11-18 · v2")
        tabla = R.leer_diccionario("tablero_camas", raiz=self.docs).buscar("Tablas", "usuario").texto
        self.assertNotIn("usu_clave", tabla)
        self.assertIn("Origen:", tabla)  # lo que añade el diccionario se conserva

        self.assertEqual(refresco_modelo.refrescar(self.info, self.raiz, raiz_docs=self.docs, fecha="2026-11-19")["escritos"], [])

    def test_refrescar_sin_cambios_no_escribe_aunque_una_columna_traiga_espacios(self):
        columnas = self.raiz / "data" / "model_metadata" / "tablero_camas" / "columns.csv"
        columnas.write_text(COLUMNAS + "7,MECANISMO  DE FRACTURA ,CAMAS,String,,False,Data,,,\n", encoding="utf-8")
        E.escribir(self.info, self.raiz, raiz_docs=self.docs, fecha="2026-11-12")
        self.assertEqual(refresco_modelo.refrescar(self.info, self.raiz, raiz_docs=self.docs, fecha="2026-11-18")["escritos"], [])

    def test_refrescar_no_toca_un_grupo_documentado_desde_pbip(self):
        E.escribir(self.info, self.raiz, raiz_docs=self.docs, fecha="2026-11-12")
        general = R.leer_pagina("tablero_camas", "GENERAL", self.docs)
        general.secciones["Observaciones"] = [e for e in general.entradas("Observaciones") if e.nombre != "Sin PBIP"]
        R.guardar_pagina("tablero_camas", general, self.docs)
        res = refresco_modelo.refrescar(self.info, self.raiz, raiz_docs=self.docs, fecha="2026-11-18")
        self.assertEqual(res["escritos"], [])
        self.assertIn("omitido", res)

    def test_sin_metadatos_del_modelo_falla_con_mensaje(self):
        shutil.rmtree(self.raiz / "data" / "model_metadata")
        with self.assertRaises(FileNotFoundError):
            self._generar()


class ColumnasSensiblesTest(unittest.TestCase):
    """La documentación marca las mismas columnas que el motor bloquea (src.comun.columnas_sensibles), con
    columnas reales de los modelos del área de trabajo."""

    COLUMNAS = {
        "CIRUGIAS": ("PRIMER_NOMBRE", "PRIMER_APELLIDO", "CIRUJANO", "FECHADOCUMENTO"),
        "CONSULTA_URGENCIAS": ("NOM1", "NOMBRE_MEDICO"),
        "USUARIOS": ("USUPLATLOGIN", "usu_password", "usu_correo", "COLABORADOR"),
    }

    def setUp(self):
        raiz = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, raiz, ignore_errors=True)
        _catalogo(raiz, ["INICIO"])
        carpeta = raiz / "data" / "model_metadata" / "tablero_camas"
        tablas = "[ID],[Name],[Description],[IsHidden],[StorageMode],[Expression]\n" + "".join(
            f"{i},{t},,False,Import,\n" for i, t in enumerate(self.COLUMNAS, 1))
        columnas = COLUMNAS.splitlines()[0] + "\n" + "".join(
            f"{i},{c},{t},String,,False,Data,,,\n"
            for i, (t, c) in enumerate(((t, c) for t, cols in self.COLUMNAS.items() for c in cols), 1))
        (carpeta / "tables.csv").write_text(tablas, encoding="utf-8")
        (carpeta / "columns.csv").write_text(columnas, encoding="utf-8")
        (carpeta / "measures.csv").write_text(MEDIDAS.splitlines()[0] + "\n", encoding="utf-8")
        self.general = E.generar(E.modelos_del_catalogo(raiz)[0], raiz, fecha="2026-11-18")["documentos"][0]

    def test_misma_clasificacion_que_el_motor(self):
        personales = self.general.buscar("Observaciones", "Datos personales").texto
        credenciales = self.general.buscar("Observaciones", "Credenciales").texto
        for tabla, cols in self.COLUMNAS.items():
            for col in cols:
                ref = f"{tabla}[{col}]"
                clase = C.clase_sensible(col, tabla)
                self.assertEqual(ref in personales, clase == C.PERSONAL, ref)
                self.assertEqual(ref in credenciales, clase == C.CREDENCIAL, ref)

    def test_nombres_de_pacientes_si_y_de_colaboradores_no(self):
        personales = self.general.buscar("Observaciones", "Datos personales").texto
        for ref in ("CIRUGIAS[PRIMER_NOMBRE]", "CONSULTA_URGENCIAS[NOM1]", "USUARIOS[usu_correo]"):
            self.assertIn(ref, personales)
        for ref in ("CIRUJANO", "NOMBRE_MEDICO", "COLABORADOR", "FECHADOCUMENTO"):
            self.assertNotIn(ref, personales)

    def test_credenciales_no_se_listan_entre_las_columnas(self):
        self.assertIn("USUARIOS[USUPLATLOGIN]", self.general.buscar("Observaciones", "Credenciales").texto)
        fuentes = self.general.buscar("Fuentes de datos", "USUARIOS").texto
        self.assertNotIn("USUPLATLOGIN", fuentes)
        self.assertNotIn("usu_password", fuentes)
        self.assertIn("COLABORADOR", fuentes)


if __name__ == "__main__":
    unittest.main()
