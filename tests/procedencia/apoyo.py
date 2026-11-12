"""Catálogos sintéticos y resultados del motor de ejemplo para las pruebas de procedencia."""
import copy
from pathlib import Path

from src.catalogo.lienzo import fusionar, leer_lienzo_de_tableros
from src.comun.json_io import leer_json

FIXTURES = Path(__file__).with_name("fixtures")
TABLEROS = Path(__file__).parents[1] / "catalogo" / "fixtures" / "tableros"  # PBIR sintético (lienzo real)
CATALOGO = leer_json(FIXTURES / "catalogo_visuales.json")
ENLACES = leer_json(FIXTURES / "enlaces.json")
MODELO, INFORME = "MODELO HOSPITAL", "INFORME HOSPITAL"

EXCLUYE_SERVICIOS = {
    "table": "CAMAS", "column": "HSUNOMBRE", "scope": "page",
    "condition": {"op": "not", "arg": {"op": "in", "values": ["BLOQUEAR", "ATENCION DOMICILIARIA"]}},
    "text": "HSUNOMBRE no es BLOQUEAR, ATENCION DOMICILIARIA",
}
ANIO = {"type": "categorical", "concept": "año", "table": "Calendario", "column": "AÑO", "operator": "=",
        "value": 2024, "temporal": "year", "label": "2024"}
SERVICIO = {"type": "categorical", "concept": "servicio", "table": "CAMAS", "column": "HSUNOMBRE",
            "operator": "=", "value": "UCI ADULTOS"}
SEDE = {"type": "categorical", "concept": "sede", "table": "SEDES", "column": "SEDE", "operator": "=",
        "value": "NORTE"}
POR_SERVICIO = {"table": "CAMAS", "column": "HSUNOMBRE", "label": "SERVICIO"}
POR_CAMA = {"table": "CAMAS", "column": "HCACODIGO", "label": "CAMA"}


def catalogo_con_lienzo() -> dict:
    """Copia del catálogo con el lienzo real de sus páginas (INICIO visible, GESTIÓN CAMAS oculta)."""
    catalogo = copy.deepcopy(CATALOGO)
    fusionar(catalogo, leer_lienzo_de_tableros(TABLEROS))
    return catalogo


def pagina_de(catalogo: dict, nombre: str) -> dict:
    return next(p for p in catalogo["reports"][0]["pages"] if p["page_display_name"] == nombre)


def aparicion(pagina, visual_id, tipo, titulo=None, **extra):
    return {"report": INFORME, "page_display_name": pagina, "visual_id": visual_id, "visual_type": tipo,
            "visual_title": titulo, "role": "Values", "query_ref": "Medidas.%OCUPACION", **extra}


TARJETA_INICIO = aparicion("INICIO", "v-inicio-ocup", "card")
LINEA_INICIO = aparicion("INICIO", "v-inicio-linea", "lineChart", "OCUPACIÓN POR DÍA")
TARJETA_CAMAS = aparicion("GESTIÓN CAMAS", "v-camas-ocup", "card", "OCUPACIÓN")
BARRAS_CAMAS = aparicion("GESTIÓN CAMAS", "v-camas-barras", "clusteredBarChart")
TODAS = [TARJETA_INICIO, LINEA_INICIO, TARJETA_CAMAS, BARRAS_CAMAS]


def resultado(apariciones=None, origen=None, filtros=(), grupo=(), filtros_tablero=(), pagina="INICIO",
              plan=None, **cambios):
    """`result` de una respuesta numérica. `origen` = aparición cuyos filtros aplicó el motor."""
    metric = {"label": "% OCUPACIÓN", "source_type": "explicit_measure", "semantic_model": MODELO,
              "validation_status": "approved",
              "report": INFORME, "dax_expression": "CALCULATE([%OCUPACION], 'CAMAS'[HSUNOMBRE] <> \"X\")",
              "appearances": copy.deepcopy(TODAS if apariciones is None else apariciones),
              "visual_filters": copy.deepcopy(list(filtros_tablero))}
    if origen:
        metric["board_filters_source"] = {"page": origen["page_display_name"], "visual_id": origen["visual_id"],
                                          "visual_type": origen["visual_type"], "report": INFORME}
    plan_consulta = {"status": "ready", "mode": "grouped" if grupo else "scalar", "metric": metric,
                     "filters": list(filtros), "group_by": list(grupo),
                     "notes": [], "report": INFORME, "dashboard": pagina, "semantic_model": MODELO, **(plan or {})}
    result = {"status": "success", "route": "powerbi", "result_type": "table" if grupo else "scalar",
              "report": INFORME, "dashboard": pagina, "semantic_model": MODELO, "metric": "% OCUPACIÓN",
              "metric_source": "explicit_measure", "metric_format": "0.0%", "value": 0.87,
              "filters": list(filtros), "group_by": list(grupo), "unapplied_terms": [],
              "dax": "EVALUATE ROW(\"v\", CALCULATE([%OCUPACION]))", "query_plan": plan_consulta}
    result.update(cambios)
    return result


def caso_ocupacion_hoy(**cambios):
    """Caso real: la pregunta se resuelve en INICIO pero la cifra es la tarjeta de GESTIÓN CAMAS."""
    return resultado(origen=TARJETA_CAMAS, filtros_tablero=[EXCLUYE_SERVICIOS], **cambios)
