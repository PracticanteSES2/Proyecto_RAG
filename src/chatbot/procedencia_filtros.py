"""Filtros de la procedencia de un dato (specs/016-procedencia-dato).

Dos grupos, con el mismo formato de salida:

- `filtros_pedidos`: lo que el usuario pidió (filtros del plan de consulta) y cómo ponerlo en el tablero:
  `enlace` (ya va en el `?filter=` del botón), `segmentador` (hay uno en la página para esa columna, o
  para la misma tabla de fechas si el filtro es de periodo) o `no_disponible`.
- `filtros_del_tablero`: lo que el visual, su página o el informe ya filtran (`ya_aplicado`).

Las claves que empiezan por «_» son internas (para redactar los pasos) y no salen por la API.
"""
from __future__ import annotations

from src.catalogo.visuales import caja_de
from src.chatbot import procedencia_pasos as textos
from src.chatbot.procedencia_minimapa import rotulo_de
from src.chatbot.procedencia_pasos import primero, rotulo_campo
from src.comun.texto import normalizar
from src.providers.powerbi_links import expresion_filtro

_AMBITOS = {"visual": "visual", "page": "pagina", "report": "informe"}


def clave(texto) -> str:
    """Misma normalización que el motor (`normalize_text`)."""
    return normalizar(texto, "%")


def humano(nombre) -> str:
    return str(nombre or "").replace("_", " ").strip()


def _mayuscula(texto: str) -> str:
    return texto[:1].upper() + texto[1:] if texto else texto


def _es_periodo(filtro: dict) -> bool:
    return filtro.get("type") == "date_range" or bool(filtro.get("temporal"))


def _segmentadores(pagina: dict | None) -> list[dict]:
    return [v for v in (pagina or {}).get("visuals") or []
            if textos.tipo_legible(v.get("visual_type")) == "segmentador" and not v.get("is_hidden")]


def _segmentador_para(filtro: dict, segmentadores: list[dict]) -> dict | None:
    tabla, columna = clave(filtro.get("table")), clave(filtro.get("column"))
    if not tabla or not columna:
        return None
    de_tabla = None
    for visual in segmentadores:
        for campo in visual.get("fields") or []:
            if clave(campo.get("table")) != tabla:
                continue
            if clave(campo.get("column")) == columna:
                return visual
            de_tabla = de_tabla or visual
    # Periodo: vale el segmentador de fechas (jerarquía año/mes) de la misma tabla.
    return de_tabla if _es_periodo(filtro) else None


def _valor(filtro: dict) -> str:
    if filtro.get("value") not in (None, ""):
        texto = str(filtro["value"])
    else:
        texto = ", ".join(str(v) for v in filtro.get("values") or [])
    return f"distinto de {texto}" if filtro.get("negated") else texto


def _como_aplicar(partes: list[dict], emparejados: list, filtrado: bool) -> str:
    if filtrado and all(map(expresion_filtro, partes)):
        return "enlace"
    if _es_rango(partes):
        return "no_disponible"
    return "segmentador" if all(emparejados) else "no_disponible"


def _es_rango(partes: list[dict]) -> bool:
    return any(p.get("type") == "date_range" for p in partes)


def _entrada(partes: list[dict], etiqueta: str | None, valor: str, contexto: dict) -> dict:
    """Un filtro pedido (una o varias columnas, p. ej. año y mes de un periodo)."""
    emparejados = [_segmentador_para(p, contexto["segmentadores"]) for p in partes]
    segmentador = primero(*emparejados, {})
    como = _como_aplicar(partes, emparejados, contexto["filtrado"])
    rotulo = rotulo_de(segmentador)
    nombre = primero(etiqueta, rotulo, humano(primero(partes[0].get("concept"), partes[0].get("column"))))
    return {
        "etiqueta": _mayuscula(nombre), "valor": valor, "origen": "pregunta", "ambito": None,
        "como_aplicarlo": como,
        "segmentador_id": str(segmentador.get("visual_id")) if como == "segmentador" else None,
        "_segmentador": rotulo, "_rango": _es_rango(partes),
        "_ubicacion": textos.ubicacion(caja_de(segmentador), contexto["tamano"]),
    }


def _periodos_y_sueltos(filtros) -> tuple[dict, list]:
    """Los filtros de periodo se juntan por su texto («enero 2024» = año + mes); el resto va uno a uno."""
    from src.chatbot.response_formatter import format_period_es

    periodos: dict[str, list] = {}
    sueltos = []
    for filtro in filtros:
        if not isinstance(filtro, dict):
            continue
        periodo = format_period_es(filtro) if _es_periodo(filtro) else ""
        if periodo:
            periodos.setdefault(periodo, []).append(filtro)
        elif _valor(filtro):
            sueltos.append(filtro)
    return periodos, sueltos


def filtros_pedidos(result: dict, pagina: dict | None, enlace: dict | None,
                    tamano: dict | None) -> tuple[list[dict], str | None]:
    """(filtros que pidió el usuario, periodo en español o None)."""
    plan = result.get("query_plan") or {}
    contexto = {"segmentadores": _segmentadores(pagina), "tamano": tamano,
                "filtrado": bool((enlace or {}).get("filtrado"))}
    periodos, sueltos = _periodos_y_sueltos(primero(result.get("filters"), plan.get("filters"), []))
    salida = [_entrada(partes, "Periodo", periodo, contexto) for periodo, partes in periodos.items()]
    salida += [_entrada([filtro], None, _valor(filtro), contexto) for filtro in sueltos]
    return salida, next(iter(periodos), None)


def _campos_de(pagina: dict | None):
    for visual in (pagina or {}).get("visuals") or []:
        yield from visual.get("fields") or []


def _rotulo_columna(pagina: dict | None, tabla, columna) -> str | None:
    """Rótulo con que la página muestra esa columna en alguno de sus visuales."""
    objetivo = (clave(tabla), clave(columna))
    rotulos = (rotulo_campo(c) for c in _campos_de(pagina)
               if (clave(c.get("table")), clave(c.get("column"))) == objetivo)
    return next((r for r in rotulos if r), None)


def _nombre_de_negocio(metric: dict, pagina: dict | None, filtro: dict) -> str:
    try:
        from src.chatbot.business_terms import column_business_name, dictionary_for

        nombre = column_business_name(dictionary_for(metric), filtro.get("table"), filtro.get("column"))
    except Exception:
        nombre = None
    return nombre or _rotulo_columna(pagina, filtro.get("table"), filtro.get("column")) or humano(filtro.get("column"))


def filtros_del_tablero(metric: dict, pagina: dict | None) -> list[dict]:
    """Filtros que el visual, su página o el informe ya aplican a la cifra."""
    from src.semantic.visual_filters import describe_condition

    salida = []
    for filtro in (metric or {}).get("visual_filters") or []:
        if not isinstance(filtro, dict) or not filtro.get("column"):
            continue
        nombre = _nombre_de_negocio(metric, pagina, filtro)
        try:
            texto = describe_condition(filtro["condition"], nombre)
        except Exception:
            texto = nombre
        valor = texto[len(nombre):].strip() if texto.startswith(nombre + " ") and " y " not in texto else texto
        salida.append({
            "etiqueta": _mayuscula(nombre), "valor": valor or "filtrado", "origen": "tablero",
            "ambito": _AMBITOS.get(filtro.get("scope")), "como_aplicarlo": "ya_aplicado",
            "segmentador_id": None,
        })
    return salida
