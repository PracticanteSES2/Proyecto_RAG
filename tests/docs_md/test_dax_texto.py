"""Frase en español de una fórmula DAX sencilla (`src/docs_md/dax_texto.py`).

    python -m unittest tests.docs_md.test_dax_texto
"""
import unittest

from src.docs_md.dax_texto import describir


class DescribirDaxTest(unittest.TestCase):
    def test_agregaciones_y_conteo_de_filas(self):
        self.assertEqual(describir("SUM(T[VALOR])"), "Calcula la suma de la columna VALOR de T.")
        self.assertEqual(describir("DISTINCTCOUNT('BD PARTOS'[Documento])"),
                         "Calcula el conteo de valores distintos de la columna Documento de BD PARTOS.")
        self.assertEqual(describir("COUNTROWS('GESTIONES')"), "Calcula el número de filas de GESTIONES.")

    def test_division_con_operador_y_con_divide(self):
        esperado = "Calcula la división de la suma de la columna DIAS de T entre la suma de la columna EGRESOS de T."
        self.assertEqual(describir("SUM(T[DIAS])/SUM(T[EGRESOS])"), esperado)
        self.assertEqual(describir("DIVIDE( SUM(T[DIAS]), SUM(T[EGRESOS]) )"), esperado)
        self.assertEqual(describir("DIVIDE( SUM(T[DIAS]), SUM(T[EGRESOS]), 0 )"),
                         esperado[:-1] + " (0 si el divisor es cero o vacío).")

    def test_la_aritmetica_alrededor_de_una_medida_no_se_pierde(self):
        medidas = {"A", "B"}
        self.assertEqual(describir("1 - [A]", medidas), "Calcula 1 menos la medida A.")
        self.assertEqual(describir("100 * [A]", medidas), "Calcula 100 por la medida A.")
        self.assertEqual(describir("[A] * (1 + [B])", medidas), "Calcula la medida A por (1 más la medida B).")
        self.assertNotIn("Calcula la medida A.", describir("-[A]", medidas))
        self.assertEqual(describir("'Tabla X'[A] + T[B]", medidas), "Calcula la medida A más la medida B.")

    def test_medidas_citadas_y_resta_desde_uno(self):
        self.assertEqual(describir("[A]/[B]", medidas={"A", "B"}), "Calcula la división de la medida A entre la medida B.")
        self.assertEqual(describir("T[A]/SUM(T[x])", medidas={"A"}),
                         "Calcula la división de la medida A entre la suma de la columna x de T.")
        self.assertEqual(describir("1-(SUM(T[a])/SUM(T[b]))"),
                         "Calcula 1 menos la división de la suma de la columna a de T entre la suma de la columna b de T.")

    def test_calculate_iferror_constantes_y_vacio(self):
        self.assertEqual(describir('CALCULATE(COUNT(T[id]), T[tipo] = "X")'),
                         "Calcula el conteo de valores de la columna id de T, con los filtros de la fórmula.")
        self.assertEqual(describir("IFERROR(SUM(T[a])/COUNT(U[b]),0)"),
                         "Calcula la división de la suma de la columna a de T entre el conteo de valores de la columna b de U "
                         "(0 si hay error).")
        self.assertEqual(describir("120"), "Valor fijo 120.")
        self.assertEqual(describir("BLANK()"), "Devuelve siempre vacío (BLANK); no calcula nada.")
        self.assertEqual(describir(""), "")

    def test_lo_que_no_entiende_se_resume_sin_inventar(self):
        dax = ("VAR m = MONTH(TODAY()) RETURN AVERAGEX( FILTER( SUMMARIZE('CAL', 'CAL'[Año]), 'CAL'[Año] = m ), "
               "CALCULATE(COUNT(TRIAGES[OID])) ) + [BASE]")
        frase = describir(dax, medidas={"BASE"}, tablas=["CAL", "TRIAGES", "OTRA"])
        self.assertEqual(frase, "Cálculo compuesto con las funciones MONTH, TODAY, AVERAGEX, FILTER, SUMMARIZE, CALCULATE y COUNT "
                                "sobre las tablas CAL y TRIAGES a partir de la medida BASE.")

    def test_la_frase_nunca_lleva_corchetes(self):
        # El diccionario hereda la frase cortando en el primer «[» (diccionario.conocimiento_md).
        for dax in ("SUM(T[a])/SUM(T[b])", "T[col] * 2", 'IF(T[a]="x",1,0)', "[M] + 1", "SUMX(T, T[a] * T[b])"):
            self.assertNotIn("[", describir(dax, medidas={"M"}, tablas=["T"]), dax)


if __name__ == "__main__":
    unittest.main()
