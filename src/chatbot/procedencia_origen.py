"""Visual de origen de una cifra (specs/016-procedencia-dato): en qué visual del tablero la ve el usuario.

    visual_de_origen(result, catalogo) -> candidato | None

1. El visual cuyos filtros aplicó el motor (`query_plan.metric.board_filters_source.visual_id`).
2. Si no, entre las apariciones del indicador (primero las de la página de la respuesta): con agrupación,
   el visual que desglosa por esas columnas; sin ella, el orden del motor (tarjeta, visible, página principal).
3. Con agrupación, si el visual del plan no desglosa y otro del indicador en la MISMA página sí (con los mismos
   filtros de visual), se usa ese: es con el que el usuario compara la tabla de la respuesta.

Un candidato es un dict con `visual_id`, `visual` y `pagina` (del catálogo; {} si no están), `informe_nombre`,
`pagina_nombre`, `pagina_id`, `tipo`, `titulo`, `inferido` y `oculto`.
"""
from __future__ import annotations

import json

from src.catalogo.visuales import clave, fuera_del_lienzo, visual_de
from src.chatbot.procedencia_pasos import rotulo_campo
from src.comun.colecciones import primero
from src.providers.powerbi_links import SEPARADOR

_SIN_CATALOGO = ({}, {}, {})


def metric_de(result: dict) -> dict:
    return (result.get("query_plan") or {}).get("metric") or {}


def del_resultado(result: dict, campo: str, defecto=None):
    """Campo del resultado o, si falta, del plan de consulta."""
    return primero(result.get(campo), (result.get("query_plan") or {}).get(campo), defecto)


def notas_de(result: dict) -> list[str]:
    """Notas del plan de consulta y del resultado."""
    notas = [*del_resultado(result, "notes", []), *(result.get("notes") or [])]
    return [str(n) for n in notas if n]


def filtro_del_tablero_reemplazado(result: dict) -> bool:
    """¿La pregunta reemplazó un filtro del tablero? Entonces la expresión del plan ya no trae ese filtro del
    visual (`filtros_tablero._apply_board_filter_context`) y no reproduce lo que el tablero muestra."""
    from src.chatbot.response_formatter import REPLACED_FILTER_NOTE_PREFIX

    return any(n.startswith(REPLACED_FILTER_NOTE_PREFIX) for n in notas_de(result))


def es_valor_general(result: dict) -> bool:
    """¿La cifra es el «valor general»? Cada visual filtra el indicador distinto, así que la expresión del plan
    no trae los filtros de ningún visual (`filtros_tablero._with_visual_filters`, `board_filters_note`)."""
    if metric_de(result).get("board_filters_note"):
        return True
    return any("valor general" in n.lower() for n in notas_de(result))


def columnas(grupo) -> set:
    return {(clave(g.get("table")), clave(g.get("column"))) for g in grupo or [] if g.get("column")}


def _campos_del_indicador(aparicion: dict, visual: dict) -> list[dict]:
    campos = visual.get("fields") or []
    referencia = aparicion.get("query_ref")
    propios = [c for c in campos if referencia and c.get("query_ref") == referencia]
    return propios or [c for c in campos if c.get("kind") != "column"]


def _titulo(aparicion: dict, visual: dict) -> str | None:
    """Título del visual o, si no tiene, el rótulo con que muestra el indicador."""
    titulo = primero(aparicion.get("visual_title"), visual.get("visual_title"))
    if titulo:
        return str(titulo).strip()
    return primero(*map(rotulo_campo, _campos_del_indicador(aparicion, visual)))


def _candidato(aparicion: dict, modelo, catalogo) -> dict:
    informe, pagina, visual = visual_de(catalogo, modelo, aparicion.get("visual_id")) or _SIN_CATALOGO
    return {
        "visual_id": str(primero(aparicion.get("visual_id"), "")),
        "visual": visual, "pagina": pagina,
        "informe_nombre": primero(aparicion.get("report"), informe.get("report")),
        "pagina_nombre": primero(aparicion.get("page_display_name"), pagina.get("page_display_name")),
        "pagina_id": primero(aparicion.get("page_name"), pagina.get("page_name")),
        "tipo": primero(visual.get("visual_type"), aparicion.get("visual_type")),
        "titulo": _titulo(aparicion, visual),
        "inferido": bool(primero(aparicion.get("inferred"), visual.get("inferred"))),
        # Aparcado fuera del lienzo real de la página = el usuario no lo ve.
        "oculto": bool(visual.get("is_hidden")) or fuera_del_lienzo(visual, pagina),
    }


def candidatos_de(result: dict, catalogo) -> list[dict]:
    """Un candidato por cada visual donde aparece el indicador (sin repetir)."""
    modelo = del_resultado(result, "semantic_model")
    vistos, salida = set(), []
    for aparicion in metric_de(result).get("appearances") or []:
        if not isinstance(aparicion, dict) or aparicion.get("visual_id") in vistos:
            continue
        vistos.add(aparicion.get("visual_id"))
        salida.append(_candidato(aparicion, modelo, catalogo))
    return salida


def _rango(candidato: dict) -> tuple:
    """Mismo orden que el motor: tarjeta, visible, página principal."""
    from src.semantic.resolucion.filtros_tablero import orden_de_visual

    return orden_de_visual(candidato["tipo"], candidato["oculto"], candidato["pagina_nombre"])


def desglosa(candidato: dict, grupo: set) -> bool:
    """¿El visual tiene todas las columnas de la agrupación?"""
    campos = candidato["visual"].get("fields") or []
    return bool(grupo) and grupo <= {(clave(c.get("table")), clave(c.get("column"))) for c in campos}


def _filtros_de_visual(candidato: dict) -> str:
    propios = (candidato["visual"].get("filters") or {}).get("visual") or []
    return json.dumps([(f.get("field"), f.get("condition")) for f in propios], sort_keys=True, default=str)


def _es_hermano(candidato: dict, elegido: dict, grupo: set) -> bool:
    if candidato is elegido or candidato["oculto"]:
        return False
    if clave(candidato["pagina_nombre"]) != clave(elegido["pagina_nombre"]):
        return False
    return desglosa(candidato, grupo) and _filtros_de_visual(candidato) == _filtros_de_visual(elegido)


def _del_plan(fuente: dict, candidatos: list, grupo: set, result: dict, catalogo) -> dict:
    elegido = next((c for c in candidatos if c["visual_id"] == str(fuente["visual_id"])), None)
    if elegido is None:
        aparicion = {"visual_id": fuente["visual_id"], "page_display_name": fuente.get("page"),
                     "report": fuente.get("report"), "visual_type": fuente.get("visual_type")}
        elegido = _candidato(aparicion, del_resultado(result, "semantic_model"), catalogo)
    if not grupo or desglosa(elegido, grupo):
        return elegido
    # La tabla de la respuesta se compara mejor con el visual de la misma página que sí desglosa.
    return next((c for c in candidatos if _es_hermano(c, elegido, grupo)), elegido)


def _entre_apariciones(candidatos: list, grupo: set, pagina: str) -> dict | None:
    if not candidatos:
        return None
    en_pagina = [c for c in candidatos if clave(c["pagina_nombre"]) == clave(pagina)]
    candidatos = en_pagina or candidatos
    con_columnas = [c for c in candidatos if desglosa(c, grupo)]
    if con_columnas:
        return min(con_columnas, key=lambda c: (c["oculto"], c["inferido"]))
    return min(candidatos, key=_rango)


def visual_de_origen(result: dict, catalogo: dict | None = None) -> dict | None:
    """Visual del tablero que muestra la cifra de la respuesta, o None si el indicador no está en uno."""
    candidatos = candidatos_de(result, catalogo)
    grupo = columnas(del_resultado(result, "group_by", []))
    fuente = metric_de(result).get("board_filters_source") or {}
    if fuente.get("visual_id"):
        return _del_plan(fuente, candidatos, grupo, result, catalogo)
    pagina = str(del_resultado(result, "dashboard", "")).split(SEPARADOR.strip())[-1]
    return _entre_apariciones(candidatos, grupo, pagina)
