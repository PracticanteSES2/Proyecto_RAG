"""
Refresco de un grupo ya escrito por `esqueleto_modelo` (tablero sin PBIP): rehace con la versión actual
del generador solo lo que sigue sin revisar y deja intacto lo redactado por una persona.

Se rehace: el texto de cada tabla y medida de `_general.md` que aún lleva su marca «por confirmar», las
observaciones que solo escribe el generador (credenciales, datos personales, otros informes) y las tablas
del diccionario cuya descripción y granularidad siguen sin revisar. El Propósito no se toca nunca.

    from src.docs_md import refresco_modelo
    refresco_modelo.refrescar(info)     # info: un elemento de esqueleto_modelo.modelos_del_catalogo()

CLI: `python -X utf8 -m tools.documentar_tableros refrescar --todos`.
"""

from __future__ import annotations

from datetime import date

from . import diccionario as D
from . import esqueleto_modelo as E
from . import formato as F
from . import repositorio as R


def _rehacer(actual: list[F.Entrada], nuevas: list[F.Entrada], sin_revisar: str) -> bool:
    """Cambia el texto de las entradas que siguen como las dejó el generador (llevan `sin_revisar`)."""
    por_nombre = {F.normalizar_nombre(e.nombre): e for e in nuevas}
    cambio = False
    for e in actual:
        nueva = por_nombre.get(F.normalizar_nombre(e.nombre))
        if nueva and sin_revisar in e.texto and _sin_espacios(e.texto) != _sin_espacios(nueva.texto):
            e.texto, cambio = nueva.texto, True
    return cambio


def _sin_espacios(texto: str) -> str:
    """Texto como queda al guardarlo (el formato junta los espacios repetidos)."""
    return " ".join(texto.split())


def _rehacer_observaciones(actual: list[F.Entrada], nuevas: list[F.Entrada]) -> list[F.Entrada]:
    """Sustituye las observaciones que solo escribe el generador; las demás quedan como estaban."""
    generadas = {F.normalizar_nombre(n) for n in E.OBSERVACIONES_GENERADAS}
    propias = [e for e in nuevas if F.normalizar_nombre(e.nombre) in generadas]
    resto = [e for e in actual if F.normalizar_nombre(e.nombre) not in generadas]
    corte = next((i for i, e in enumerate(resto) if e.nombre == "Sin documentación del propietario"), len(resto))
    return resto[:corte] + propias + resto[corte:]


def _anotar(doc: F.Documento, fecha: str, detalle: str) -> None:
    version = int(doc.meta.get("version") or 0) + 1
    doc.meta.update(version=version, actualizado=fecha)
    doc.secciones.setdefault(F.SECCION_HISTORIAL, []).append(F.Entrada(f"{fecha} · v{version}", detalle))


def _refrescar_general(actual: F.Documento, nuevo: F.Documento) -> bool:
    cambio = _rehacer(actual.entradas("Fuentes de datos"), nuevo.entradas("Fuentes de datos"), E.SIN_REVISAR_TABLA)
    cambio |= _rehacer(actual.entradas("Definiciones"), nuevo.entradas("Definiciones"), E.SIN_REVISAR_MEDIDA)
    observaciones = _rehacer_observaciones(actual.entradas("Observaciones"), nuevo.entradas("Observaciones"))
    if [(e.nombre, _sin_espacios(e.texto)) for e in observaciones] != [
            (e.nombre, _sin_espacios(e.texto)) for e in actual.entradas("Observaciones")]:
        actual.secciones["Observaciones"], cambio = observaciones, True
    return cambio


def _refrescar_tablas_diccionario(doc: F.Documento, nuevo: F.Documento | None) -> bool:
    """Rehace las tablas del diccionario cuya descripción heredada y cuya granularidad siguen sin revisar."""
    sin_revisar = (E.SIN_REVISAR_TABLA, f"Granularidad: {D.POR_CONFIRMAR}.")
    actual = [e for e in doc.entradas("Tablas") if all(m in e.texto for m in sin_revisar)]
    return _rehacer(actual, nuevo.entradas("Tablas") if nuevo else [], E.SIN_REVISAR_TABLA)


DETALLE = "Actualizado con la versión actual del generador (solo lo que seguía sin revisar)."


def refrescar(info: dict, project_root=None, *, raiz_docs=None, fecha: str | None = None, detalle: str = DETALLE) -> dict:
    """Rehace en un grupo ya escrito lo que sigue como lo dejó el generador (tablas, medidas y las
    observaciones de credenciales, datos personales y otros informes) con la versión actual del generador.
    No toca el Propósito ni ninguna entrada revisada, y omite los grupos documentados desde un PBIP.
    Devuelve {"source_group", "escritos": [rutas]} (y "omitido" con el motivo si no aplica)."""
    fecha = fecha or date.today().isoformat()
    resultado = E.generar(info, project_root, fecha=fecha)
    nuevo = resultado["documentos"][0]
    grupo = E.grupos_documentados(raiz_docs).get(info["semantic_model_key"]) or resultado["manifest"]["source_group"]
    escritos = []
    general = R.leer_pagina(grupo, E.PAGINA_GENERAL, raiz_docs)
    if general.buscar("Observaciones", "Sin PBIP") is None:  # lo documentó el PBIP (pbip.py), no este generador
        return {"source_group": grupo, "escritos": [], "omitido": "el grupo no se generó sin PBIP"}
    if _refrescar_general(general, nuevo):
        _anotar(general, fecha, detalle)
        escritos.append(str(R.guardar_pagina(grupo, general, raiz_docs)))
    nuevos = D.generar_esqueleto_archivos(grupo, project_root, raiz_docs=raiz_docs, fecha=fecha)  # hereda el general nuevo
    for item in R.listar_diccionarios(grupo, raiz_docs):
        doc = R.leer_pagina(grupo, item["archivo"], raiz_docs)
        if _refrescar_tablas_diccionario(doc, nuevos.get(item["archivo"])):
            _anotar(doc, fecha, detalle)
            escritos.append(str(R.guardar_pagina(grupo, doc, raiz_docs)))
    return {"source_group": grupo, "escritos": escritos}
