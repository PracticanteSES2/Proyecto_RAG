"""La foto del golden master es reproducible y se actualiza sin perder casos.

Pruebas unitarias de tests/resolution/golden/capture.py (sin motor ni data/): fecha fija,
actualización parcial (--solo), casos pendientes conservados y fecha relativa del evaluador.
"""
import datetime as dt
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tests.eval import expectations  # noqa: E402
from tests.resolution.golden import capture  # noqa: E402


def _case(case_id, status="success"):
    return {"id": case_id, "turns": [{"input": case_id, "status": status}]}


class FotoReproducibleTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self._tmp.name)
        self.order = [c["id"] for c in json.loads(capture.BANCOS["holdout"].read_text(encoding="utf-8"))["casos"]]

    def tearDown(self):
        self._tmp.cleanup()

    def test_la_fecha_fija_sale_de_meta_json_si_no_se_da_otra(self):
        (self.folder / capture.META).write_text(json.dumps({"hoy": "2026-11-04"}), encoding="utf-8")
        self.assertEqual(capture.resolve_hoy(None, self.folder), dt.date(2026, 11, 4))
        self.assertEqual(capture.resolve_hoy("2025-01-31", self.folder), dt.date(2025, 1, 31))
        self.assertIsNone(capture.resolve_hoy("real", self.folder))

    def test_sin_meta_json_la_fecha_es_la_de_hoy(self):
        self.assertEqual(capture.resolve_hoy(None, self.folder), dt.date.today())

    def test_una_corrida_parcial_actualiza_solo_sus_casos(self):
        full = [_case(i) for i in self.order]
        capture.save_foto({"holdout": full}, self.folder)
        changed = self.order[1]
        capture.save_foto({"holdout": [_case(changed, "not_found")]}, self.folder)
        saved = capture.load_foto(self.folder)["holdout"]
        self.assertEqual([c["id"] for c in saved], self.order)
        self.assertEqual({c["id"]: c["turns"][0]["status"] for c in saved}[changed], "not_found")
        self.assertEqual({c["turns"][0]["status"] for c in saved if c["id"] != changed}, {"success"})

    def test_los_casos_pendientes_conservan_el_comportamiento_correcto(self):
        pending = self.order[0]
        capture.save_foto({"holdout": [_case(i) for i in self.order]}, self.folder)
        capture.save_foto({"holdout": [_case(i, "error") for i in self.order]}, self.folder,
                          conservar={f"holdout/{pending}"})
        saved = {c["id"]: c["turns"][0]["status"] for c in capture.load_foto(self.folder)["holdout"]}
        self.assertEqual(saved[pending], "success")
        self.assertEqual(saved[self.order[1]], "error")

    def test_las_diferencias_de_un_pendiente_no_fallan_y_se_avisa_al_resolverlo(self):
        pendientes = {"eval/a": {"caso": "eval/a"}, "eval/b": {"caso": "eval/b"}}
        diffs = ["eval/a t1 status: x -> y", "eval/c: resultado pass -> fail"]
        fallan, pendientes_dif = capture.split_pendientes(diffs, pendientes)
        self.assertEqual(fallan, ["eval/c: resultado pass -> fail"])
        self.assertEqual(pendientes_dif, ["eval/a t1 status: x -> y"])
        actual = {"eval": [{"id": "a"}, {"id": "b"}]}
        self.assertEqual(capture.pendientes_resueltos(pendientes_dif, pendientes, actual), ["eval/b"])

    def test_el_evaluador_usa_la_fecha_fija_para_lo_relativo(self):
        previous = expectations.HOY
        try:
            expectations.HOY = dt.date(2026, 1, 15)
            self.assertEqual(expectations.resolve_year("anterior"), 2025)
            self.assertEqual(expectations.resolve_period({"month": "anterior"}), (2025, 12))
        finally:
            expectations.HOY = previous


if __name__ == "__main__":
    unittest.main()
