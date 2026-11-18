"""
Golden master del motor de resolución (refactor de query_plan_builder sin cambiar comportamiento).

Corre en el arnés realista (Power BI simulado, `--llm fake`) todas las preguntas de:
  - tests/eval/questions.json      (banco del simulador; turnos de texto y botones)
  - tests/real/banco_real.json     (pregunta + clics como run_banco: «elegir», modelo, página o defecto)
  - tests/real/banco_holdout.json  (igual)

y guarda por turno: status, ruta, indicador, modelo, filtros, agrupación, DAX normalizado,
opciones de contrapregunta y la respuesta mostrada. Además el resultado de cada caso del banco
del simulador (pasa / falla) y la latencia por turno (solo informativa).

    python -X utf8 -m tests.resolution.golden.capture --out tests/resolution/golden/foto
    python -X utf8 -m tests.resolution.golden.capture --out <tmp> --compare tests/resolution/golden/foto
    python -X utf8 -m tests.resolution.golden.capture --banco eval --solo i_opcion_por_boton --out <tmp>

La foto es reproducible cualquier día: se toma con una FECHA FIJA (`--hoy AAAA-MM-DD`, guardada en
foto/meta.json) que se inyecta al simulador de Power BI (sus datos llegan hasta «ayer»), al
planificador (periodos relativos: «este mes», «ayer») y al evaluador del banco. Sin `--hoy` se
reutiliza la fecha de la foto de referencia (`--compare`) o la de la foto que se sobrescribe.

meta.json guarda además la huella del data/ local (no versionado) con que se tomó: una foto solo
vale contra ESE data/ (tests.resolution.test_golden lo advierte si hay diferencias).

foto/pendientes.json: casos con una regresión conocida y todavía sin arreglar. Conservan en la foto
el comportamiento CORRECTO; sus diferencias se informan como «PENDIENTE» y no fallan. Al regenerar
la foto esos casos no se tocan (quien arregla la regresión quita el caso de pendientes.json).

    python -X utf8 -m tests.resolution.golden.capture --out tests/resolution/golden/foto --solo BH01,H02
        # con --solo o --banco la foto existente se ACTUALIZA solo en esos casos (no se pierde el resto)

SIM_CACHE_DIR: si no está definida se usa %TEMP%/proyecto_rag_golden/<checkout> (una caché por
worktree: Qdrant local no admite dos procesos sobre la misma carpeta). Dos corridas a la vez en el
MISMO worktree necesitan cada una su SIM_CACHE_DIR.
"""
import argparse
import datetime as dt
import functools
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import traceback
import types
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))



def preparar_entorno():
    """Variables de la corrida (solo al capturar: importar este módulo no cambia el entorno)."""
    # Una caché por checkout/worktree: Qdrant local no admite dos procesos en la misma carpeta y varios
    # worktrees corren el golden a la vez (con una carpeta común el segundo fallaba con «already accessed»).
    os.environ.setdefault("SIM_CACHE_DIR", str(Path(tempfile.gettempdir()) / "proyecto_rag_golden"
                                               / hashlib.sha1(str(REPO_ROOT).casefold().encode()).hexdigest()[:8]))
    os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
    # El presupuesto de tiempo del plan (90 s) convierte un turno lento en contrapregunta: con la máquina
    # cargada (varios agentes a la vez) eso sería una diferencia falsa. Aquí solo protege de un cuelgue.
    os.environ.setdefault("PLAN_TIME_BUDGET_S", "900")


BANCOS = {
    "eval": REPO_ROOT / "tests" / "eval" / "questions.json",
    "real": REPO_ROOT / "tests" / "real" / "banco_real.json",
    "holdout": REPO_ROOT / "tests" / "real" / "banco_holdout.json",
}
DEFAULT_FOTO = HERE / "foto"
NONE_ID = "__none__"
# Campos comparados (la latencia y el resultado del evaluador se guardan aparte).
TURN_FIELDS = ("input", "status", "route", "stage", "clarification_type", "metric", "metric_id",
               "semantic_model", "report", "dashboard", "result_type", "filters", "unapplied_terms",
               "group_by", "dax", "options", "prompt", "answer", "exception")
# dax_log (todas las consultas del turno, también las de exploración de dominios) depende del
# presupuesto de tiempo del plan (PLAN_TIME_BUDGET_S) y de la caché de dominios: entre dos corridas
# del MISMO código cambia en ~1 % de los turnos. Se guarda y se informa aparte, sin fallar.
SOFT_FIELDS = ("dax_log",)
META = "meta.json"
PENDIENTES = "pendientes.json"
# Carpetas de data/ que usa el arnés (las mismas que copia tests/realistic/overlay.py).
DATA_DIRS = ("catalog", "rag", "model_metadata", "vector_db", "semantic_documents")


# ----------------------------------------------------------------------------
# Fecha fija y huella de los datos locales
# ----------------------------------------------------------------------------

def as_fecha(value):
    """date desde date/datetime/«AAAA-MM-DD»; None si no hay valor."""
    if not value:
        return None
    if isinstance(value, dt.datetime):
        return value.date()
    if isinstance(value, dt.date):
        return value
    return dt.date.fromisoformat(str(value).strip())


def load_meta(folder):
    path = Path(folder) / META
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def load_pendientes(folder):
    """{«banco/caso»: {motivo, commit}} de foto/pendientes.json (vacío si no existe)."""
    path = Path(folder) / PENDIENTES
    if not path.exists():
        return {}
    return {item["caso"]: item for item in json.loads(path.read_text(encoding="utf-8")).get("pendientes") or []}


def huella_datos(data_root=None, tableros_root="auto"):
    """Huella del data/ local (contenido) y de tableros/ (rutas y tamaños) que usa el arnés.

    Ninguno está versionado: si cambian (catálogos regenerados, otro equipo), la foto deja de
    ser comparable aunque el código sea el mismo."""
    from tests.realistic import harness
    data_root = Path(data_root) if data_root else harness.resolve_data_root()
    digest = hashlib.sha1()
    for name in DATA_DIRS:
        base = data_root / name
        files = sorted(p for p in base.rglob("*") if p.is_file() and p.name != ".lock") if base.exists() else ()
        for path in files:
            digest.update(f"{path.relative_to(data_root).as_posix()}|".encode())
            digest.update(hashlib.sha1(path.read_bytes()).digest())
    if tableros_root == "auto":
        tableros_root = harness.default_tableros_root()
    if tableros_root and Path(tableros_root).exists():
        base = Path(tableros_root)
        for path in sorted(base.rglob("*.json")):
            digest.update(f"{path.relative_to(base).as_posix()}|{path.stat().st_size}|".encode())
    return digest.hexdigest()[:16]


def _commit():
    try:
        return subprocess.run(["git", "-C", str(REPO_ROOT), "rev-parse", "--short", "HEAD"], capture_output=True,
                              text=True, timeout=20).stdout.strip() or None
    except Exception:
        return None


def build_meta(hoy):
    return {"hoy": hoy.isoformat() if hoy else None, "datos": huella_datos(), "commit": _commit(),
            "capturada": dt.datetime.now().isoformat(timespec="seconds")}


def _fijar_hoy(engine, hoy):
    """Fecha de referencia del planificador (QueryPlanBuilder.today es inyectable)."""
    builder = getattr(engine, "query_plan_builder", None)
    if hoy and builder is not None:
        builder.today = hoy


# ----------------------------------------------------------------------------
# Normalización
# ----------------------------------------------------------------------------

def norm_dax(text):
    return " ".join(str(text or "").split())


def _jsonable(value):
    try:
        return json.loads(json.dumps(value, ensure_ascii=False, default=str, sort_keys=True))
    except Exception:
        return str(value)


_LATENCY_RE = re.compile(r"\b\d+[.,]\d+\s*s\b")


def norm_answer(text):
    text = str(text or "")
    return _LATENCY_RE.sub("<s>", text).strip()


def snapshot_turn(result, ui, buttons, question, latency):
    from tests.eval import expectations as ex
    result = result or {}
    sim = result.get("_sim") or {}
    filters = [
        {k: f.get(k) for k in ("type", "table", "column", "value", "values", "operator", "year", "month",
                               "start", "end", "date_range", "label") if f.get(k) is not None}
        for f in ex.applied_filters(result)
    ]
    dax_parts = [result.get("dax"), *ex.as_list(result.get("dax_queries"))]
    clar = result.get("clarification") or {}
    prompt = result.get("clarification_question") or (clar.get("question") if isinstance(clar, dict) else None)
    return {
        "input": question,
        "status": result.get("status"),
        "route": result.get("route"),
        "stage": result.get("stage"),
        "clarification_type": result.get("clarification_type"),
        "metric": result.get("metric"),
        "metric_id": result.get("metric_id"),
        "semantic_model": result.get("semantic_model"),
        "report": result.get("report"),
        "dashboard": result.get("dashboard"),
        "result_type": result.get("result_type"),
        "filters": _jsonable(filters),
        "unapplied_terms": ex.unapplied_terms(result),
        "group_by": ex.group_by_texts(result),
        "dax": [norm_dax(p) for p in dax_parts if p],
        "dax_log": [norm_dax(e.get("dax")) for e in ex.as_list(sim.get("dax_log")) if isinstance(e, dict)],
        "options": [{"id": str(b.get("id")), "label": b.get("label"), "caption": b.get("caption")}
                    for b in (buttons or [])],
        "prompt": prompt,
        "answer": norm_answer(ui),
        "exception": sim.get("exception"),
        "latency_s": round(latency, 3),
    }


# ----------------------------------------------------------------------------
# Corridas
# ----------------------------------------------------------------------------

class _Recorder:
    """Arnés que delega en tests.realistic.harness y guarda el último result crudo."""

    def __init__(self, harness):
        self._h = harness
        self.last = None

    def ask(self, engine, cm, formatter, text, quiet=True):
        result, ui = self._h.ask(engine, cm, formatter, text, quiet)
        self.last = (result, ui)
        return result, ui

    def ask_option(self, engine, cm, formatter, option_id, label=None, quiet=True):
        result, ui = self._h.choose(engine, cm, formatter, option_id, label, quiet)
        self.last = (result, ui)
        return result, ui

    def new_conversation(self, engine, cm):
        return self._h.new_conversation(engine, cm)


def _buttons(result):
    from src.chatbot.response_formatter import clarification_buttons
    return clarification_buttons(result) if (result or {}).get("status") == "needs_clarification" else []


def run_eval_case(case, system, recorder):
    """Igual que tests.eval.run.run_case (misma lógica de botones), guardando cada turno."""
    from tests.eval import expectations as ex
    from tests.eval import run as evalrun
    engine, cm, formatter = system[0], system[1], system[2]
    recorder.new_conversation(engine, cm)
    turns, buttons, aborted, passed_all = [], [], None, True
    for _index, turn in enumerate(case["turns"], 1):
        if aborted:
            turns.append({"input": turn.get("user") or f"[botón] {turn.get('button')}", "skipped": aborted})
            passed_all = False
            continue
        option = None
        if "button" in turn:
            option = evalrun.resolve_button(turn["button"], buttons)
            if option is None and turn.get("opcional") and not buttons:
                turns.append({"input": f"[botón] {turn['button']}", "skipped": "opcional"})
                continue
            if option is None:
                aborted = f"botón {turn['button']!r} no disponible"
                turns.append({"input": f"[botón] {turn['button']}", "skipped": aborted})
                passed_all = False
                continue
            question = option["label"]
        else:
            question = turn["user"]
        started = time.perf_counter()
        try:
            result, ui = evalrun.ask(recorder, engine, cm, formatter, question, option)
        except Exception as error:
            result = {"status": "error", "error": str(error),
                      "_sim": {"exception": f"{type(error).__name__}: {error}"}}
            ui = ""
        latency = time.perf_counter() - started
        buttons = _buttons(result)
        original = case["turns"][0].get("user") or ""
        asked = original if original == question else f"{original}\n{question}"
        _kind, checks = ex.evaluate_turn(turn.get("expect") or {}, result, ui, buttons, question=asked,
                                         forbid=case.get("forbid"), allow=case.get("allow"))
        snap = snapshot_turn(result, ui, buttons, question, latency)
        snap["passed"] = ex.turn_passed(checks)
        passed_all = passed_all and snap["passed"]
        turns.append(snap)
    recorder.new_conversation(engine, cm)
    xfail = evalrun.xfail_reason(case, "realistic")
    return {"id": case["id"], "applicable": evalrun.is_applicable(case, "realistic"),
            "outcome": evalrun.outcome_of(passed_all, xfail), "turns": turns}


def _fold(text):
    import unicodedata
    text = unicodedata.normalize("NFKD", str(text or "")).encode("ascii", "ignore").decode()
    return " ".join(text.casefold().split())


def pick_button(buttons, spec):
    """Copia de tests.real.run_real.pick_button (sin importar run_real)."""
    if not buttons:
        return None
    text = str(spec).strip()
    if text.isdigit() and 1 <= int(text) <= len(buttons):
        return buttons[int(text) - 1]
    if text.casefold() in ("__none__", "ninguna"):
        return next((b for b in buttons if str(b["id"]) == NONE_ID), None)
    folded = _fold(text)
    if not folded:
        return None
    real = [b for b in buttons if str(b["id"]) != NONE_ID]
    for test in (lambda b: _fold(b["label"]) == folded,
                 lambda b: folded in _fold(b["label"]),
                 lambda b: folded in _fold(b.get("caption"))):
        for b in real:
            if test(b):
                return b
    return None


def choose_button(case, buttons):
    """Copia de tests.real.run_banco.choose_button."""
    verdad = case.get("verdad") or {}
    for target in (case.get("elegir"), verdad.get("modelo"), verdad.get("pagina")):
        if target:
            button = pick_button(buttons, target)
            if button is not None:
                return button
    return next((b for b in buttons if str(b["id"]) != NONE_ID), None)


def run_real_case(case, system, recorder):
    """Como tests.real.run_banco.run_case: pregunta, hasta 2 clics y turnos extra."""
    engine, cm, formatter = system[0], system[1], system[2]
    recorder.new_conversation(engine, cm)
    turns = []

    def turn(runner, question):
        started = time.perf_counter()
        try:
            result, ui = runner()
        except Exception as error:
            result = {"status": "error", "error": str(error),
                      "_sim": {"exception": f"{type(error).__name__}: {error}"}}
            ui = ""
        latency = time.perf_counter() - started
        buttons = _buttons(result)
        turns.append(snapshot_turn(result, ui, buttons, question, latency))
        return result, buttons

    result, buttons = turn(lambda: recorder.ask(engine, cm, formatter, case["pregunta"]), case["pregunta"])
    clicks = 0
    while result.get("status") == "needs_clarification" and buttons and clicks < 2:
        button = choose_button(case, buttons)
        if button is None:
            break
        result, buttons = turn(lambda b=button: recorder.ask_option(engine, cm, formatter, b["id"], b["label"]),
                               f"[botón] {button['label']}")
        clicks += 1
    for extra in case.get("turnos_extra") or []:
        text = extra[len("texto:"):].strip() if extra.startswith("texto:") else extra
        result, buttons = turn(lambda t=text: recorder.ask(engine, cm, formatter, t), text)
    recorder.new_conversation(engine, cm)
    return {"id": case["id"], "turns": turns}


def capture(bancos=("eval", "real", "holdout"), solo=(), progress=True, hoy=None):
    """Corre los bancos y devuelve {banco: [casos]}. hoy (date o «AAAA-MM-DD»): fecha fija del
    simulador, del planificador y del evaluador; None = la fecha real (no reproducible otro día)."""
    from tests.eval import expectations
    preparar_entorno()
    hoy = as_fecha(hoy)
    previous = expectations.HOY
    expectations.HOY = hoy
    try:
        return _capture(bancos, solo, progress, hoy)
    finally:
        expectations.HOY = previous


def _capture(bancos, solo, progress, hoy):
    from tests.eval import run as evalrun
    from tests.realistic import harness
    recorder = _Recorder(harness)
    out = {}
    systems = {}
    # evalrun.build_system solo pasa a build_engine los argumentos que conoce: la fecha va ligada.
    arnes = types.SimpleNamespace(build_engine=functools.partial(harness.build_engine, today=hoy)) if hoy else harness

    def system_for(options):
        if options not in systems:
            # Un solo motor vivo (Qdrant local): se construye al cambiar de opciones.
            systems.clear()
            systems[options] = evalrun.build_system(arnes, "realistic", "fake", synthetic_exclude=options)
            _fijar_hoy(systems[options][0], hoy)
        return systems[options]

    def wanted(case_id):
        return not solo or case_id in solo

    if "eval" in bancos:
        data = evalrun.load_questions(BANCOS["eval"])
        groups = {}
        for case in data.get("cases") or []:
            if wanted(case["id"]):
                groups.setdefault(evalrun.harness_options(case), []).append(case)
        results = {}
        # Primero el grupo sin exclusiones (lo reutilizan los bancos reales).
        for options in sorted(groups, key=lambda o: (len(o) > 0, o)):
            system = system_for(options)
            for case in groups[options]:
                try:
                    results[case["id"]] = run_eval_case(case, system, recorder)
                except Exception:
                    results[case["id"]] = {"id": case["id"], "error": traceback.format_exc()[-2000:], "turns": []}
                if progress:
                    print(f"[eval] {results[case['id']].get('outcome', 'error'):5s} {case['id']}", flush=True)
        out["eval"] = [results[c["id"]] for c in data.get("cases") or [] if c["id"] in results]
    for name in ("real", "holdout"):
        if name not in bancos:
            continue
        data = json.loads(BANCOS[name].read_text(encoding="utf-8"))
        system = system_for(())
        items = []
        for case in data["casos"]:
            if not wanted(case["id"]):
                continue
            try:
                items.append(run_real_case(case, system, recorder))
            except Exception:
                items.append({"id": case["id"], "error": traceback.format_exc()[-2000:], "turns": []})
            if progress:
                print(f"[{name}] {case['id']}", flush=True)
        out[name] = items
    return out


# ----------------------------------------------------------------------------
# Comparación
# ----------------------------------------------------------------------------

def load_foto(folder):
    folder = Path(folder)
    return {name: json.loads((folder / f"{name}.json").read_text(encoding="utf-8"))
            for name in BANCOS if (folder / f"{name}.json").exists()}


def save_foto(data, folder, meta=None, conservar=()):
    """Guarda la corrida. conservar: «banco/caso» que NO se sobrescriben si ya están en la carpeta
    (pendientes). Los casos de la carpeta que la corrida no trae (corrida parcial con --solo o
    --banco) se conservan en su lugar; los que ya no están en el banco se quitan solo en una
    corrida completa del banco."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    previous = load_foto(folder)
    for name, items in data.items():
        old = {c["id"]: c for c in previous.get(name, [])}
        new = {c["id"]: c for c in items}
        for case_id in old:
            if f"{name}/{case_id}" in conservar and case_id in new:
                new[case_id] = old[case_id]
        order = _bank_order(name)
        partial = bool(old) and not set(order) <= set(new)
        if partial:
            new = {**old, **new}
        merged = [new[i] for i in order if i in new] + [c for i, c in new.items() if i not in set(order)]
        (folder / f"{name}.json").write_text(json.dumps(merged, ensure_ascii=False, indent=1), encoding="utf-8")
    if meta is not None:
        (folder / META).write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def _bank_order(name):
    data = json.loads(BANCOS[name].read_text(encoding="utf-8"))
    return [c["id"] for c in data.get("cases") or data.get("casos") or []]


def split_pendientes(diffs, pendientes):
    """(diferencias que fallan, diferencias de casos pendientes)."""
    def is_pending(diff):
        return diff.split(":", 1)[0].split(" ")[0] in pendientes
    return [d for d in diffs if not is_pending(d)], [d for d in diffs if is_pending(d)]


def pendientes_resueltos(diffs_pendientes, pendientes, actual):
    """Pendientes que se corrieron y ya coinciden con la foto (hay que quitarlos de pendientes.json)."""
    corridos = {f"{name}/{c['id']}" for name, items in actual.items() for c in items}
    con_diferencia = {d.split(":", 1)[0].split(" ")[0] for d in diffs_pendientes}
    return sorted(p for p in pendientes if p in corridos and p not in con_diferencia)


def compare(expected, actual, bancos=None, fields=None):
    """Lista de diferencias legibles (vacía = idéntico). fields: campos por turno (por defecto
    TURN_FIELDS; SOFT_FIELDS para las diferencias informativas)."""
    fields = fields or (*TURN_FIELDS, "skipped", "passed")
    soft = fields == SOFT_FIELDS
    diffs = []
    for name in bancos or expected:
        if name not in actual:
            continue
        exp = {c["id"]: c for c in expected.get(name, [])}
        act = {c["id"]: c for c in actual.get(name, [])}
        for case_id in act:
            if case_id not in exp:
                diffs.append(f"{name}/{case_id}: caso nuevo (no está en la foto)")
                continue
            e, a = exp[case_id], act[case_id]
            if not soft and e.get("outcome") != a.get("outcome"):
                diffs.append(f"{name}/{case_id}: resultado {e.get('outcome')} -> {a.get('outcome')}")
            if not soft and bool(e.get("error")) != bool(a.get("error")):
                diffs.append(f"{name}/{case_id}: error del runner {e.get('error')!r} -> {a.get('error')!r}")
            et, at = e.get("turns") or [], a.get("turns") or []
            if not soft and len(et) != len(at):
                diffs.append(f"{name}/{case_id}: {len(et)} turnos -> {len(at)}")
            for i, (te, ta) in enumerate(zip(et, at, strict=False), 1):
                for field in fields:
                    if te.get(field) != ta.get(field):
                        diffs.append(f"{name}/{case_id} t{i} {field}: {_short(te.get(field))} -> "
                                     f"{_short(ta.get(field))}")
    return diffs


def _short(value, limit=300):
    text = json.dumps(value, ensure_ascii=False, default=str)
    return text if len(text) <= limit else text[:limit] + "…"


def latency_summary(data):
    values = [t["latency_s"] for items in data.values() for c in items for t in c.get("turns") or []
              if isinstance(t.get("latency_s"), (int, float))]
    if not values:
        return {}
    values.sort()
    return {"turnos": len(values), "total_s": round(sum(values), 1), "media_s": round(sum(values) / len(values), 3),
            "p95_s": values[int(0.95 * (len(values) - 1))]}


def eval_score(data):
    items = data.get("eval") or []
    applicable = [c for c in items if c.get("applicable")]
    return sum(1 for c in applicable if c.get("outcome") in ("pass", "xpass")), len(applicable)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("--out", required=True, help="carpeta donde guardar la foto")
    parser.add_argument("--banco", default="eval,real,holdout")
    parser.add_argument("--solo", default="", help="ids separados por coma")
    parser.add_argument("--compare", help="foto de referencia para comparar")
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--hoy", help="fecha fija AAAA-MM-DD (por defecto la de --compare o la de la foto "
                                      "que se sobrescribe; «real» = la fecha de hoy, no reproducible)")
    args = parser.parse_args(argv)
    bancos = tuple(b.strip() for b in args.banco.split(",") if b.strip())
    solo = {s.strip() for s in args.solo.split(",") if s.strip()}
    hoy = resolve_hoy(args.hoy, args.compare, args.out)
    pendientes = load_pendientes(args.out)
    started = time.perf_counter()
    data = capture(bancos, solo, progress=not args.quiet, hoy=hoy)
    save_foto(data, args.out, meta=build_meta(hoy), conservar=set(pendientes))
    passed, total = eval_score(data)
    print(f"Capturado en {time.perf_counter() - started:.0f} s · hoy = {hoy or 'fecha real'} · "
          f"simulador {passed}/{total} · latencia {latency_summary(data)}")
    if pendientes:
        print(f"Se conservaron sin tocar {len(pendientes)} caso(s) pendiente(s): {sorted(pendientes)}")
    if args.compare:
        expected = load_foto(args.compare)
        diffs, pending = split_pendientes(compare(expected, data, bancos), load_pendientes(args.compare))
        print(f"Latencia de la foto: {latency_summary(expected)}")
        for d in compare(expected, data, bancos, SOFT_FIELDS):
            print("aviso", d[:300])
        for d in pending:
            print("PENDIENTE", d)
        for d in diffs:
            print("DIF", d)
        print(f"{len(diffs)} diferencia(s) · {len(pending)} de casos pendientes")
        return 1 if diffs else 0
    return 0


def resolve_hoy(explicit=None, *folders):
    """Fecha fija de la corrida: la explícita, o la de la primera carpeta con meta.json; si no hay
    ninguna, la fecha real de hoy (que queda escrita en meta.json y fija las corridas siguientes)."""
    if explicit and str(explicit).strip().casefold() == "real":
        return None
    if explicit:
        return as_fecha(explicit)
    for folder in folders:
        hoy = as_fecha(load_meta(folder).get("hoy")) if folder else None
        if hoy:
            return hoy
    return dt.date.today()


if __name__ == "__main__":
    raise SystemExit(main())
