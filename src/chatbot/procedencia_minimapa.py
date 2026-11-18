"""Minimapa de la página del visual de origen (specs/016-procedencia-dato).

    minimapa(pagina, origen_id, pasos_segmentador={"s1": 3}, paso_origen=4)
    -> {"ancho", "alto", "estimado", "nota", "descripcion", "visuales": [{"id","x","y","ancho","alto","z",
        "tipo", "papel": origen | segmentador_a_usar | segmentador | dato | decoracion, "rotulo", "paso"}]}

Solo geometría y rótulos visibles en el tablero: sin rutas de archivo ni nombres técnicos. Los visuales
ocultos no se dibujan, ni los aparcados fuera del lienzo cuando se conoce su tamaño real
(`data/catalog/lienzo_paginas.json`); con tamaño estimado va la nota «Esquema aproximado». Tope de
MAX_VISUALES (primero el origen y los segmentadores, luego los datos).
"""
from __future__ import annotations

from src.catalogo.visuales import caja_de, fuera_del_lienzo, tamano_pagina
from src.chatbot.procedencia_pasos import (
    DECORACION,
    NOTA_MINIMAPA,
    descripcion_minimapa,
    rotulo_campo,
    tipo_legible,
)
from src.comun.colecciones import primero

MAX_VISUALES = 80
_PRIORIDAD = {"origen": 0, "segmentador_a_usar": 1, "segmentador": 2, "dato": 3, "decoracion": 4}


def rotulo_de(visual: dict | None) -> str | None:
    """Lo que el usuario lee en el visual: su título o, si no tiene, el rótulo de su primer campo."""
    visual = visual or {}
    titulo = str(visual.get("visual_title") or "").strip()
    return primero(titulo, *map(rotulo_campo, visual.get("fields") or [])) or None


def _papel(visual: dict, tipo: str, origen_id, pasos_segmentador: dict) -> str:
    visual_id = str(visual.get("visual_id"))
    if visual_id == str(origen_id):
        return "origen"
    if tipo == "segmentador":
        return "segmentador_a_usar" if visual_id in pasos_segmentador else "segmentador"
    return "decoracion" if tipo in DECORACION else "dato"


def _pieza(visual: dict, origen_id, pasos_segmentador: dict, paso_origen) -> dict | None:
    caja = caja_de(visual)
    if not caja:
        return None
    tipo = tipo_legible(visual.get("visual_type"))
    papel = _papel(visual, tipo, origen_id, pasos_segmentador)
    paso = None
    if papel == "origen":
        paso = paso_origen
    elif papel == "segmentador_a_usar":
        paso = pasos_segmentador.get(str(visual.get("visual_id")))
    return {
        "id": str(visual.get("visual_id")),
        "x": round(caja["x"], 1), "y": round(caja["y"], 1),
        "ancho": round(caja["ancho"], 1), "alto": round(caja["alto"], 1), "z": caja["z"],
        "tipo": tipo, "papel": papel,
        "rotulo": None if papel == "decoracion" else rotulo_de(visual),
        "paso": paso,
    }


def _piezas(pagina: dict, origen_id, pasos_segmentador: dict, paso_origen) -> list[dict]:
    piezas = []
    for visual in pagina.get("visuals") or []:
        es_origen = str(visual.get("visual_id")) == str(origen_id)
        if (visual.get("is_hidden") and not es_origen) or fuera_del_lienzo(visual, pagina):
            continue
        pieza = _pieza(visual, origen_id, pasos_segmentador, paso_origen)
        if pieza:
            piezas.append(pieza)
    return piezas


def minimapa(pagina: dict | None, origen_id, pasos_segmentador: dict | None = None,
             paso_origen: int | None = None) -> dict | None:
    """Esquema de la página, o None si no se puede ubicar el visual de origen en ella."""
    tamano = tamano_pagina(pagina)
    if not tamano or not origen_id:
        return None
    pasos_segmentador = {str(k): v for k, v in (pasos_segmentador or {}).items()}
    piezas = _piezas(pagina, origen_id, pasos_segmentador, paso_origen)
    if "origen" not in {p["papel"] for p in piezas}:
        return None
    piezas.sort(key=lambda p: _PRIORIDAD[p["papel"]])
    piezas = sorted(piezas[:MAX_VISUALES], key=lambda p: (p["z"], p["id"]))
    return {**tamano, "nota": NOTA_MINIMAPA if tamano["estimado"] else None,
            "descripcion": descripcion_minimapa(piezas), "visuales": piezas}
