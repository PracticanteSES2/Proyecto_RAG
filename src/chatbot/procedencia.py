"""«¿De dónde sale este dato?»: procedencia verificable de una respuesta (specs/016-procedencia-dato).

    procedencia_para_resultado(result, catalogo=None, enlaces=None, consultar=None) -> dict | None

Función del `result` del motor y de los catálogos (visuales y enlaces), calculada a posteriori:
tablero › página › visual de origen, filtros (los que pidió el usuario y los que el tablero ya trae), pasos
para comprobar la cifra, minimapa de la página, el enlace «Abrir en Power BI» (misma página del visual) y la
verificación automática (`procedencia_verificacion`; `consultar` ejecuta su única consulta extra y solo se
usa cuando hace falta). None en conversación, contrapregunta, fuera de alcance y errores.

Nunca salen rutas de archivo, DAX ni nombres técnicos `Tabla[Columna]`. El visual de origen se elige en
`procedencia_origen`, los textos están en `procedencia_pasos`, el minimapa en `procedencia_minimapa` y los
filtros en `procedencia_filtros`.
"""
from __future__ import annotations

from pathlib import PurePath

from src.catalogo.visuales import caja_de, cargar_catalogo, clave, lienzo_de, tamano_pagina, texto_cercano
from src.chatbot import procedencia_pasos as textos
from src.chatbot.procedencia_filtros import filtros_del_tablero, filtros_pedidos, humano
from src.chatbot.procedencia_minimapa import minimapa
from src.chatbot.procedencia_origen import (
    candidatos_de,
    columnas,
    del_resultado,
    desglosa,
    metric_de,
    visual_de_origen,
)
from src.chatbot.procedencia_verificacion import verificar
from src.comun.colecciones import primero
from src.providers.powerbi_links import SEPARADOR, enlace_para_resultado

__all__ = ["nivel_de_correspondencia", "procedencia_para_resultado", "visual_de_origen"]

MAX_APARICIONES = 5
MAX_DOCUMENTOS = 6
NOTA_DOCUMENTAL = "La respuesta se redactó con la documentación del tablero, no con una consulta a Power BI."
_ORIGEN_MEDIDA = {"explicit_measure": "Medida del tablero", "visual_aggregation": "Cálculo del visual"}


# ---------------- nivel de correspondencia ----------------

def _notas(result: dict) -> list[str]:
    notas = [*del_resultado(result, "notes", []), *(result.get("notes") or [])]
    return [str(n) for n in notas if n]


def _razones_calculada(result, origen, filtros):
    from src.chatbot.response_formatter import REPLACED_FILTER_NOTE_PREFIX as reemplazo

    plan = result.get("query_plan") or {}
    yield origen is None, "sin_visual", ""
    yield bool(primero(plan.get("comparison"), result.get("comparison_text"))), "comparacion", ""
    yield bool(plan.get("ranking")), "ranking", ""
    yield any(f.get("_rango") for f in filtros), "rango_fechas", ""
    sin_clic = [f["etiqueta"].lower() for f in filtros if f["como_aplicarlo"] == "no_disponible"]
    yield bool(sin_clic), "filtro_sin_segmentador", ", ".join(sin_clic)
    yield any(n.startswith(reemplazo) for n in _notas(result)), "filtro_reemplazado", ""


def _es_valor_general(result: dict) -> bool:
    if metric_de(result).get("board_filters_note"):
        return True
    return any("valor general" in n.lower() for n in _notas(result))


def _razones_aproximada(result, origen, agrupacion, desglosado):
    yield bool(agrupacion) and not desglosado, "agrupacion", ", ".join(a.lower() for a in agrupacion)
    yield _es_valor_general(result), "valor_general", ""
    pendientes = [str(t) for t in del_resultado(result, "unapplied_terms", []) if t]
    yield bool(pendientes), "sin_aplicar", ", ".join(pendientes)
    yield origen["inferido"], "inferido", ""
    yield origen["oculto"], "oculto", ""
    en_grafico = bool(origen["tipo"]) and not textos.muestra_solo_la_cifra(origen["tipo"])
    yield not agrupacion and en_grafico, "escalar_en_grafico", ""


def nivel_de_correspondencia(result, origen, filtros, agrupacion, desglosado) -> tuple[str, str | None]:
    """(nivel, motivo): qué tan reproducible es la cifra con clics en el tablero."""
    for cumple, codigo, detalle in _razones_calculada(result, origen, filtros):
        if cumple:
            return "calculada", textos.motivo(codigo, detalle)
    for cumple, codigo, detalle in _razones_aproximada(result, origen, agrupacion, desglosado):
        if cumple:
            return "aproximada", textos.motivo(codigo, detalle)
    return "exacta", None


# ---------------- armado ----------------

def _enlace(result: dict, origen: dict | None, enlaces) -> dict | None:
    if not origen:
        return enlace_para_resultado(result, links=enlaces)
    enlace = None
    # Primero por id de página; si el catálogo de enlaces no lo conoce, por su nombre visible.
    for pagina in filter(None, (origen["pagina_id"], origen["pagina_nombre"])):
        enlace = enlace_para_resultado(result, links=enlaces, pagina=pagina)
        if (enlace or {}).get("nivel") == "pagina":
            break
    # Aparición sin página y visual fuera del catálogo: el mismo enlace que saldría sin procedencia.
    return enlace or enlace_para_resultado(result, links=enlaces)


def _lugar(result: dict, origen: dict | None) -> tuple:
    origen = origen or {}
    informe = primero(origen.get("informe_nombre"), result.get("report"))
    pagina = primero(origen.get("pagina_nombre"), result.get("dashboard"))
    return informe, None if clave(pagina) == clave(informe) else pagina


def _visual_publico(origen: dict | None, tamano, medida) -> dict | None:
    if not origen:
        return None
    visible = not origen["inferido"] and not origen["oculto"]
    ubicacion = textos.ubicacion(caja_de(origen["visual"]), tamano) if visible else None
    return {
        "id": origen["visual_id"], "titulo": primero(origen["titulo"], medida), "tipo": origen["tipo"],
        "tipo_legible": textos.tipo_legible(origen["tipo"]), "ubicacion": ubicacion,
        "inferido": origen["inferido"],
    }


def _medida(result: dict) -> dict:
    from src.chatbot.response_formatter import metric_unit_of

    metric = metric_de(result)
    try:
        unidad = metric_unit_of(result, result.get("query_plan") or {})
    except Exception:
        unidad = None
    return {"nombre": primero(result.get("metric"), metric.get("label")),
            "origen": _ORIGEN_MEDIDA.get(primero(result.get("metric_source"), metric.get("source_type"))),
            "unidad": unidad}


def _otras(candidatos: list, origen: dict | None) -> list[dict]:
    origen_id = (origen or {}).get("visual_id")
    salida = []
    for c in candidatos:
        if c["visual_id"] == origen_id:
            continue
        partes = [c["informe_nombre"], c["pagina_nombre"], c["titulo"]]
        salida.append({"texto": SEPARADOR.join(str(p) for p in partes if p),
                       "tipo_legible": textos.tipo_legible(c["tipo"])})
    return salida


def _ruta(pares) -> list[dict]:
    return [{"tipo": tipo, "texto": str(texto)} for tipo, texto in pares if texto]


def _analisis(result: dict, origen: dict | None, enlaces) -> dict:
    """Lo que se deduce del resultado y del visual de origen antes de redactar."""
    pagina = (origen or {}).get("pagina")
    enlace = _enlace(result, origen, enlaces)
    tamano = tamano_pagina(pagina)
    grupo = del_resultado(result, "group_by", [])
    agrupacion = [str(primero(g.get("label"), humano(g.get("column")))) for g in grupo if g.get("column")]
    pedidos, periodo = filtros_pedidos(result, pagina, enlace, tamano)
    desglosado = desglosa(origen, columnas(grupo)) if origen else False
    nivel, razon = nivel_de_correspondencia(result, origen, pedidos, agrupacion, desglosado)
    medida = _medida(result)
    return {"pagina": pagina, "enlace": enlace, "agrupacion": agrupacion, "pedidos": pedidos,
            "periodo": periodo, "nivel": nivel, "motivo": razon, "medida": medida,
            "visual": _visual_publico(origen, tamano, medida["nombre"])}


def _mapa(origen: dict | None, pasos_segmentador: dict, paso_visual) -> dict | None:
    if not origen or origen["inferido"]:
        return None
    return minimapa(origen["pagina"], origen["visual_id"], pasos_segmentador, paso_visual)


def _etiqueta(nivel: str, verificacion: dict | None) -> str:
    if (verificacion or {}).get("estado") == "coincide":
        return textos.ETIQUETA_COMPROBADO
    return textos.ETIQUETAS_NIVEL[nivel]


def _de_dato(result: dict, catalogo, enlaces, consultar) -> dict | None:
    origen = visual_de_origen(result, catalogo)
    informe, pagina = _lugar(result, origen)
    if not primero(informe, pagina):
        return None
    datos = _analisis(result, origen, enlaces)
    visual, medida = datos["visual"], datos["medida"]
    verificacion = verificar(result, origen, datos["nivel"], datos["pedidos"], consultar)
    visible = bool(origen) and not origen["inferido"] and not origen["oculto"]
    pasos, pasos_segmentador, paso_visual = textos.pasos_para_comprobar({
        "informe": informe, "pagina": pagina, "enlace": datos["enlace"], "filtros": datos["pedidos"],
        "visual": visual, "medida": medida["nombre"], "nivel": datos["nivel"], "motivo": datos["motivo"],
        "agrupacion": datos["agrupacion"], "verificacion": verificacion,
        "pagina_oculta": bool(lienzo_de(datos["pagina"]).get("oculta")),
        "texto_cercano": texto_cercano(datos["pagina"], origen["visual"]) if visible else None,
    })
    publicos = [{k: v for k, v in f.items() if not k.startswith("_")} for f in datos["pedidos"]]
    candidatos = candidatos_de(result, catalogo)
    otras = _otras(candidatos, origen)
    titulo = (visual or {}).get("titulo")
    return {
        "nivel": datos["nivel"], "etiqueta_nivel": _etiqueta(datos["nivel"], verificacion),
        "motivo": datos["motivo"],
        "ruta": _ruta([("tablero", informe), ("pagina", pagina), ("visual", titulo)]),
        "visual": visual, "medida": medida,
        "filtros": publicos + filtros_del_tablero(metric_de(result), datos["pagina"]),
        "periodo": datos["periodo"], "agrupacion": datos["agrupacion"], "pasos": pasos,
        "minimapa": _mapa(origen, pasos_segmentador, paso_visual),
        "otras_apariciones": otras[:MAX_APARICIONES], "total_apariciones": len(candidatos),
        "apariciones_restantes": max(0, len(otras) - MAX_APARICIONES),
        "documentos": [], "enlace": datos["enlace"], "nota": textos.NOTA_VARIACION,
        "verificacion": verificacion,
    }


def nombre_documento(fuente: dict) -> str | None:
    """Nombre con que se muestra un documento fuente: el del archivo, sin carpeta ni extensión. Es el mismo
    en `fuentes` (backend/app/services/presentacion.py) y en `procedencia.documentos`."""
    archivo = primero(fuente.get("source_file"), fuente.get("relative_path"))
    return (PurePath(str(archivo).replace("\\", "/")).stem or None) if archivo else None


def _documento(fuente: dict) -> dict | None:
    archivo = nombre_documento(fuente)
    pagina = primero(fuente.get("page"), fuente.get("page_display_name"), fuente.get("dashboard"))
    if not primero(archivo, pagina):
        return None
    return {"documento": archivo,
            "pagina": str(pagina) if pagina else None,
            "seccion": textos.seccion_legible(primero(fuente.get("section_title"), fuente.get("section")))}


def _documentos(result: dict) -> list[dict]:
    salida = []
    for fuente in primero(result.get("sources"), result.get("rag_sources"), []):
        documento = _documento(fuente) if isinstance(fuente, dict) else None
        if documento and documento not in salida:
            salida.append(documento)
    return salida


def _documental(result: dict, enlaces) -> dict | None:
    documentos = _documentos(result)
    if not documentos:
        return None
    primer = documentos[0]
    return {
        "nivel": "documental", "etiqueta_nivel": textos.ETIQUETAS_NIVEL["documental"], "motivo": None,
        "ruta": _ruta([("documento", primer["documento"]), ("pagina", primer["pagina"]),
                       ("seccion", primer["seccion"])]),
        "visual": None, "medida": None, "filtros": [], "periodo": None, "agrupacion": [], "pasos": [],
        "minimapa": None, "otras_apariciones": [], "total_apariciones": 0, "apariciones_restantes": 0,
        "documentos": documentos[:MAX_DOCUMENTOS], "enlace": enlace_para_resultado(result, links=enlaces),
        "nota": NOTA_DOCUMENTAL, "verificacion": None,
    }


def procedencia_para_resultado(result: dict | None, catalogo: dict | None = None,
                               enlaces: dict | None = None, consultar=None) -> dict | None:
    """Procedencia de la respuesta, o None si no es un dato de un tablero ni documentación.
    `consultar(plan)`: consulta escalar extra de la verificación (`procedencia_verificacion.consultor_de`)."""
    if not isinstance(result, dict):
        return None
    ruta, estado = result.get("route"), result.get("status")
    if ruta == "rag" and estado == "success":
        return _documental(result, enlaces)
    if ruta == "powerbi" and estado in ("success", "empty_result"):
        return _de_dato(result, catalogo if catalogo is not None else cargar_catalogo(), enlaces, consultar)
    return None
