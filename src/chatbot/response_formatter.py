import re

from src.chatbot.detail_formatter import detail_lead, detail_notes, detail_table
from src.chatbot.formato_numerico import (  # noqa: F401 (API histórica: se importan desde aquí)
    _to_number,
    format_currency_es,
    format_number_es,
    format_percent_es,
    format_value_es,
    is_blank_value,
    is_currency_metric,
    is_percent_metric,
    metric_expression,
    series_fraction,
)
from src.chatbot.resultado_vacio import (  # noqa: F401 (API histórica)
    EMPTY_RESULT_MESSAGE,
    empty_result_sentence,
    empty_scalar_sentence,
    format_empty_result,
)
from src.chatbot.tabla_respuesta import (  # noqa: F401 (API histórica)
    MAX_TABLE_ROWS,
    _plain,
    _polish_table,
    _readable_lower,
    _rows_total,
    group_header,
    measure_cells,
    table_for_false_blank_group,
)
from src.chatbot.variacion import VARIATION_NOTE_PREFIX, labelled_variation_notes, variation_of


class ResponseFormatter:

    MONTHS = {
        1: "enero",
        2: "febrero",
        3: "marzo",
        4: "abril",
        5: "mayo",
        6: "junio",
        7: "julio",
        8: "agosto",
        9: "septiembre",
        10: "octubre",
        11: "noviembre",
        12: "diciembre",
    }


    # ========================================================
    # FORMATEAR NÚMEROS
    # ========================================================

    def _format_number(
        self,
        value
    ):

        if value is None:
            return None

        # Puede venir como string desde .NET
        if isinstance(
            value,
            str
        ):

            try:
                value = float(
                    value
                )

            except ValueError:
                return value


        if isinstance(
            value,
            float
        ):

            if value.is_integer():
                return f"{int(value):,}".replace(
                    ",",
                    "."
                )

            return (
                f"{value:,.2f}"
                .replace(
                    ",",
                    "X"
                )
                .replace(
                    ".",
                    ","
                )
                .replace(
                    "X",
                    "."
                )
            )


        if isinstance(
            value,
            int
        ):

            return (
                f"{value:,}"
                .replace(
                    ",",
                    "."
                )
            )


        return str(
            value
        )


    # ========================================================
    # PERÍODO
    # ========================================================

    def _format_period(
        self,
        result
    ):

        year = result.get(
            "year"
        )

        month = result.get(
            "month"
        )


        if month and year:

            month_name = (
                self.MONTHS.get(
                    month,
                    str(month)
                )
            )

            return (
                f" en {month_name} "
                f"de {year}"
            )


        if year:

            return (
                f" en {year}"
            )


        if month:

            month_name = (
                self.MONTHS.get(
                    month,
                    str(month)
                )
            )

            return (
                f" en {month_name}"
            )


        return ""


    # ========================================================
    # RESPUESTA POWER BI
    # ========================================================

    def _format_powerbi(
        self,
        result
    ):

        value = result.get(
            "value"
        )


        if value is None:

            return (
                "No se encontró un valor "
                "para los filtros solicitados."
            )


        formatted_value = (
            self._format_number(
                value
            )
        )

        dashboard = (
            result.get(
                "dashboard"
            )
            or "el tablero"
        )

        metric_type = (
            result.get(
                "metric_type"
            )
            or "resultado"
        )

        period = (
            self._format_period(
                result
            )
        )


        dashboard_text = (
            str(dashboard)
            .lower()
        )


        if metric_type == "promedio":

            return (
                f"El promedio de "
                f"{dashboard_text}"
                f"{period} fue de "
                f"{formatted_value}."
            )


        if metric_type == "total":

            return (
                f"El total de "
                f"{dashboard_text}"
                f"{period} fue de "
                f"{formatted_value}."
            )


        if metric_type == "porcentaje":

            return (
                f"El porcentaje de "
                f"{dashboard_text}"
                f"{period} fue de "
                f"{formatted_value}%."
            )


        if metric_type == "proyeccion":

            return (
                f"La proyección de "
                f"{dashboard_text}"
                f"{period} fue de "
                f"{formatted_value}."
            )


        return (
            f"El resultado para "
            f"{dashboard_text}"
            f"{period} fue de "
            f"{formatted_value}."
        )


    # ========================================================
    # RESPUESTA RAG
    # ========================================================

    def _format_rag(self, result):
        answer = result.get("answer")
        if not answer:
            return "No encontré información suficiente en la documentación."
        # Limpiar saltos/espacios excesivos
        return re.sub(r"\s+", " ", str(answer)).strip()


    # ========================================================
    # RESPUESTA PRINCIPAL
    # ========================================================

    def format(
        self,
        result
    ):

        status = result.get(
            "status"
        )


        # ----------------------------------------------------
        # ACLARACIÓN
        # ----------------------------------------------------

        if (
            status
            == "needs_clarification"
        ):

            return (
                result.get(
                    "question"
                )
                or
                "Necesito un poco más de "
                "información para responder."
            )


        # ----------------------------------------------------
        # ÉXITO
        # ----------------------------------------------------

        if status == "success":

            route = result.get(
                "route"
            )


            if route == "powerbi":

                return (
                    self._format_powerbi(
                        result
                    )
                )


            if route == "rag":

                return (
                    self._format_rag(
                        result
                    )
                )


        # ----------------------------------------------------
        # ERRORES CONTROLADOS
        # ----------------------------------------------------

        if status == "metric_not_resolved":

            return (
                "No pude identificar con "
                "seguridad la medida de "
                "Power BI que corresponde "
                "a la consulta."
            )


        if status == "filter_not_resolved":

            return (
                "No pude identificar con "
                "seguridad todos los filtros "
                "necesarios para la consulta."
            )


        if status == "dax_rejected":

            return (
                "La consulta analítica no "
                "superó las validaciones "
                "de seguridad."
            )


        if status == "powerbi_error":

            return (
                "No fue posible obtener "
                "el resultado desde Power BI."
            )


        return (
            "No fue posible procesar "
            "la consulta."
        )


# ============================================================
# FORMATO DE RESPUESTAS DE QUERY PLAN (estilo español)
# ============================================================

# Botón «Ninguna de las anteriores» de una contrapregunta de indicadores.
NONE_OF_THE_ABOVE_ID = "__none__"


def format_period_es(item):
    """Periodo de un filtro temporal en español: «enero–marzo 2025», «2026 hasta hoy»."""
    if item.get("label"):
        return str(item["label"])
    months = ResponseFormatter.MONTHS
    month = item.get("month_name") or months.get(item.get("month"))
    return " ".join(str(p) for p in (month, item.get("year")) if p)


def format_filters_line(filters):
    """'Filtros: SERVICIO = ANTIFLUIDOS · enero 2026' o '' si no hay filtros.

    Los filtros temporales muestran el periodo realmente aplicado una sola vez
    («enero–marzo 2025»), aunque se apliquen con varias columnas (AÑO y MES).
    """
    parts = []
    seen = set()
    for item in filters or []:
        kind = item.get("type")
        if kind == "date_range" or (item.get("temporal") and item.get("label")):
            period = format_period_es(item)
            if period and period not in seen:
                seen.add(period)
                parts.append(period)
        elif item.get("values") and item.get("value") in (None, ""):
            name = item.get("concept") or item.get("column") or "Filtro"
            text = f"{str(name).upper()} {'≠' if item.get('negated') else '='} {', '.join(str(v) for v in item['values'])}"
            if text not in seen:
                seen.add(text)
                parts.append(text)
        elif item.get("value") not in (None, ""):
            name = item.get("concept") or item.get("column") or "Filtro"
            text = f"{str(name).upper()} {'≠' if item.get('negated') else '='} {item.get('value')}"
            if text not in seen:
                seen.add(text)
                parts.append(text)
    return "Filtros: " + " · ".join(parts) if parts else ""


def format_unapplied_line(terms):
    terms = [str(t) for t in (terms or []) if t]
    return "No pude aplicar: " + ", ".join(terms) if terms else ""


# ------------------------------------------------------------------
# Redacción de respuestas numéricas (determinista, sin LLM)
# ------------------------------------------------------------------

_MONTH_NAMES_RE = "|".join(ResponseFormatter.MONTHS.values())
_MONTH_YEAR_RE = re.compile(r"\b(" + _MONTH_NAMES_RE + r") (\d{4})\b")
# Cifras de una celda/medida que se suman para el total de la tabla.
_ADDITIVE_RE = re.compile(r"\b(?:SUM|SUMX|COUNT|COUNTA|COUNTX|COUNTAX|COUNTROWS)\s*\(", re.IGNORECASE)
_NON_ADDITIVE_EXPR_RE = re.compile(
    r"\b(?:AVERAGE|AVERAGEX|AVERAGEA|DIVIDE|MEDIAN|MEDIANX|MIN|MINX|MAX|MAXX|PERCENTILE\w*)\s*\(|/",
    re.IGNORECASE,
)
_NON_ADDITIVE_LABEL_RE = re.compile(
    r"promedio|porcentaje|%|tasa|[ií]ndice|raz[oó]n|proporci|media|giro|estancia|"
    r"oportunidad|tiempo|d[ií]as? de|variaci[oó]n|crecimiento|proyecci",
    re.IGNORECASE,
)
# «CANTIDAD DE PACIENTES» -> «pacientes» (frase «hay 36 pacientes»).
_COUNT_LABEL_RE = re.compile(
    r"^(?:cantidad|n[uú]mero|total|nro\.?|n°|no\.)\s+(?:de\s+)?(?P<noun>[a-záéíóúñü ]+)$",
    re.IGNORECASE,
)


def period_phrase_es(label):
    """Periodo para la frase inicial: «octubre 2026 hasta hoy» -> «en lo que va
    de octubre de 2026»; «enero–marzo 2025» -> «de enero a marzo de 2025»;
    «septiembre 2026 (mes pasado)» -> «en septiembre de 2026 (mes pasado)»."""
    text = _plain(label)
    if not text:
        return ""
    suffix = ""
    match = re.match(r"^(.*?)\s*(\([^()]*\))$", text)
    if match and match.group(1):
        text, suffix = match.group(1), " " + match.group(2)
    text = _MONTH_YEAR_RE.sub(r"\1 de \2", text)
    if text.startswith("desde "):
        return text + suffix
    if text.endswith(" hasta hoy"):
        return f"en lo que va de {text[:-len(' hasta hoy')]}{suffix}"
    if "–" in text:
        first, _, second = text.partition("–")
        if re.fullmatch(r"\d{4}", first) and re.fullmatch(r"\d{4}", second):
            return f"de {first} a {second}{suffix}"
        if first[:1].isdigit() and second[:1].isdigit():
            return f"del {first} al {second}{suffix}"
        if first[:1].isdigit() or not second:
            return f"en {text}{suffix}"
        return f"de {first} a {second}{suffix}"
    if text[:1].isdigit() and " de " in text:
        return f"el {text}{suffix}"
    if text.startswith("semana "):
        return f"la {text}{suffix}"
    return f"en {text}{suffix}"


def _is_temporal_filter(item):
    return (
        item.get("type") in ("date_range", "temporal_set")
        or bool(item.get("temporal"))
        or str(item.get("source") or "") == "query_plan_temporal"
    )


def _period_of(filters, plan):
    for item in filters or []:
        if _is_temporal_filter(item):
            label = format_period_es(item) if item.get("type") != "temporal_set" else item.get("label")
            if label:
                return label
    period = plan.get("period") or {}
    return period.get("label") or ""


def _period_is_past(plan):
    """True si el periodo de la consulta ya terminó (para «hubo»)."""
    period = plan.get("period") or {}
    end, today = period.get("end"), period.get("today")
    if not end or not today:
        return False
    return str(end) <= str(today)


def _categorical_phrases(filters):
    """[«servicio URGENCIAS», «aseguradora SURA o NUEVA EPS»]."""
    phrases = []
    for item in filters or []:
        if _is_temporal_filter(item):
            continue
        values = item.get("values") if item.get("value") in (None, "") else [item.get("value")]
        values = [_plain(value) for value in values or [] if not is_blank_value(value)]
        if not values:
            continue
        joined = values[0] if len(values) == 1 else ", ".join(values[:-1]) + " o " + values[-1]
        concept = _plain(item.get("concept"))
        phrase = f"{concept.lower()} {joined}" if concept else joined
        phrases.append(f"sin contar {phrase}" if item.get("negated") else phrase)
    return list(dict.fromkeys(phrases))


def _scope_text(period, categories):
    """«en enero de 2026, con servicio URGENCIAS» (cualquiera puede faltar)."""
    parts = []
    if period:
        parts.append(period_phrase_es(period))
    positive = [item for item in categories or [] if not item.startswith("sin contar ")]
    if positive:
        parts.append("con " + " y ".join(positive))
    parts.extend(item for item in categories or [] if item.startswith("sin contar "))
    return ", ".join(parts)


def _capitalize(text):
    return text[:1].upper() + text[1:] if text else text


def _measure_kind(result, plan):
    """additive | distinct | other: ¿tiene sentido sumar las filas?"""
    metric = plan.get("metric") or {}
    label = str(result.get("metric") or metric.get("label") or "")
    fmt = result.get("metric_format") or metric.get("format_string") or metric.get("format")
    if is_percent_metric(label, fmt) or _NON_ADDITIVE_LABEL_RE.search(label):
        return "other"
    expression = str(metric.get("dax_expression") or metric.get("expression") or "")
    if re.search(r"\bDISTINCTCOUNT(?:NOBLANK)?\s*\(", expression, re.IGNORECASE):
        return "distinct"
    if _NON_ADDITIVE_EXPR_RE.search(expression):
        return "other"
    if _ADDITIVE_RE.search(expression):
        return "additive"
    return "other"


def _ranking_text(plan):
    ranking = plan.get("ranking") or {}
    if not ranking:
        return ""
    order = "de menor a mayor" if ranking.get("direction") == "asc" else "de mayor a menor"
    limit = ranking.get("limit")
    return f" ({'los primeros ' + str(limit) + ', ' if limit else ''}{order})"


BOARD_FILTERS_NOTE_PREFIX = "Filtros del tablero aplicados"
REPLACED_FILTER_NOTE_PREFIX = "Filtro del tablero reemplazado por el de la pregunta:"
# «"hoy": se muestra el estado actual de TRIAGES_DIA (el tablero no usa...)»
_CURRENT_STATE_NOTE_RE = re.compile(r"^«(?P<phrase>[^»]+)»: se muestra el estado actual de .+\)\.$")


def metric_unit_of(result, plan=None):
    """Unidad del indicador de la respuesta («minutos», «días», «camas») o
    None. La da el resultado/medida (`metric_unit`/`unit`) o el diccionario
    del tablero; sin evidencia no se pone ninguna. Nunca para porcentajes ni
    dinero (su formato ya lo dice)."""
    plan = plan if plan is not None else (result.get("query_plan") or {})
    metric = plan.get("metric") or {}
    label = result.get("metric") or metric.get("label")
    fmt = result.get("metric_format") or metric.get("format_string") or metric.get("format")
    if is_percent_metric(label, fmt) or is_currency_metric(fmt):
        return None
    unit = result.get("metric_unit") or metric.get("unit")
    if not unit and metric:
        try:
            from src.chatbot.business_terms import metric_unit

            unit = metric_unit(metric)
        except Exception:
            unit = None
    unit = str(unit or "").strip()
    if not unit or unit.lower() in ("number", "percent", "%"):
        return None
    return unit


def value_and_unit(value, unit, label=None, fmt=None, fraction=None):
    """(cifra, unidad concordada) para mostrar: tiempos con un decimal
    («10,5», «minutos»), «1» y «día» en singular. Sin unidad: (formato de
    siempre, None). La cifra es None si el valor está vacío."""
    text = format_value_es(value, label, fmt, fraction=fraction)
    number = _to_number(value)
    if text is None or not unit or number is None:
        return text, None
    from src.chatbot.business_terms import TIME_UNITS, fold, unit_word

    if fold(unit) in TIME_UNITS:
        number = round(number, 1)
        text = format_number_es(number, max_decimals=1)
    return text, unit_word(unit, number)


def _unit_redundant(unit, label):
    """La unidad de conteo ya está en el nombre («CAMAS DISPONIBLES»: 41).
    Los tiempos siempre se dicen («DÍAS PROMEDIO...: 1 día»)."""
    from src.chatbot.business_terms import TIME_UNITS, fold
    from src.semantic.request_phrases import singular

    folded = fold(unit)
    single = fold(singular(folded) or folded)
    if not folded or folded in TIME_UNITS or f"{single}s" in TIME_UNITS:
        return False
    words = fold(label).split()
    return folded in words or single in words


def business_notes(notes, plan):
    """Notas del plan en lenguaje de negocio: la nota técnica de filtros del
    tablero («HSUNOMBRE no es (en blanco), ...») pasa a una frase corta; el
    detalle completo queda en el razonamiento («Filtros del tablero
    aplicados») y en `plan["metric"]["visual_filters"]`."""
    metric = (plan or {}).get("metric") or {}
    result = []
    for note in notes:
        text = note
        try:
            if note.startswith(BOARD_FILTERS_NOTE_PREFIX):
                from src.chatbot.business_terms import board_filters_sentence

                text = board_filters_sentence(metric) or note
            elif note.startswith(REPLACED_FILTER_NOTE_PREFIX):
                from src.chatbot.business_terms import replaced_filter_sentence

                columns = [c.strip() for c in note[len(REPLACED_FILTER_NOTE_PREFIX):].strip().rstrip(".").split(",")]
                text = replaced_filter_sentence(metric, [c for c in columns if c]) or note
            elif _CURRENT_STATE_NOTE_RE.match(note):
                # El nombre de la tabla no le dice nada al usuario.
                phrase = _CURRENT_STATE_NOTE_RE.match(note).group("phrase")
                text = f"«{phrase}»: es la cifra actual que muestra el tablero."
        except Exception:
            text = note
        if text and text not in result:
            result.append(text)
    return result


def _lead_scalar(label, value_text, scope, past, unit=None):
    """Frase inicial de un valor único. `unit` («minutos») va junto a la
    cifra salvo que la frase ya nombre lo contado («Hay **41** camas»)."""
    match = _COUNT_LABEL_RE.match(_plain(label)) if label else None
    # Un monto («$ 4.952.786.591») no se cuenta: «TOTAL FACTURACION: $ ...»,
    # no «Hay 4.952.786.591 facturacion».
    if match and not value_text.endswith("%") and not value_text.startswith("$"):
        noun = match.group("noun").strip().lower()
        verb = "hubo" if past else "hay"
        sentence = f"{scope}, {verb}" if scope else verb
        return _capitalize(f"{sentence} **{value_text}** {noun}.")
    if unit and not _unit_redundant(unit, label):
        value_text = f"{value_text} {unit}"
    if label:
        return f"**{label}** {scope}: **{value_text}**" if scope else f"**{label}**: **{value_text}**"
    return f"{_capitalize(scope)}: **{value_text}**" if scope else f"**{value_text}**"


def _table_lines(result, plan, scope, notes):
    """Líneas de una respuesta de tabla: la comparación (si la hay), la
    frase inicial y la tabla con su total; añade a `notes` la nota de suma
    distinta del total."""
    lines = []
    group_by = result.get("group_by") or plan.get("group_by") or []
    label = result.get("metric") or (plan.get("metric") or {}).get("label") or "Resultado"
    headers = [group_header(group) for group in group_by]
    groups_text = " y ".join(_readable_lower(header) for header in headers)
    subject = f"**{label}**" + (f" por {groups_text}" if groups_text else "")
    subject += _ranking_text(plan)
    lead = f"{_capitalize(scope)}, {subject}:" if scope else f"{subject}:"
    if result.get("comparison_text"):
        # Comparación de periodos: primero la respuesta («subió 12 % de A a B»), luego la tabla.
        lines.append(str(result["comparison_text"]))
    lines.append(lead)

    total_text = None
    total_note = None
    rows = result.get("rows") or []
    limited = bool((plan.get("ranking") or {}).get("limit"))
    if not result.get("composite") and not limited and not plan.get("comparison"):
        kind = _measure_kind(result, plan)
        total = _rows_total(rows) if kind in ("additive", "distinct") else None
        if total is not None:
            formatted = format_value_es(total, label, result.get("metric_format")) or format_number_es(total)
            if kind == "additive":
                total_text = formatted
            elif not any("suman" in note for note in notes):
                total_note = (
                    f"Las filas suman {formatted}; la suma puede diferir del total porque un "
                    "mismo registro puede contarse en más de un grupo."
                )
    total = result.get("total_rows") or len(rows)
    total_label = "**Total (todas las filas)**" if total > MAX_TABLE_ROWS else "**Total**"
    cells = measure_cells(result, plan)
    lines.append(_polish_table(result["answer"], group_by, total_text, total_label, cells))
    if total > MAX_TABLE_ROWS and "Mostrando" not in result["answer"]:
        lines.append(f"Mostrando {MAX_TABLE_ROWS} de {total} filas.")
    if total_note:
        notes.append(total_note)
    return lines


def format_query_plan_answer(result, followup=None):
    """Texto de una respuesta de Query Plan (escalar, multi-medida o tabla).

    Determinista (sin LLM): todas las cifras salen de `result`. Empieza con
    una frase que dice qué es el dato y su alcance (periodo y filtros), sigue
    el valor o la tabla y cierra con las líneas compactas de filtros, lo que
    no se pudo aplicar y las notas. `followup` (o `result["followup_of"]`):
    la consulta es un seguimiento de la anterior; la frase inicial nombra lo
    que cambia (el periodo) y no repite los filtros heredados, que siguen en
    la línea «Filtros:».
    """
    plan = result.get("query_plan") or {}
    result = table_for_false_blank_group(result, plan)
    filters = result.get("filters") or plan.get("filters") or []
    unapplied = result.get("unapplied_terms") or plan.get("unapplied_terms") or []
    notes = business_notes([str(note) for note in (plan.get("notes") or []) if note], plan)
    if any(note.startswith(VARIATION_NOTE_PREFIX) for note in notes):  # rotulada con periodos y unidad
        sentence = variation_of(result, plan, _period_of, _is_temporal_filter, metric_unit_of)
        notes = labelled_variation_notes(notes, sentence)
    followup = followup if followup is not None else (result.get("followup_of") or plan.get("followup_of"))

    period = _period_of(filters, plan)
    categories = [] if followup else _categorical_phrases(filters)
    scope = _scope_text(period, categories)
    past = _period_is_past(plan)
    lines = []

    if result.get("result_type") == "table" and result.get("answer"):
        lines.extend(_table_lines(result, plan, scope, notes))
    else:
        all_measures = [m for m in (result.get("measures") or []) if isinstance(m, dict)]
        measures = [m for m in all_measures if not is_blank_value(m.get("value"))]
        if measures:
            if scope:
                lines.append(_capitalize(scope) + ":")
            # Una medida vacía se declara («sin datos») en vez de omitirse: si
            # no, la respuesta parece completa aunque falte una parte.
            measure_lines = []
            for measure in all_measures:
                label = measure.get("label") or "Valor"
                if is_blank_value(measure.get("value")):
                    measure_lines.append(f"- **{label}**: sin datos para esos filtros")
                    continue
                text = format_value_es(
                    measure.get("value"), measure.get("label"),
                    measure.get("format"), measure.get("unit"),
                )
                measure_lines.append(f"- **{label}**: {text}")
            lines.append("\n".join(measure_lines))
        elif result.get("answer") and not result.get("measures"):
            lines.append(str(result["answer"]))
        else:
            # La escala de un porcentaje la da la medida, no el valor suelto.
            fraction = series_fraction(
                [result.get("value")], result.get("metric"), result.get("metric_format"),
                expression=metric_expression(plan.get("metric")),
            )
            text, unit = value_and_unit(
                result.get("value"), metric_unit_of(result, plan), result.get("metric"),
                result.get("metric_format"), fraction,
            )
            if text is None:
                # Sin datos: cero, incalculable o qué indicador y periodo no tienen datos.
                lines.append(empty_scalar_sentence(result, scope))
            else:
                # «Total + listado»: «**6 camas disponibles** en ...» y la tabla.
                lead = detail_lead(result, text, period_phrase_es(period)) if result.get("detail") else None
                lines.append(lead or _lead_scalar(result.get("metric"), text, scope, past, unit))
                if result.get("detail"):
                    table = detail_table(result["detail"])
                    if table:
                        lines.append(table)
                    notes.extend(detail_notes(result))

    footer = [part for part in (format_filters_line(filters), format_unapplied_line(unapplied)) if part]
    if footer:
        lines.append(". ".join(footer) + ".")
    if notes:
        lines.append(" ".join(notes))
    return "\n\n".join(lines)


def clarification_prompt(result):
    """Texto de la contrapregunta. Con botones, solo la pregunta: cada opción
    ya se ve en su botón con su descripción corta (sin lista repetida)."""
    question = result.get("question") or "Necesito una aclaración para continuar."
    if clarification_buttons(result):
        return result.get("prompt") or question
    return question


def clarification_buttons(result):
    """Modelo de botones de una contrapregunta: [{id, label, caption}] (vacío si no aplica).

    `caption` es la descripción corta que se muestra bajo el botón. Si la
    contrapregunta lo permite, el último botón es «Ninguna de las anteriores».
    """
    if result.get("status") != "needs_clarification":
        return []
    buttons = []
    seen = set()
    for option in result.get("clarification_options") or []:
        if not isinstance(option, dict) or option.get("id") in (None, ""):
            continue
        if str(option["id"]) in seen:
            continue
        seen.add(str(option["id"]))
        label = str(option.get("label") or option["id"]).strip()
        caption = option.get("summary")
        if caption is None:
            caption = option.get("description")
        caption = " ".join(str(caption or "").split())
        if caption.casefold() in label.casefold():
            caption = ""
        buttons.append({
            "id": option["id"],
            "label": label,
            "caption": caption[:240] or None,
        })
    none_option = result.get("none_option")
    if buttons and isinstance(none_option, dict) and none_option.get("id"):
        buttons.append({
            "id": none_option["id"],
            "label": str(none_option.get("label") or "Ninguna de las anteriores"),
            "caption": none_option.get("caption") or None,
        })
    return buttons
