"""Textos de la procedencia de un dato (specs/016-procedencia-dato): tipo legible del visual, ubicación en
la página, motivo del nivel y pasos para comprobar la cifra en Power BI.

Las frases que el usuario lee se redactan aquí: el frontend no arma frases ni decide nada; solo rotula las
enumeraciones cerradas del contrato (cómo se aplica un filtro, su ámbito, la leyenda del esquema), como anota
la spec. Sin nombres técnicos ni DAX.
"""
from __future__ import annotations

from src.comun.colecciones import primero
from src.comun.texto import normalizar

NOTA_VARIACION = "La cifra puede cambiar cuando el tablero se actualiza."
NOTA_MINIMAPA = "Esquema aproximado: el tamaño de la página se estimó a partir de sus visuales."

ETIQUETA_COMPROBADO = "Comprobado en el tablero"
ETIQUETAS_NIVEL = {
    "exacta": "Ruta exacta",
    "aproximada": "Ruta aproximada",
    "calculada": "Calculada por el asistente",
    "documental": "Documentación",
}

_TIPOS = {
    "card": "tarjeta", "cardvisual": "tarjeta", "kpi": "tarjeta", "multirowcard": "tarjeta",
    "gauge": "medidor", "tableex": "tabla", "table": "tabla", "pivottable": "matriz", "matrix": "matriz",
    "slicer": "segmentador", "donutchart": "gráfico de anillo", "piechart": "gráfico circular",
    "treemap": "mapa de árbol", "scatterchart": "gráfico de dispersión", "funnel": "embudo",
    "actionbutton": "botón", "shape": "forma", "textbox": "texto", "image": "imagen",
}
_FAMILIAS = (("combochart", "gráfico combinado"), ("barchart", "gráfico de barras"),
             ("columnchart", "gráfico de columnas"), ("linechart", "gráfico de líneas"),
             ("areachart", "gráfico de áreas"), ("chart", "gráfico"), ("map", "mapa"))
_FEMENINOS = {"tarjeta", "tabla", "matriz", "forma", "imagen"}
_SOLO_CIFRA = {"tarjeta", "medidor"}
DECORACION = {"botón", "forma", "texto", "imagen"}

_SECCIONES = {
    "overview": "Descripción general", "visuals": "Visualizaciones", "indicators": "Indicadores",
    "notes": "Notas", "data_sources": "Fuentes de datos", "tables": "Tablas",
    "business_rules": "Reglas de negocio", "measures": "Medidas",
    "calculated_columns": "Columnas calculadas", "definitions": "Definiciones",
}

_MOTIVOS = {
    "sin_visual": "El tablero no muestra esta cifra en un visual: el asistente la calculó con el indicador "
                  "del tablero.",
    "comparacion": "La respuesta compara periodos; el tablero muestra un periodo a la vez.",
    "ranking": "El asistente ordenó los resultados para responder; el tablero no muestra ese orden tal cual.",
    "rango_fechas": "El periodo pedido es un rango de fechas que no se puede fijar con un solo clic.",
    "filtro_sin_segmentador": "La página no tiene un segmentador para {detalle}: ese filtro lo aplicó el "
                              "asistente.",
    "filtro_reemplazado": "Pediste un valor que esta página del tablero excluye: el asistente cambió ese "
                          "filtro para responder.",
    "agrupacion": "El visual no desglosa por {detalle}: el desglose lo hizo el asistente.",
    "valor_general": "Es el valor general del indicador; cada página del tablero lo muestra con sus propios "
                     "filtros.",
    "sin_aplicar": "No se pudo aplicar una parte de la pregunta ({detalle}).",
    "inferido": "La ubicación del visual se dedujo de la documentación, no del tablero publicado.",
    "oculto": "El visual está oculto en el tablero publicado.",
    "escalar_en_grafico": "El visual muestra la cifra desglosada; el total lo calculó el asistente.",
}


def rotulo_campo(campo: dict) -> str:
    """Rótulo con que un visual muestra un campo (lo que el usuario lee), o «»."""
    return str(primero(campo.get("display_name"), campo.get("native_query_ref"), "")).strip()


def tipo_legible(visual_type) -> str:
    """«tarjeta», «tabla», «gráfico de barras»… o «visual» si no se reconoce."""
    clave = normalizar(visual_type)
    if clave in _TIPOS:
        return _TIPOS[clave]
    for sufijo, nombre in _FAMILIAS:
        if sufijo in clave:
            return nombre
    return "visual"


def muestra_solo_la_cifra(visual_type) -> bool:
    return tipo_legible(visual_type) in _SOLO_CIFRA


def con_articulo(tipo: str) -> str:
    return f"{'la' if tipo in _FEMENINOS else 'el'} {tipo}"


def _tercio(valor: float, total: float) -> int:
    if total <= 0:
        return 1
    return min(2, max(0, int(3 * valor / total)))


_UBICACIONES = (
    ("arriba a la izquierda", "arriba, al centro", "arriba a la derecha"),
    ("a la izquierda", "en el centro", "a la derecha"),
    ("abajo a la izquierda", "abajo, al centro", "abajo a la derecha"),
)


def ubicacion(caja: dict | None, tamano: dict | None) -> str | None:
    """Zona de la página (rejilla 3×3) donde cae el centro del visual."""
    if not caja or not tamano:
        return None
    columna = _tercio(caja["x"] + caja["ancho"] / 2, tamano["ancho"])
    fila = _tercio(caja["y"] + caja["alto"] / 2, tamano["alto"])
    return _UBICACIONES[fila][columna]


def descripcion_minimapa(piezas: list[dict]) -> str:
    """Texto alternativo del esquema: el visual de la cifra y los segmentadores a usar, con su paso."""
    def paso(pieza):
        return f" (paso {pieza['paso']})" if pieza.get("paso") else ""

    partes = ["Esquema de la página."]
    for pieza in piezas:
        rotulo = f" «{pieza['rotulo']}»" if pieza.get("rotulo") else ""
        if pieza["papel"] == "origen":
            partes.append(f"El visual de la cifra es {con_articulo(pieza['tipo'])}{rotulo}{paso(pieza)}.")
        elif pieza["papel"] == "segmentador_a_usar":
            partes.append(f"Segmentador que debes usar:{rotulo or ' sin título'}{paso(pieza)}.")
    return " ".join(partes)


def seccion_legible(seccion) -> str | None:
    texto = str(seccion or "").strip()
    return _SECCIONES.get(texto.lower(), texto) or None


def motivo(codigo: str | None, detalle: str = "") -> str | None:
    """Frase de negocio de por qué la ruta no es exacta."""
    plantilla = _MOTIVOS.get(codigo or "")
    return plantilla.format(detalle=detalle or "ese dato") if plantilla else None


def lista(textos) -> str:
    """«a, b y c»."""
    textos = [t for t in textos if t]
    if len(textos) <= 1:
        return "".join(textos)
    return ", ".join(textos[:-1]) + " y " + textos[-1]


def _paso_abrir(contexto: dict) -> str:
    informe, pagina, enlace = contexto.get("informe"), contexto.get("pagina"), contexto.get("enlace") or {}
    destino = f"el informe {informe}" if informe else "el informe"
    oculta = bool(contexto.get("pagina_oculta")) and bool(pagina)
    if enlace.get("nivel") == "pagina":
        aviso = (" Esa página no aparece en las pestañas del informe: se llega con este enlace o con los "
                 "botones del tablero.") if oculta else ""
        return f"Pulsa «Abrir en Power BI»: se abre {destino} en la página {pagina}.{aviso}"
    aviso = (" No aparece en las pestañas del informe: se llega con los botones de navegación del "
             "tablero.") if oculta else ""
    if enlace:
        return f"Pulsa «Abrir en Power BI» y ve a la página {pagina} de {destino}.{aviso}"
    if pagina:
        return f"Abre en Power BI {destino} y ve a la página {pagina}.{aviso}"
    return f"Abre en Power BI {destino}."


def _paso_restablecer(por_enlace: list) -> str:
    texto = ("Si el botón «Restablecer» (barra superior de Power BI) está activo, púlsalo: quita los filtros "
             "que hayas dejado guardados en una visita anterior.")
    if por_enlace:
        texto += " Después vuelve a abrir el enlace para recuperar los filtros de la consulta."
    return texto


def _paso_enlace(por_enlace: list) -> str:
    aplicados = "; ".join(f"{f['etiqueta']}: {f['valor']}" for f in por_enlace)
    return (f"El enlace ya aplica {aplicados}. Lo verás en el panel «Filtros» (a la derecha); los "
            "segmentadores de la página no cambian, no hace falta moverlos.")


def _paso_segmentador(filtro: dict) -> str:
    donde = f" ({filtro['_ubicacion']})" if filtro.get("_ubicacion") else ""
    nombre = filtro.get("_segmentador") or filtro["etiqueta"]
    return f"En el segmentador «{nombre}»{donde} elige {filtro['valor']}."


def _paso_visual(contexto: dict) -> str:
    visual = contexto.get("visual")
    medida = contexto.get("medida") or "el indicador"
    if not visual:
        return f"En esa página no hay un visual con esta cifra: se calculó con el indicador «{medida}»."
    if visual.get("inferido"):
        return f"Busca en la página el visual que muestra «{visual.get('titulo') or medida}»."
    donde = f", {visual['ubicacion']}" if visual.get("ubicacion") else ""
    cerca = f" (junto al texto «{contexto['texto_cercano']}»)" if contexto.get("texto_cercano") else ""
    return f"Mira {con_articulo(visual['tipo_legible'])} «{visual.get('titulo') or medida}»{cerca}{donde}."


def _paso_comparar(contexto: dict) -> str:
    nivel, razon = contexto.get("nivel"), contexto.get("motivo")
    verificacion = contexto.get("verificacion") or {}
    if verificacion.get("estado") == "difiere":
        return verificacion["detalle"]
    if verificacion.get("estado") == "coincide" and verificacion.get("valor_tablero"):
        return verificacion["detalle"]
    if nivel == "exacta":
        if contexto.get("agrupacion"):
            return (f"Compara cada valor por {lista(contexto['agrupacion'])} con la tabla de la respuesta: "
                    "deben coincidir.")
        return "La cifra de ese visual debe ser la misma de la respuesta."
    if nivel == "aproximada":
        return f"Úsalo como referencia, la cifra puede no ser idéntica. {razon or ''}".strip()
    return f"No esperes ver la misma cifra directamente. {razon or ''}".strip()


def _pasos_de_filtros(filtros: list, textos: list, numero_segmentador: dict) -> None:
    """Agrega un paso por cada filtro que se pone en un segmentador o que no se puede poner con clics."""
    for filtro in filtros:
        if filtro["como_aplicarlo"] == "segmentador":
            textos.append(_paso_segmentador(filtro))
            if filtro.get("segmentador_id"):
                numero_segmentador.setdefault(filtro["segmentador_id"], len(textos))
        elif filtro["como_aplicarlo"] == "no_disponible":
            textos.append(f"{filtro['etiqueta']} ({filtro['valor']}) no se puede fijar con clics en esta "
                          "página: esa parte la calculó el asistente.")


def pasos_para_comprobar(contexto: dict) -> tuple[list[dict], dict, int | None]:
    """(pasos numerados, {id de segmentador: número de su paso}, número del paso del visual de origen).

    `contexto`: informe, pagina, pagina_oculta, enlace, filtros (pedidos, con `como_aplicarlo`), visual,
    texto_cercano, medida, nivel, motivo, agrupacion (rótulos) y verificacion."""
    filtros = contexto.get("filtros") or []
    por_enlace = [f for f in filtros if f["como_aplicarlo"] == "enlace"]
    textos, numero_segmentador = [_paso_abrir(contexto), _paso_restablecer(por_enlace)], {}
    if por_enlace:
        textos.append(_paso_enlace(por_enlace))
    _pasos_de_filtros(filtros, textos, numero_segmentador)
    textos.append(_paso_visual(contexto))
    numero_visual = len(textos) if contexto.get("visual") else None
    textos.append(_paso_comparar(contexto))
    return [{"numero": i, "texto": t} for i, t in enumerate(textos, 1)], numero_segmentador, numero_visual
