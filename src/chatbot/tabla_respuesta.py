"""
Tabla markdown de una respuesta agrupada (determinista, sin LLM).

Cabeceras legibles, celdas sin relleno, etiquetas vacías como «(sin
especialidad)», fila de total y la columna de la medida escrita con una sola
escala para todas sus filas (`formato_numerico.format_series_es`): un
porcentaje no cambia de escala de una fila a otra y un valor que el tablero no
puede calcular (nan / inf) se muestra como «sin dato».

`src.chatbot.response_formatter` reexporta `group_header` (API histórica).
"""
import re

from src.chatbot.formato_numerico import (
    SIN_DATO,
    _to_number,
    format_series_es,
    is_blank_value,
    is_non_finite,
    metric_expression,
)
from src.comun.texto import sin_tildes

MAX_TABLE_ROWS = 50
_READABLE_RE = re.compile(r"^[A-Za-zÁÉÍÓÚÑÜáéíóúñü ]{3,30}$")
_CELL_SPLIT_RE = re.compile(r"(?<!\\)\|")


def _plain(text):
    return " ".join(str(text or "").split())


def _norm_label(text):
    return sin_tildes(_plain(text).lower())


def group_header(group):
    """Cabecera de una columna de agrupación.

    `label` es el primer alias de la columna (la etiqueta que le da un
    visual). Si el alias es el nombre de la columna más un calificativo de
    otro visual («ESPECIALIDAD CIRUGÍA» para la columna ESPECIALIDAD), se usa
    el nombre de la columna, que es lo que realmente se agrupa; si el nombre
    es técnico («HSUNOMBRE») se conserva el alias («SERVICIO»).
    """
    label = _plain(group.get("label"))
    column = _plain(group.get("column"))
    if label and column and _READABLE_RE.match(column):
        if _norm_label(label).startswith(_norm_label(column) + " "):
            return column
    return label or column or "Grupo"


def _readable_lower(text):
    return text.lower() if _READABLE_RE.match(text or "") else text


def _blank_group_label(header):
    return f"(sin {header.lower()})" if _READABLE_RE.match(header or "") else "(sin dato)"


def _row_metric_value(row):
    for key, value in (row or {}).items():
        if "__value" in str(key).lower():
            return value
    values = list((row or {}).values())
    return values[-1] if values else None


def _has_measure(row):
    return isinstance(row, dict) and any("__value" in str(key).lower() for key in row)


def _rows_total(rows):
    """Suma de la medida en las filas, o None si algún valor no es numérico
    (las filas en blanco o sin dato no cuentan)."""
    total = 0
    counted = 0
    for row in rows or []:
        value = _row_metric_value(row)
        if is_blank_value(value):
            continue
        number = _to_number(value)
        if number is None:
            return None
        total += number
        counted += 1
    return total if counted > 1 else None


def _split_cells(line):
    inner = line.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|") and not inner.endswith("\\|"):
        inner = inner[:-1]
    return [cell.strip() for cell in _CELL_SPLIT_RE.split(inner)]


def _join_cells(cells):
    return "| " + " | ".join(cells) + " |"


def _escape(value):
    return "" if value is None else str(value).replace("|", "\\|")


def _simple_rows(result, plan):
    """Filas de una tabla «grupos + una medida» (None si no lo es)."""
    if result.get("composite") or plan.get("comparison"):
        return None
    rows = (result.get("rows") or [])[:MAX_TABLE_ROWS]
    if not (result.get("group_by") or plan.get("group_by")):
        return None
    return rows if rows and all(_has_measure(row) for row in rows) else None


def measure_cells(result, plan):
    """Columna de la medida de una tabla simple, ya escrita y con una sola
    escala (None si la tabla no es «grupos + una medida»)."""
    rows = _simple_rows(result, plan)
    if rows is None:
        return None
    metric = plan.get("metric") or {}
    fmt = result.get("metric_format") or metric.get("format_string") or metric.get("format")
    texts = format_series_es(
        [_row_metric_value(row) for row in rows], result.get("metric") or metric.get("label"), fmt,
        expression=metric_expression(metric),
    )
    return [SIN_DATO if text is None else text for text in texts]


def group_cell(row, group):
    """Valor de la columna de agrupación `group` en una fila del resultado
    (la clave que contiene el nombre de la columna y no es la medida)."""
    column = str(group.get("column") or "").lower()
    for key, value in (row or {}).items():
        key_norm = str(key).lower()
        if column and column in key_norm and "__value" not in key_norm:
            return value
    return None


def grouped_table(rows, group_by, label, cells):
    """Tabla markdown «grupos + medida» a partir de las filas del resultado."""
    groups = group_by or []
    headers = [group.get("label") or group.get("column") for group in groups] + [label or "Resultado"]
    lines = [_join_cells([_escape(h) for h in headers]), _join_cells(["---"] * len(headers))]
    for row, cell in zip(rows[:MAX_TABLE_ROWS], cells, strict=False):
        lines.append(_join_cells([_escape(group_cell(row, group)) for group in groups] + [cell]))
    return "\n".join(lines)


def table_for_false_blank_group(result, plan):
    """El motor responde «la columna está casi toda en blanco» cuando el grupo
    en blanco pesa la mayor parte del total; si una fila trae nan / inf ese
    peso no se puede calcular (sale nan) y el aviso es falso: se devuelve el
    resultado como la tabla que es, con «sin dato» en esas filas."""
    blank = result.get("blank_group")
    if result.get("result_type") != "message" or not isinstance(blank, dict):
        return result
    if not is_non_finite(blank.get("share")) and not is_non_finite(blank.get("total")):
        return result
    cells = measure_cells(result, plan)
    if cells is None:
        return result
    metric = plan.get("metric") or {}
    groups = result.get("group_by") or plan.get("group_by")
    answer = grouped_table(result["rows"], groups, result.get("metric") or metric.get("label"), cells)
    return {**result, "result_type": "table", "answer": answer}


def _data_rows(lines):
    return max(sum(1 for line in lines if line.lstrip().startswith("|")) - 2, 0)


def _polish_header(row, group_by, headers):
    for position, group in enumerate(group_by or []):
        if position < len(row) and row[position] == _plain(group.get("label") or group.get("column")):
            row[position] = headers[position]
    return row


def _polish_data_row(row, headers, cell):
    """Fila de datos: grupos vacíos con su etiqueta, la medida con la escala
    de la columna (`cell`) y «sin dato» donde el tablero no pudo calcular."""
    for position in range(min(len(headers), len(row) - 1)):
        if not row[position] or is_blank_value(row[position]):
            row[position] = _blank_group_label(headers[position])
    if cell is not None:
        row[-1] = cell
    return row[:len(headers)] + [SIN_DATO if is_non_finite(value) else value for value in row[len(headers):]]


def _polish_table(answer, group_by, total_text=None, total_label="**Total**", cells=None):
    """Tabla markdown con cabeceras legibles, celdas sin espacios de relleno,
    etiquetas vacías como «(sin especialidad)» y, si se pide, fila de total.
    `cells` (de `measure_cells`) reemplaza la columna de la medida cuando
    trae una celda por fila."""
    lines = str(answer or "").splitlines()
    headers = [group_header(group) for group in group_by or []]
    if cells is not None and len(cells) != _data_rows(lines):
        cells = None
    out = []
    table = []  # posiciones en `out` de las líneas de la tabla
    width = 0
    for line in lines:
        if not line.lstrip().startswith("|"):
            out.append(line.rstrip())
            continue
        row = _split_cells(line)
        if not table:
            row = _polish_header(row, group_by, headers)
            width = len(row)
        elif len(table) > 1:
            row = _polish_data_row(row, headers, cells[len(table) - 2] if cells is not None else None)
        table.append(len(out))
        out.append(_join_cells(row))
    if total_text and len(table) > 2 and width >= 2:
        total_cells = [total_label] + [""] * (width - 2) + [f"**{total_text}**"]
        out.insert(table[-1] + 1, _join_cells(total_cells))
    return "\n".join(out).strip("\n")
