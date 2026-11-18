"""
Evaluación de las expectativas de un turno (tolerantes y verificables).

Cada turno del banco de preguntas trae un bloque `expect` (ver README.md). Este
módulo traduce ese bloque a una lista de comprobaciones:

    {"check": "route", "ok": True | False | None, "detail": "..."}

ok=None significa "no aplica" (p. ej. comprobar la métrica de una respuesta
que terminó en contrapregunta: ya falla la ruta, no se cuenta dos veces).

Además se aplican SIEMPRE unas prohibiciones por defecto (respuesta "None",
excepción, términos internos, respuesta vacía, cifras inventadas en RAG, ...),
que el caso puede ampliar con `forbid` o desactivar con `allow`.
"""
import re
from datetime import date

from .quality import (
    _NUMBER as NUMBER_RE,
)
from .quality import (
    contains,
    extract_numbers,
    internal_terms,
    norm,
    source_texts,
    spanish_ratio,
    unsupported_numbers,
)

# Tipos de resultado de un turno (lo que se compara con expect["route"]).
KINDS = (
    "powerbi",          # dato de Power BI respondido
    "powerbi_empty",    # consulta válida sin datos para esos filtros
    "rag",              # respuesta documental
    "clarification",    # contrapregunta (con o sin botones)
    "out_of_scope",     # fuera del alcance de la documentación
    "conversacion",     # charla pura respondida por el portero (saludo, gracias, despedida)
    "not_found",        # «no encontré» (p. ej. tras «Ninguna de las anteriores»)
    "metric_not_resolved", "unsupported_filter", "powerbi_error",
    "dax_not_generated", "error", "otro",
)

DEFAULT_FORBID = (
    "none_text",            # la UI nunca muestra "None"
    "exception",            # el motor no lanza excepciones
    "internal_terms",       # sin "chunk", "embedding", "Qdrant", "prompt"...
    "empty_answer",         # siempre hay texto que mostrar
    "invented_numbers",     # en RAG: cifras que no están en las fuentes
    "english",              # respuestas largas en español
    "total_without_filter", # no dar un total ignorando un filtro pedido
)

GENERIC_FAILURES = (
    "No pude completar la consulta",
    "Ocurrió un error al procesar la consulta",
    "Power BI rechazó la consulta",
)

MONTHS = {
    "enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6,
    "julio": 7, "agosto": 8, "septiembre": 9, "setiembre": 9, "octubre": 10,
    "noviembre": 11, "diciembre": 12,
}


# ----------------------------------------------------------------------------
# Lectura del resultado
# ----------------------------------------------------------------------------


def classify(result):
    """Tipo de resultado de un turno (uno de KINDS)."""
    result = result or {}
    status = result.get("status")
    route = result.get("route")
    if status == "needs_clarification":
        return "clarification"
    if route == "out_of_scope":
        return "out_of_scope"
    if status == "success" and route == "conversacion":
        return "conversacion"
    if status == "success" and route == "rag":
        return "rag"
    if status == "success" and route == "powerbi":
        return "powerbi"
    if status == "empty_result":
        return "powerbi_empty"
    if status in ("not_found", "metric_not_resolved", "unsupported_filter",
                  "powerbi_error", "dax_not_generated", "error"):
        return status
    return "otro"


def as_list(value):
    if value is None:
        return []
    if isinstance(value, (list, tuple, set)):
        return list(value)
    return [value]


def _plans(result):
    plans = []
    for plan in [result.get("query_plan"), *as_list(result.get("query_plans"))]:
        if isinstance(plan, dict) and plan not in plans:
            plans.append(plan)
    details = result.get("details")
    if isinstance(details, dict) and details.get("metric") and details not in plans:
        plans.append(details)
    return plans


def metric_texts(result):
    """Etiquetas, ids y medidas de las métricas que usó el turno.

    Además del nombre de la medida se aceptan los títulos de sus visuales
    (TOTAL ATB es la tarjeta «Total de dosis de antibióticos suministradas»),
    el nombre con que coincidió la pregunta y la tabla que cuenta («Total de
    consultas» sobre CONSULTAS_PRIORITARIAS son las consultas prioritarias):
    el usuario conoce el indicador por cualquiera de ellos."""
    texts = [result.get("metric"), result.get("metric_id")]
    for measure in as_list(result.get("measures")):
        if isinstance(measure, dict):
            texts.append(measure.get("label"))
    extra = []
    for plan in _plans(result):
        metric = plan.get("metric") or {}
        if isinstance(metric, dict):
            texts += [metric.get("label"), metric.get("metric_id"), metric.get("measure"),
                      metric.get("dax_expression")]
            extra += [appearance.get("visual_title") for appearance in as_list(metric.get("appearances"))
                      if isinstance(appearance, dict)]
            extra.append(metric.get("table"))
        match = plan.get("metric_match") or {}
        if isinstance(match, dict):
            extra.append(match.get("matched_name"))
    texts += [t for t in extra if t and t not in texts]
    return [str(t) for t in texts if t]


def model_texts(result):
    """Modelo semántico, informe y página de la respuesta."""
    texts = [result.get("semantic_model"), result.get("report"), result.get("dashboard")]
    for plan in _plans(result):
        texts += [plan.get("semantic_model"), plan.get("report"), plan.get("dashboard")]
        metric = plan.get("metric") or {}
        if isinstance(metric, dict):
            texts += [metric.get("semantic_model"), metric.get("report")]
    return [str(t) for t in texts if t]


def applied_filters(result):
    filters = list(as_list(result.get("filters")))
    for plan in _plans(result):
        for item in as_list(plan.get("filters")):
            if item not in filters:
                filters.append(item)
    return [f for f in filters if isinstance(f, dict)]


def unapplied_terms(result):
    terms = list(as_list(result.get("unapplied_terms")))
    for plan in _plans(result):
        terms += [t for t in as_list(plan.get("unapplied_terms")) if t not in terms]
    return [str(t) for t in terms if t]


def dax_text(result):
    parts = [result.get("dax"), *as_list(result.get("dax_queries"))]
    sim = result.get("_sim") or {}
    parts += [entry.get("dax") for entry in as_list(sim.get("dax_log")) if isinstance(entry, dict)]
    return " ".join(str(p) for p in parts if p)


def group_by_texts(result):
    texts = []
    for plan in [result, *_plans(result)]:
        for item in as_list(plan.get("group_by")):
            if isinstance(item, dict):
                texts += [item.get("column"), item.get("label"), item.get("table")]
            elif item:
                texts.append(item)
    share = (result.get("query_plan") or {}).get("share_dimension") or {}
    texts += [share.get("column"), share.get("label")]
    return [str(t) for t in texts if t]


def table_headers(result, ui):
    """Encabezados de las tablas de la respuesta: los de las tablas markdown de la UI
    («| CAMA | SERVICIO |» seguida de «| --- |») y las columnas de las filas del resultado
    ('CAMAS DISPONIBLES[HCACODIGO]')."""
    headers = []
    lines = [line.strip() for line in str(ui or "").splitlines()]
    for index, line in enumerate(lines[:-1]):
        separator = lines[index + 1]
        if line.startswith("|") and re.fullmatch(r"\|(?:\s*:?-{3,}:?\s*\|)+", separator):
            headers += [cell.strip() for cell in line.strip("|").split("|") if cell.strip()]
    extra = [item.get("rows") for item in as_list(result.get("tables")) if isinstance(item, dict)]
    for rows in [result.get("rows"), *extra]:
        first = (rows or [None])[0] if isinstance(rows, list) else None
        if isinstance(first, dict):
            headers += [str(k) for k in first if k not in headers]
    return headers


def table_row_count(result, ui):
    """Filas de la tabla de la respuesta (resultado; si no, filas markdown sin la de total)."""
    rows = result.get("rows")
    if isinstance(rows, list) and rows and result.get("result_type") == "table":
        return len(rows)
    count = 0
    lines = [line.strip() for line in str(ui or "").splitlines()]
    for index, line in enumerate(lines):
        if not line.startswith("|") or re.fullmatch(r"\|(?:\s*:?-{3,}:?\s*\|)+", line):
            continue
        is_header = index + 1 < len(lines) and re.fullmatch(r"\|(?:\s*:?-{3,}:?\s*\|)+", lines[index + 1])
        if not is_header and "**total**" not in line.lower():
            count += 1
    return count


def _as_number(value):
    """Número de una celda (int/float o texto «2.410», «12,5 %»); None si no es numérica."""
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value if value is not None else "").replace("*", "").replace("%", "").strip()
    if not text or not NUMBER_RE.fullmatch(text):
        return None
    for candidate in (text.replace(".", "").replace(",", "."), text.replace(",", "")):
        try:
            return float(candidate)
        except ValueError:
            continue
    return None


def table_value_columns(result, ui):
    """Columnas de valores de las tablas de la respuesta: {nombre: [valores numéricos]}.

    Del resultado: columnas de medida («[__value]», «[PESO]»: SUMMARIZECOLUMNS las nombra
    entre corchetes) o, si no hay, las numéricas. Si el resultado no trae filas, las columnas
    numéricas de las tablas markdown de la UI (sin la fila de total)."""
    rows = result.get("rows")
    if isinstance(rows, list) and rows and all(isinstance(r, dict) for r in rows):
        keys = list(rows[0])
        numeric = {k: [_as_number(r.get(k)) for r in rows] for k in keys}
        numeric = {k: v for k, v in numeric.items() if all(x is not None for x in v)}
        measures = {k: v for k, v in numeric.items() if str(k).startswith("[")}
        return measures or numeric
    columns = {}
    lines = [line.strip() for line in str(ui or "").splitlines()]
    separator = re.compile(r"\|(?:\s*:?-{3,}:?\s*\|)+")
    index = 0
    while index < len(lines) - 1:
        if lines[index].startswith("|") and separator.fullmatch(lines[index + 1]):
            headers = [c.strip() for c in lines[index].strip("|").split("|")]
            body = []
            index += 2
            while index < len(lines) and lines[index].startswith("|"):
                if "**total**" not in lines[index].lower():
                    body.append([c.strip() for c in lines[index].strip("|").split("|")])
                index += 1
            for position, header in enumerate(headers):
                values = [_as_number(row[position]) if position < len(row) else None for row in body]
                if values and all(v is not None for v in values):
                    columns[f"{header} #{len(columns)}"] = values
            continue
        index += 1
    return columns


def constant_table(result, ui, min_rows=3):
    """True si la respuesta es una tabla de ≥ min_rows filas cuyas columnas de valores repiten
    el mismo número en todas las filas (agrupación por una columna que no filtra la medida:
    «2.410 en cada fila»)."""
    columns = table_value_columns(result, ui)
    usable = [values for values in columns.values() if len(values) >= min_rows]
    return bool(usable) and all(len(set(values)) == 1 for values in usable)


def number_in(text, number):
    """True si `number` aparece en el texto (488.3, 488,3, 3.906,4, 12,5 %...)."""
    try:
        value = float(number)
    except (TypeError, ValueError):
        return contains(text, str(number))
    for token in NUMBER_RE.findall(str(text or "")):
        token = token.strip(".,")
        candidates = {token.replace(".", "").replace(",", "."), token.replace(",", "")}
        for candidate in candidates:
            try:
                if abs(float(candidate) - value) <= max(0.051, abs(value) * 1e-6):
                    return True
            except ValueError:
                continue
    return False


# ----------------------------------------------------------------------------
# Comprobaciones
# ----------------------------------------------------------------------------


def _check(name, ok, detail=""):
    return {"check": name, "ok": ok, "detail": detail}


# Fecha de referencia de los periodos relativos («actual», «anterior»). None = hoy. El golden master
# (tests/resolution/golden/capture.py) la fija para que la foto no dependa del día en que se corre.
HOY = None


def _hoy():
    return HOY or date.today()


def resolve_year(value):
    """Año esperado: entero, "actual" (año en curso) o "anterior" (año pasado)."""
    if isinstance(value, str):
        current = _hoy().year
        relative = {"actual": current, "anterior": current - 1}
        if norm(value) in relative:
            return relative[norm(value)]
        return int(value)
    return value


_MONTH_ABBREVIATIONS = {name[:3]: number for name, number in MONTHS.items()}

# Mes relativo a hoy («este mes», «el mes pasado»): {"month": "actual"} o
# {"month": "anterior"}; el año se deduce del mes si no se da.
_RELATIVE_MONTHS = {"actual": 0, "anterior": -1}


def resolve_period(spec):
    """(año, mes) esperados de un filtro de periodo; admite año y mes relativos."""
    year, month = spec.get("year"), spec.get("month")
    if isinstance(month, str) and norm(month) in _RELATIVE_MONTHS:
        today = _hoy()
        index = today.year * 12 + today.month - 1 + _RELATIVE_MONTHS[norm(month)]
        month = index % 12 + 1
        if year is None:
            year = index // 12
    return resolve_year(year), month


def month_number(value):
    """Mes como número: 4, "4", "04", "abril", "ABRIL", "Abr", "4 - abril"; None si no es un mes."""
    text = norm(value)
    if not text:
        return None
    for token in text.split():
        if token.isdigit() and 1 <= int(token) <= 12:
            return int(token)
        if token in MONTHS:
            return MONTHS[token]
        if token in _MONTH_ABBREVIATIONS:
            return _MONTH_ABBREVIATIONS[token]
    return None


def _is_month_column(column):
    """Columna de mes numérica o en texto: MES, NUM_MES, MES_NUM, NOMBRE_MES, MES_NOMBRE, MONTH..."""
    tokens = norm(column).split()
    return any(token in ("mes", "month", "mesnum", "nombremes") for token in tokens)


def _filter_ok(spec, filters, dax):
    """¿El filtro esperado está aplicado? spec: {column?, value?} o {year?, month?}."""
    if "year" in spec or "month" in spec:
        year, month = resolve_period(spec)
        year_ok = year is None
        month_ok = month is None
        for item in filters:
            column = norm(item.get("column"))
            if item.get("type") == "date_range":
                if year is not None and item.get("year") == year:
                    year_ok = True
                if month is not None and item.get("month") == month:
                    month_ok = True
                continue
            value = item.get("value")
            if year is not None and column in ("ano", "anio", "year", "a o") and str(value) == str(year):
                year_ok = True
            if month is not None and _is_month_column(column) and month_number(value) == int(month):
                month_ok = True
        if not (year_ok and month_ok) and dax:
            compact = dax.replace(" ", "")
            if year is not None and month is not None and f"DATE({year},{month}," in compact:
                year_ok = month_ok = True
            elif year is not None and month is None and f"DATE({year},1,1)" in compact:
                year_ok = True
        return year_ok and month_ok
    column, value = spec.get("column"), spec.get("value")
    for item in filters:
        if item.get("type") == "date_range":
            continue
        if column and not (contains(item.get("column"), column) or contains(item.get("concept"), column)
                           or contains(column, item.get("column") or "\x00")):
            continue
        if value is None or contains(item.get("value"), value) or contains(value, item.get("value") or "\x00"):
            return True
        # Filtro de varios valores («uci» -> SERVICIO IN {UCI ADULTOS, UCI NEONATAL}).
        if item.get("value") is None and any(contains(member, value) for member in item.get("values") or []):
            return True
    return False


def _filter_label(spec):
    if "year" in spec or "month" in spec:
        return "periodo " + "-".join(str(v) for v in resolve_period(spec) if v is not None)
    return f"{spec.get('column') or '*'}={spec.get('value')}"


def _filter_declared(spec, ui, result):
    """El filtro no se aplicó pero la respuesta lo dice (no lo esconde)."""
    if "year" in spec or "month" in spec:
        year, month = resolve_period(spec)
        words = [str(year or "")]
        words += [name for name, number in MONTHS.items() if number == month]
    else:
        words = [str(spec.get("value") or "")]
    low = norm(ui)
    declared_markers = ("no pude aplicar", "no entendi", "sin ese filtro", "no se aplic",
                        "se consideran todos", "no pude verificar")
    mentions = any(norm(w) and norm(w) in low for w in words)
    unapplied = any(contains(term, w) for term in unapplied_terms(result) for w in words if w)
    return (mentions and any(m in low for m in declared_markers)) or unapplied


def evaluate_turn(expect, result, ui, buttons, question="", forbid=(), allow=()):
    """Lista de comprobaciones de un turno."""
    expect = expect or {}
    result = result or {}
    kind = classify(result)
    checks = []

    # --- ruta / estado -------------------------------------------------------
    routes = as_list(expect.get("route"))
    if routes:
        checks.append(_check(
            "route", kind in routes,
            f"obtenido={kind} · esperado={'|'.join(routes)}",
        ))
    statuses = as_list(expect.get("status"))
    if statuses:
        checks.append(_check(
            "status", result.get("status") in statuses,
            f"obtenido={result.get('status')} · esperado={'|'.join(statuses)}",
        ))

    is_data = kind in ("powerbi", "powerbi_empty")

    # --- métrica / modelo ----------------------------------------------------
    metrics_any = as_list(expect.get("metrics_any"))
    if metrics_any:
        texts = metric_texts(result)
        if not is_data and not texts:
            checks.append(_check("metric", None, "sin dato de Power BI (no aplica)"))
        else:
            ok = any(contains(t, m) for t in texts for m in metrics_any)
            checks.append(_check(
                "metric", ok,
                f"métricas={texts[:4]} · aceptables={metrics_any}",
            ))
    models_any = as_list(expect.get("models_any"))
    if models_any:
        texts = model_texts(result)
        if not is_data and not texts:
            checks.append(_check("model", None, "sin dato de Power BI (no aplica)"))
        else:
            ok = any(contains(t, m) for t in texts for m in models_any)
            checks.append(_check("model", ok, f"modelo/informe={texts[:4]} · aceptables={models_any}"))

    # --- filtros -------------------------------------------------------------
    filters = applied_filters(result)
    dax = dax_text(result)
    missing_hidden = []
    for spec in as_list(expect.get("filters")):
        if not is_data:
            checks.append(_check(f"filter {_filter_label(spec)}", None, "sin dato de Power BI (no aplica)"))
            continue
        if _filter_ok(spec, filters, dax):
            checks.append(_check(f"filter {_filter_label(spec)}", True, "aplicado"))
        elif expect.get("allow_declared_filters", True) and _filter_declared(spec, ui, result):
            checks.append(_check(f"filter {_filter_label(spec)}", True, "no aplicado pero declarado en la respuesta"))
        else:
            missing_hidden.append(_filter_label(spec))
            applied = [(f.get("column"), f.get("value") if f.get("type") != "date_range"
                        else f"{f.get('year')}-{f.get('month')}") for f in filters]
            checks.append(_check(f"filter {_filter_label(spec)}", False, f"filtros aplicados={applied}"))

    # Filtros que NO deben aplicarse: palabras de alcance («general», «del hospital»,
    # «institucional») no son un valor de una columna (SERVICIOS = HOSPITALIZACIÓN GENERAL).
    for spec in as_list(expect.get("filters_none")):
        label = f"filter_none {_filter_label(spec)}"
        if not is_data:
            checks.append(_check(label, None, "sin dato de Power BI (no aplica)"))
            continue
        bad = _filter_ok(spec, filters, "")
        applied = [(f.get("column"), f.get("value")) for f in filters if f.get("type") != "date_range"]
        checks.append(_check(label, not bad, f"filtros aplicados={applied}" if bad else "no aplicado"))

    group_any = as_list(expect.get("group_by_any"))
    if group_any:
        if not is_data:
            checks.append(_check("group_by", None, "sin dato de Power BI (no aplica)"))
        else:
            texts = group_by_texts(result)
            ok = any(contains(t, g) for t in texts for g in group_any)
            checks.append(_check("group_by", ok, f"agrupado por={texts[:4]} · aceptables={group_any}"))
    if expect.get("result_type"):
        if not is_data:
            checks.append(_check("result_type", None, "sin dato de Power BI (no aplica)"))
        else:
            checks.append(_check(
                "result_type", result.get("result_type") == expect["result_type"],
                f"obtenido={result.get('result_type')} · esperado={expect['result_type']}",
            ))

    # --- tabla de detalle («qué camas»: columnas CAMA y SERVICIO) -----------
    # Cada elemento es un texto o una lista de alternativas que debe estar en
    # algún encabezado de la tabla mostrada (o en las columnas del resultado).
    table_columns = as_list(expect.get("table_columns"))
    if table_columns:
        if not is_data:
            checks.append(_check("table_columns", None, "sin dato de Power BI (no aplica)"))
        else:
            headers = table_headers(result, ui)
            missing = [
                alternatives for alternatives in (as_list(item) for item in table_columns)
                if not any(contains(header, needle) for header in headers for needle in alternatives)
            ]
            checks.append(_check(
                "table_columns", not missing,
                f"encabezados={headers[:8]} · faltan={missing}" if missing else f"encabezados={headers[:8]}",
            ))
    if expect.get("table_min_rows") is not None:
        if not is_data:
            checks.append(_check("table_min_rows", None, "sin dato de Power BI (no aplica)"))
        else:
            count = table_row_count(result, ui)
            checks.append(_check(
                "table_min_rows", count >= int(expect["table_min_rows"]),
                f"{count} filas (mín {expect['table_min_rows']})",
            ))

    # --- cifras esperadas ----------------------------------------------------
    for number in as_list(expect.get("numbers")):
        checks.append(_check(f"number {number}", number_in(ui, number), "en la respuesta mostrada"))

    # --- texto de la respuesta -----------------------------------------------
    answer_any = as_list(expect.get("answer_any"))
    if answer_any:
        found = [a for a in answer_any if contains(ui, a)]
        checks.append(_check("answer_any", bool(found), f"encontradas={found} de {answer_any}"))
    for needle in as_list(expect.get("answer_all")):
        checks.append(_check(f"answer_all «{needle}»", contains(ui, needle), ""))
    for needle in as_list(expect.get("answer_none")):
        checks.append(_check(f"answer_none «{needle}»", not contains(ui, needle), ""))

    # --- palabras clave (respuestas documentales) ----------------------------
    keywords = as_list(expect.get("keywords"))
    if keywords:
        if kind != "rag":
            checks.append(_check("keywords", None, f"respuesta no documental ({kind}): no aplica"))
        else:
            found = [k for k in keywords if contains(ui, k)]
            coverage = len(found) / len(keywords)
            minimum = float(expect.get("min_keyword_coverage", 0.5))
            checks.append(_check(
                "keywords", coverage >= minimum,
                f"cobertura={coverage:.0%} (mín {minimum:.0%}) · faltan={[k for k in keywords if k not in found]}",
            ))

    # --- contrapreguntas -----------------------------------------------------
    labels = [b.get("label") or "" for b in buttons or []]
    option_labels = [b.get("label") or "" for b in buttons or [] if str(b.get("id")) != "__none__"]
    captions = [b.get("caption") or "" for b in buttons or []]
    options_any = as_list(expect.get("options_any"))
    if options_any:
        if kind != "clarification":
            checks.append(_check("options", None, f"sin contrapregunta ({kind}): no aplica"))
        else:
            ok = any(contains(f"{lab} {cap}", o) for lab, cap in zip(labels, captions, strict=False) for o in options_any)
            checks.append(_check("options", ok, f"botones={labels} · aceptables={options_any}"))
    # Cada texto debe estar en alguna opción (etiqueta o descripción): «se
    # ofrecen las de ambos tableros».
    for needle in as_list(expect.get("options_all")):
        if kind != "clarification":
            checks.append(_check(f"options_all «{needle}»", None, f"sin contrapregunta ({kind}): no aplica"))
            continue
        found = any(
            contains(f"{b.get('label') or ''} {b.get('caption') or ''}", needle)
            for b in buttons or [] if str(b.get("id")) != "__none__"
        )
        checks.append(_check(f"options_all «{needle}»", found, f"botones={labels}"))
    if expect.get("min_options") is not None:
        if kind != "clarification":
            checks.append(_check("min_options", None, f"sin contrapregunta ({kind}): no aplica"))
        else:
            checks.append(_check(
                "min_options", len(option_labels) >= int(expect["min_options"]),
                f"{len(option_labels)} opciones (mín {expect['min_options']})",
            ))
    if expect.get("has_none_option") is not None:
        if kind != "clarification":
            checks.append(_check("has_none_option", None, f"sin contrapregunta ({kind}): no aplica"))
        else:
            has_none = any(str(b.get("id")) == "__none__" for b in buttons or [])
            checks.append(_check(
                "has_none_option", has_none == bool(expect["has_none_option"]),
                f"«Ninguna de las anteriores» presente={has_none}",
            ))
    prompt_any = as_list(expect.get("prompt_any"))
    if prompt_any:
        if kind not in ("clarification", "not_found"):
            checks.append(_check("prompt_any", None, f"sin contrapregunta ({kind}): no aplica"))
        else:
            found = [p for p in prompt_any if contains(ui, p)]
            checks.append(_check("prompt_any", bool(found), f"encontradas={found} de {prompt_any}"))

    # --- prohibiciones -------------------------------------------------------
    rules = [r for r in (*DEFAULT_FORBID, *as_list(forbid), *as_list(expect.get("forbid")))
             if r not in as_list(allow) and r not in as_list(expect.get("allow"))]
    rules = list(dict.fromkeys(rules))
    checks += evaluate_forbidden(rules, kind, result, ui, question, missing_hidden)
    return kind, checks


def evaluate_forbidden(rules, kind, result, ui, question, missing_hidden=()):
    checks = []
    text = str(ui or "")
    sim = result.get("_sim") or {}
    for rule in rules:
        if rule == "none_text":
            bad = re.search(r"\bNone\b", text) is not None
            checks.append(_check("forbid none_text", not bad, "la respuesta muestra «None»" if bad else ""))
        elif rule == "exception":
            exc = sim.get("exception")
            checks.append(_check("forbid exception", not exc, exc or ""))
        elif rule == "internal_terms":
            terms = internal_terms(text)
            checks.append(_check("forbid internal_terms", not terms, f"menciona {terms}" if terms else ""))
        elif rule == "empty_answer":
            checks.append(_check("forbid empty_answer", bool(text.strip()), "" if text.strip() else "respuesta vacía"))
        elif rule == "invented_numbers":
            if kind != "rag":
                continue
            evidence = source_texts(result) + [question]
            bad = unsupported_numbers(text, evidence)
            checks.append(_check(
                "forbid invented_numbers", not bad,
                f"cifras que no están en las fuentes: {bad}" if bad else "",
            ))
        elif rule == "english":
            if len(text.split()) < 8:
                continue
            ratio = spanish_ratio(text)
            bad = ratio is not None and ratio < 0.5
            checks.append(_check("forbid english", not bad, f"proporción español={ratio}" if bad else ""))
        elif rule == "total_without_filter":
            if kind != "powerbi" or not missing_hidden:
                continue
            checks.append(_check(
                "forbid total_without_filter", False,
                f"dio un dato sin aplicar ni avisar los filtros {missing_hidden}",
            ))
        elif rule == "numbers":
            # Para fuera de alcance / documental puro: no debe dar cifras.
            nums = [n for n in extract_numbers(text) if n not in extract_numbers(question)]
            checks.append(_check("forbid numbers", not nums, f"cifras={nums}" if nums else ""))
        elif rule == "generic_failure":
            bad = [g for g in GENERIC_FAILURES if g.lower() in text.lower()]
            checks.append(_check("forbid generic_failure", not bad, f"mensaje genérico: {bad}" if bad else ""))
        elif rule == "constant_table":
            # Tabla agrupada con el mismo valor en todas las filas: la columna de agrupación
            # no filtra la tabla de la medida (debe decir que no se puede agrupar así).
            if kind != "powerbi":
                continue
            bad = constant_table(result, ui)
            checks.append(_check("forbid constant_table", not bad,
                                 "la tabla repite el mismo valor en todas las filas" if bad else ""))
        elif rule == "powerbi_answer":
            checks.append(_check("forbid powerbi_answer", kind != "powerbi", f"respondió con Power BI ({kind})"
                                 if kind == "powerbi" else ""))
        else:
            checks.append(_check(f"forbid {rule}", None, "prohibición desconocida (ignorada)"))
    return checks


def turn_passed(checks):
    """Un turno pasa si ninguna comprobación aplicable falla."""
    return all(c["ok"] is not False for c in checks)
