"""
Golden master del motor de resolución: corre los tres bancos (simulador, real y holdout) en el
arnés realista con `--llm fake` y compara cada turno con la foto de tests/resolution/golden/foto
(status, ruta, indicador, modelo, filtros, agrupación, DAX normalizado, opciones y respuesta).

    python -X utf8 -m tests.resolution.test_golden            # los tres bancos (~1 h)
    GOLDEN_BANCOS=eval python -X utf8 -m tests.resolution.test_golden
    GOLDEN_SOLO=BH01,H02 python -X utf8 -m tests.resolution.test_golden
    GOLDEN_OMITIR=1 ...                                       # no corre (p. ej. sin data/ real)
    GOLDEN_ESTRICTO=1 ...                                     # falla en vez de omitir
    GOLDEN_HOY=AAAA-MM-DD ...                                 # otra fecha fija (por defecto la de la foto)

Reproducible cualquier día: corre con la FECHA FIJA de foto/meta.json (simulador, periodos
relativos y evaluador), no con la fecha real.

Requiere el data/ real (catálogos, Qdrant y embeddings) del checkout principal, que no está
versionado. Sin data/ la prueba se OMITE con un mensaje (no dice «OK»; con GOLDEN_ESTRICTO=1
falla). La foto solo vale contra el data/ con que se tomó (huella en foto/meta.json): si el data/
local es otro, la prueba corre igual y, si hay diferencias, el fallo lo advierte. En ese caso la
red de seguridad de un cambio es comparar contra una foto propia:

    git stash / worktree en el commit base
    python -X utf8 -m tests.resolution.golden.capture --out <tmp>/base
    (volver al cambio)
    python -X utf8 -m tests.resolution.golden.capture --out <tmp>/cambio --compare <tmp>/base

La foto se regenera SOLO cuando un cambio de comportamiento es intencional (y se justifica en el
commit, por grupos de diferencias):

    python -X utf8 -m tests.resolution.golden.capture --out tests/resolution/golden/foto
    python -X utf8 -m tests.resolution.golden.capture --out tests/resolution/golden/foto --solo BH01,H02

Regresiones conocidas sin arreglar: foto/pendientes.json. Esos casos conservan en la foto el
comportamiento correcto, sus diferencias se imprimen como «PENDIENTE» y no fallan; al arreglarlos
la prueba avisa de que hay que quitarlos de la lista.
"""
import os
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tests.resolution.golden import capture  # noqa: E402


def _omitir(motivo):
    """Omite la prueba con un mensaje claro; con GOLDEN_ESTRICTO=1 es un fallo."""
    assert not os.getenv("GOLDEN_ESTRICTO"), f"golden master no ejecutable: {motivo}"
    print(f"golden master OMITIDO (no se comprobó nada): {motivo}")
    return False


def comprobar_golden():
    """True si se comparó y coincide; False si se omitió; AssertionError si hay diferencias."""
    if os.getenv("GOLDEN_OMITIR"):
        print("golden master OMITIDO (GOLDEN_OMITIR)")
        return False
    try:
        from tests.realistic import harness
        harness.resolve_data_root()
    except Exception as error:  # sin data/ real no hay golden master
        return _omitir(str(error))
    bancos = tuple(b.strip() for b in os.getenv("GOLDEN_BANCOS", "eval,real,holdout").split(",") if b.strip())
    solo = {s.strip() for s in os.getenv("GOLDEN_SOLO", "").split(",") if s.strip()}
    expected = capture.load_foto(capture.DEFAULT_FOTO)
    assert expected, f"no hay foto en {capture.DEFAULT_FOTO}"
    meta = capture.load_meta(capture.DEFAULT_FOTO)
    huella = capture.huella_datos()
    otros_datos = ""
    if meta.get("datos") and meta["datos"] != huella:
        # Se corre igual (omitir escondería regresiones): si hay diferencias, el mensaje lo advierte.
        otros_datos = (f" · OJO: el data/ local (huella {huella}) no es el de la foto (huella {meta['datos']}, "
                       f"tomada en {meta.get('commit')}): las diferencias pueden venir de los datos y no del "
                       "código; compara contra una foto propia del commit base (ver el encabezado)")
        print(f"AVISO golden master{otros_datos}")
    hoy = capture.resolve_hoy(os.getenv("GOLDEN_HOY"), capture.DEFAULT_FOTO)
    pendientes = capture.load_pendientes(capture.DEFAULT_FOTO)
    started = time.perf_counter()
    actual = capture.capture(bancos, solo, progress=False, hoy=hoy)
    out = Path(tempfile.gettempdir()) / "golden_ultima_corrida"
    capture.save_foto(actual, out, meta=capture.build_meta(hoy))
    diffs, pending = capture.split_pendientes(capture.compare(expected, actual, bancos), pendientes)
    print(f"golden master: {time.perf_counter() - started:.0f} s · hoy = {hoy} · foto "
          f"{capture.latency_summary(expected)} · ahora {capture.latency_summary(actual)} · corrida guardada en {out}")
    for diff in pending:
        print("PENDIENTE", diff)
    for case in capture.pendientes_resueltos(pending, pendientes, actual):
        print(f"AVISO: {case} ya coincide con la foto: quítalo de {capture.DEFAULT_FOTO / capture.PENDIENTES}")
    for diff in diffs:
        print("DIF", diff)
    assert not diffs, f"{len(diffs)} diferencia(s) con la foto{otros_datos}"
    return True


def test_golden_master():
    comprobar_golden()


if __name__ == "__main__":
    print("OK" if comprobar_golden() else "OMITIDO")
