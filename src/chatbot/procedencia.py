"""«¿De dónde sale este dato?»: procedencia verificable de una respuesta (specs/016-procedencia-dato).

    procedencia_para_resultado(result, catalogo=None, enlaces=None) -> dict | None

Función pura del `result` del motor y de los catálogos (visuales y enlaces), calculada a posteriori:
tablero › página › visual de origen, filtros (los que pidió el usuario y los que el tablero ya trae), pasos
para comprobar la cifra, minimapa de la página y el enlace «Abrir en Power BI» (misma página del visual).
None en conversación, contrapregunta, fuera de alcance y errores.

Nunca salen rutas de archivo, DAX ni nombres técnicos `Tabla[Columna]`. Los textos están en
`procedencia_pasos`, el minimapa en `procedencia_minimapa` y los filtros en `procedencia_filtros`.
"""
from __future__ import annotations

import json
from pathlib import PurePath

from src.catalogo.visuales import caja_de, cargar_catalogo, tamano_pagina, visual_de
from src.chatbot import procedencia_pasos as textos
from src.chatbot.procedencia_filtros import clave, filtros_del_tablero, filtros_pedidos, humano
from src.chatbot.procedencia_minimapa import minimapa
from src.providers.powerbi_links import SEPARADOR, enlace_para_resultado

MAX_APARICIONES = 5
MAX_DOCUMENTOS = 6
NOTA_DOCUMENTAL = "La respuesta se redactó con la documentación del tablero, no con una consulta a Power BI."
_ORIGEN_MEDIDA = {"explicit_measure": "Medida del tablero", "visual_aggregation": "Cálculo del visual"}


# ---------------- visual de origen ----------------

def _columnas(grupo) -> set:
    return {(clave(g.get("table")), clave(g.get("column"))) for g in grupo or [] if g.get("column")}


def _titulo(aparicion: dict, visual: dict | None) -> str | None:
    titulo = aparicion.get("visual_title") or (visual or {}).get("visual_title")
    if titulo:
        return str(titulo).strip()
    # Sin título: el rótulo con que el visual muestra el indicador.
    campos = (visual or {}).get("fields") or []
    propio = [c for c in campos if aparicion.get("query_ref") and c.get("query_ref") == aparicion["query_ref"]]
    for campo in propio or [c for c in campos if c.get("kind") != "column"]:
        rotulo = str(campo.get("display_name") or campo.get("native_query_ref") or "").strip()
        if rotulo:
            return rotulo
    return None


def _candidato(aparicion: dict, modelo, catalogo) -> dict:
    informe, pagina, visual = visual_de(catalogo, modelo, aparicion.get("visual_id")) or (None, None, None)
    return {
        "visual_id": str(aparicion.get("visual_id") or ""),
        "visual": visual, "pagina": pagina,
        "informe_nombre": aparicion.get("report") or (informe or {}).get("report"),
        "pagina_nombre": aparicion.get("page_display_name") or (pagina or {}).get("page_display_name"),
        "pagina_id": aparicion.get("page_name") or (pagina or {}).get("page_name"),
        "tipo": (visual or {}).get("visual_type") or aparicion.get("visual_type"),
        "titulo": _titulo(aparicion, visual),
        "inferido": bool(aparicion.get("inferred") or (visual or {}).get("inferred")),
        "oculto": bool((visual or {}).get("is_hidden")),
    }


def _candidatos(metric: dict, modelo, catalogo) -> list[dict]:
    vistos, salida = set(), []
    for aparicion in metric.get("appearances") or []:
        if isinstance(aparicion, dict) and aparicion.get("visual_id") not in vistos:
            vistos.add(aparicion.get("visual_id"))
            salida.append(_candidato(aparicion, modelo, catalogo))
    return salida


def _rango(candidato: dict) -> tuple:
    """Mismo orden que el motor (`FiltrosTableroMixin._visual_rank`): tarjeta, visible, página principal."""
    from src.semantic.resolucion.filtros_tablero import FiltrosTableroMixin as Motor

    tipo = clave(candidato.get("tipo")).replace(" ", "")
    return (Motor._CANONICAL_VISUAL_RANK.get(tipo, 3), 1 if candidato["oculto"] else 0,
            0 if Motor._PRINCIPAL_PAGE_RE.search(clave(candidato.get("pagina_nombre"))) else 1)


def _desglosa(candidato: dict, grupo: set) -> bool:
    campos = (candidato.get("visual") or {}).get("fields") or []
    return bool(grupo) and grupo <= {(clave(c.get("table")), clave(c.get("column"))) for c in campos}


def _filtros_de_visual(candidato: dict) -> str:
    propios = ((candidato.get("visual") or {}).get("filters") or {}).get("visual") or []
    return json.dumps([(f.get("field"), f.get("condition")) for f in propios], sort_keys=True, default=str)


def _del_plan(fuente: dict, candidatos: list, grupo: set, modelo, catalogo) -> dict:
    elegido = next((c for c in candidatos if c["visual_id"] == str(fuente["visual_id"])), None)
    if elegido is None:
        elegido = _candidato({"visual_id": fuente["visual_id"], "page_display_name": fuente.get("page"),
                              "report": fuente.get("report"), "visual_type": fuente.get("visual_type")},
                             modelo, catalogo)
    if grupo and not _desglosa(elegido, grupo):
        # La tabla de la respuesta se compara mejor con el visual de la misma página que sí desglosa.
        hermanos = [c for c in candidatos if c is not elegido and not c["oculto"] and _desglosa(c, grupo)
                    and clave(c["pagina_nombre"]) == clave(elegido["pagina_nombre"])
                    and _filtros_de_visual(c) == _filtros_de_visual(elegido)]
        if hermanos:
            return hermanos[0]
    return elegido


def visual_de_origen(result: dict, catalogo: dict | None = None) -> dict | None:
    """Visual del tablero que muestra la cifra de la respuesta, o None si el indicador no está en uno."""
    plan = result.get("query_plan") or {}
    metric = plan.get("metric") or {}
    modelo = result.get("semantic_model") or plan.get("semantic_model")
    candidatos = _candidatos(metric, modelo, catalogo)
    grupo = _columnas(result.get("group_by") or plan.get("group_by"))
    fuente = metric.get("board_filters_source") or {}
    if fuente.get("visual_id"):
        return _del_plan(fuente, candidatos, grupo, modelo, catalogo)
    if not candidatos:
        return None
    pagina = str(result.get("dashboard") or plan.get("dashboard") or "").split(SEPARADOR.strip())[-1]
    candidatos = [c for c in candidatos if clave(c["pagina_nombre"]) == clave(pagina)] or candidatos
    if grupo:
        con_columnas = [c for c in candidatos if _desglosa(c, grupo)]
        if con_columnas:
            return min(con_columnas, key=lambda c: (c["oculto"], c["inferido"]))
    return min(candidatos, key=_rango)


# ---------------- nivel de correspondencia ----------------

def _notas(result: dict, plan: dict) -> list[str]:
    return [str(n) for n in [*(plan.get("notes") or []), *(result.get("notes") or [])] if n]


def _razones_calculada(result, plan, origen, filtros):
    from src.chatbot.response_formatter import REPLACED_FILTER_NOTE_PREFIX as reemplazo

    yield origen is None, "sin_visual", ""
    yield bool(plan.get("comparison") or result.get("comparison_text")), "comparacion", ""
    yield bool(plan.get("ranking")), "ranking", ""
    yield any(f.get("_rango") for f in filtros), "rango_fechas", ""
    sin_clic = [f["etiqueta"].lower() for f in filtros if f["como_aplicarlo"] == "no_disponible"]
    yield bool(sin_clic), "filtro_sin_segmentador", ", ".join(sin_clic)
    yield any(n.startswith(reemplazo) for n in _notas(result, plan)), "filtro_reemplazado", ""


def _razones_aproximada(result, plan, origen, agrupacion, desglosa):
    metric = plan.get("metric") or {}
    yield bool(agrupacion) and not desglosa, "agrupacion", ", ".join(a.lower() for a in agrupacion)
    general = metric.get("board_filters_note") or any("valor general" in n.lower() for n in _notas(result, plan))
    yield bool(general), "valor_general", ""
    pendientes = [str(t) for t in result.get("unapplied_terms") or plan.get("unapplied_terms") or [] if t]
    yield bool(pendientes), "sin_aplicar", ", ".join(pendientes)
    yield origen["inferido"], "inferido", ""
    yield origen["oculto"], "oculto", ""
    en_grafico = bool(origen.get("tipo")) and not textos.muestra_solo_la_cifra(origen["tipo"])
    yield not agrupacion and en_grafico, "escalar_en_grafico", ""


def nivel_de_correspondencia(result, origen, filtros, agrupacion, desglosa) -> tuple[str, str | None]:
    """(nivel, motivo): qué tan reproducible es la cifra con clics en el tablero."""
    plan = result.get("query_plan") or {}
    for cumple, codigo, detalle in _razones_calculada(result, plan, origen, filtros):
        if cumple:
            return "calculada", textos.motivo(codigo, detalle)
    for cumple, codigo, detalle in _razones_aproximada(result, plan, origen, agrupacion, desglosa):
        if cumple:
            return "aproximada", textos.motivo(codigo, detalle)
    return "exacta", None


# ---------------- armado ----------------

def _enlace(result: dict, origen: dict | None, enlaces) -> dict | None:
    if not origen:
        return enlace_para_resultado(result, links=enlaces)
    enlace = None
    for pagina in (origen.get("pagina_id"), origen.get("pagina_nombre")):
        if pagina:
            enlace = enlace_para_resultado(result, links=enlaces, pagina=pagina)
            if enlace and enlace.get("nivel") == "pagina":
                break
    return enlace


def _lugar(result: dict, origen: dict | None) -> tuple:
    informe = (origen or {}).get("informe_nombre") or result.get("report")
    pagina = (origen or {}).get("pagina_nombre") or result.get("dashboard")
    if clave(pagina) == clave(informe):
        pagina = None
    return informe, pagina


def _visual_publico(origen: dict | None, tamano, medida) -> dict | None:
    if not origen:
        return None
    return {
        "id": origen["visual_id"], "titulo": origen["titulo"] or medida, "tipo": origen.get("tipo"),
        "tipo_legible": textos.tipo_legible(origen.get("tipo")),
        "ubicacion": None if origen["inferido"] else textos.ubicacion(caja_de(origen.get("visual")), tamano),
        "inferido": origen["inferido"],
    }


def _medida(result: dict, plan: dict) -> dict:
    from src.chatbot.response_formatter import metric_unit_of

    metric = plan.get("metric") or {}
    try:
        unidad = metric_unit_of(result, plan)
    except Exception:
        unidad = None
    return {"nombre": result.get("metric") or metric.get("label"),
            "origen": _ORIGEN_MEDIDA.get(result.get("metric_source") or metric.get("source_type")),
            "unidad": unidad}


def _otras(candidatos: list, origen: dict | None) -> list[dict]:
    salida = []
    for c in candidatos:
        if origen and c["visual_id"] == origen["visual_id"]:
            continue
        partes = [c["informe_nombre"], c["pagina_nombre"], c["titulo"]]
        salida.append({"texto": SEPARADOR.join(str(p) for p in partes if p),
                       "tipo_legible": textos.tipo_legible(c.get("tipo"))})
    return salida[:MAX_APARICIONES]


def _ruta(informe, pagina, visual) -> list[dict]:
    pares = [("tablero", informe), ("pagina", pagina), ("visual", (visual or {}).get("titulo"))]
    return [{"tipo": tipo, "texto": str(texto)} for tipo, texto in pares if texto]


def _de_dato(result: dict, catalogo, enlaces) -> dict | None:
    plan = result.get("query_plan") or {}
    metric = plan.get("metric") or {}
    origen = visual_de_origen(result, catalogo)
    informe, pagina = _lugar(result, origen)
    if not informe and not pagina:
        return None
    enlace = _enlace(result, origen, enlaces)
    tamano = tamano_pagina((origen or {}).get("pagina"))
    medida = _medida(result, plan)
    visual = _visual_publico(origen, tamano, medida["nombre"])
    grupo = result.get("group_by") or plan.get("group_by") or []
    agrupacion = [str(g.get("label") or humano(g.get("column"))) for g in grupo if g.get("column")]
    pedidos, periodo = filtros_pedidos(result, (origen or {}).get("pagina"), enlace, tamano)
    nivel, razon = nivel_de_correspondencia(
        result, origen, pedidos, agrupacion, bool(origen) and _desglosa(origen, _columnas(grupo)))
    pasos, pasos_segmentador, paso_visual = textos.pasos_para_comprobar({
        "informe": informe, "pagina": pagina, "enlace": enlace, "filtros": pedidos, "visual": visual,
        "medida": medida["nombre"], "nivel": nivel, "motivo": razon, "agrupacion": agrupacion,
    })
    mapa = None
    if origen and not origen["inferido"]:
        mapa = minimapa(origen.get("pagina"), origen["visual_id"], pasos_segmentador, paso_visual)
    publicos = [{k: v for k, v in f.items() if not k.startswith("_")} for f in pedidos]
    candidatos = _candidatos(metric, result.get("semantic_model") or plan.get("semantic_model"), catalogo)
    return {
        "nivel": nivel, "etiqueta_nivel": textos.ETIQUETAS_NIVEL[nivel], "motivo": razon,
        "ruta": _ruta(informe, pagina, visual), "visual": visual, "medida": medida,
        "filtros": publicos + filtros_del_tablero(metric, (origen or {}).get("pagina")),
        "periodo": periodo, "agrupacion": agrupacion, "pasos": pasos, "minimapa": mapa,
        "otras_apariciones": _otras(candidatos, origen), "total_apariciones": len(candidatos),
        "documentos": [], "enlace": enlace, "nota": textos.NOTA_VARIACION, "verificacion": None,
    }


def _documento(fuente: dict) -> dict | None:
    archivo = fuente.get("source_file") or fuente.get("relative_path")
    pagina = fuente.get("page") or fuente.get("page_display_name") or fuente.get("dashboard")
    if not archivo and not pagina:
        return None
    return {"documento": PurePath(str(archivo).replace("\\", "/")).name if archivo else None,
            "pagina": str(pagina) if pagina else None,
            "seccion": textos.seccion_legible(fuente.get("section_title") or fuente.get("section"))}


def _documental(result: dict, enlaces) -> dict | None:
    documentos = []
    for fuente in result.get("sources") or result.get("rag_sources") or []:
        documento = _documento(fuente) if isinstance(fuente, dict) else None
        if documento and documento not in documentos:
            documentos.append(documento)
    if not documentos:
        return None
    primero = documentos[0]
    pares = [("documento", primero["documento"]), ("pagina", primero["pagina"]), ("seccion", primero["seccion"])]
    return {
        "nivel": "documental", "etiqueta_nivel": textos.ETIQUETAS_NIVEL["documental"], "motivo": None,
        "ruta": [{"tipo": tipo, "texto": texto} for tipo, texto in pares if texto],
        "visual": None, "medida": None, "filtros": [], "periodo": None, "agrupacion": [], "pasos": [],
        "minimapa": None, "otras_apariciones": [], "total_apariciones": 0,
        "documentos": documentos[:MAX_DOCUMENTOS], "enlace": enlace_para_resultado(result, links=enlaces),
        "nota": NOTA_DOCUMENTAL, "verificacion": None,
    }


def procedencia_para_resultado(result: dict | None, catalogo: dict | None = None,
                               enlaces: dict | None = None) -> dict | None:
    """Procedencia de la respuesta, o None si no es un dato de un tablero ni documentación."""
    if not isinstance(result, dict):
        return None
    ruta, estado = result.get("route"), result.get("status")
    if ruta == "rag" and estado == "success":
        return _documental(result, enlaces)
    if ruta == "powerbi" and estado in ("success", "empty_result"):
        return _de_dato(result, catalogo if catalogo is not None else cargar_catalogo(), enlaces)
    return None
