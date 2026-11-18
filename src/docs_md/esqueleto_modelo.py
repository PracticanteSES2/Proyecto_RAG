"""
Documentación inicial de un tablero que NO tiene PBIP local: manifest, `_general.md` y un .md por página.

Fuentes (solo lectura, bajo la raíz de datos de `diccionario.raiz_datos`):
- `data/catalog/report_links.json`: informes del área de trabajo y el nombre de sus páginas.
- `data/catalog/model_registry.json`: clave (`semantic_model_key`) de cada modelo.
- `data/model_metadata/<clave>/*.csv`: tablas, columnas, medidas y relaciones del modelo publicado.

Sin PBIP no constan los visuales, filtros ni segmentadores: las páginas solo dicen lo que se sabe (su
nombre y posición) y marcan el resto «por confirmar». El modelo se describe en `_general.md`; el
diccionario lo genera después `diccionario.escribir_esqueleto`, que hereda estas descripciones.
Nunca se pisa un archivo que ya existe.

    from src.docs_md import esqueleto_modelo as E
    E.faltantes()                                   # modelos del catálogo sin carpeta en docs_tableros/
    E.generar(info)                                 # {"manifest", "documentos"} sin escribir nada
    E.escribir(info, resumen="...", nombre_funcional="...")

CLI: `python -X utf8 tools/documentar_tableros.py --help`.
"""

from __future__ import annotations

import re
from datetime import date

from src.comun.columnas_sensibles import CREDENCIAL, PERSONAL, clase_sensible, es_credencial
from src.comun.json_io import escribir_json, leer_json
from src.comun.texto import plegar

from . import diccionario as D
from . import formato as F
from . import repositorio as R
from .dax_texto import describir

MAX_COLUMNAS = 40
MAX_NOMBRES = 25
PAGINA_GENERAL = "GENERAL"
PREFIJO_PAGINA_GENERAL = "PÁGINA "

# Marca de lo que el generador escribe y nadie ha revisado: solo eso se rehace al refrescar.
SIN_REVISAR_TABLA = "Qué representa cada fila: por confirmar."
SIN_REVISAR_MEDIDA = "Significado de negocio por confirmar."
OBSERVACIONES_GENERADAS = ("Credenciales", "Datos personales", "Otros informes")
_VACIAS = {"de", "del", "la", "el", "los", "las", "y", "x", "por", "en", "a", "e", "entre", "para", "con", "al"}
_GENERICAS = {"tablero", "detalle", "comparativo", "historico", "dato", "inicio", "consolidado", "general",
              "duplicado", "pagina", "resumen", "total", "tiempo", "promedio", "dim", "fact", "dia", "hist"}


# ---------------------------------------------------------------------------
# Catálogo: qué modelos hay y cuáles faltan
# ---------------------------------------------------------------------------

def modelos_del_catalogo(project_root=None) -> list[dict]:
    """[{semantic_model, semantic_model_key, report, paginas:[{id, nombre}]}] de report_links.json."""
    raiz = D.raiz_datos(project_root)
    enlaces = leer_json(raiz / "data" / "catalog" / "report_links.json", {}) or {}
    registro = leer_json(raiz / "data" / "catalog" / "model_registry.json", {}) or {}
    claves = {m.get("semantic_model"): m.get("semantic_model_key") for m in registro.get("models") or []}
    area = (enlaces.get("workspace") or {}).get("name") or ""
    return [_info_modelo(nombre, modelo, claves.get(nombre), area) for nombre, modelo in (enlaces.get("models") or {}).items()]



def _paginas_informe(informe: dict) -> list[dict]:
    paginas = sorted(informe.get("pages") or [], key=lambda p: p.get("order") or 0)
    return [{"id": p.get("name") or "", "nombre": str(p.get("display_name") or p.get("name") or "").strip()} for p in paginas]


def _info_modelo(nombre: str, modelo: dict, clave: str | None, area: str) -> dict:
    informe, *otros = modelo.get("reports") or [{}]
    return {"semantic_model": nombre, "semantic_model_key": clave or R.slug(nombre), "report": informe.get("name") or nombre,
            "workspace": area, "paginas": _paginas_informe(informe), "otros_informes": [o.get("name") or "" for o in otros]}


def grupos_documentados(raiz_docs=None) -> dict[str, str]:
    """{semantic_model_key: source_group} de los grupos que ya tienen `_general.md`."""
    salida = {}
    base = R.raiz_documentos(raiz_docs)
    for grupo in sorted(p for p in base.iterdir() if p.is_dir()) if base.is_dir() else []:
        if not (grupo / R.CARPETA_MD / R.ARCHIVO_GENERAL).exists():
            continue
        manifest = leer_json(grupo / "manifest.json", {}, bom=True) or {}
        salida[manifest.get("semantic_model_key") or grupo.name] = grupo.name
    return salida


def faltantes(project_root=None, raiz_docs=None) -> list[dict]:
    hechos = grupos_documentados(raiz_docs)
    return [m for m in modelos_del_catalogo(project_root)
            if m["semantic_model_key"] not in hechos and grupo_de(m["semantic_model_key"]) not in hechos.values()]


def grupo_de(clave: str) -> str:
    return clave if clave.startswith("tablero_") else f"tablero_{clave}"


def nombre_informe(texto: str) -> str:
    return re.sub(r"\s+", " ", str(texto).replace("_", " ")).strip().upper()


def manifest_de(info: dict) -> dict:
    informe = nombre_informe(info["report"])
    alias = [informe]
    corto = informe[len("TABLERO "):] if informe.startswith("TABLERO ") else ""
    if len(corto.split()) > 1:  # un alias de una sola palabra («SERVICIOS») desviaría el enrutamiento
        alias.append(corto)
    return {
        "workspace": info.get("workspace") or "", "report": informe, "semantic_model": info["semantic_model"],
        "semantic_model_key": info["semantic_model_key"], "source_group": grupo_de(info["semantic_model_key"]),
        "default_dashboard": informe, "aliases": alias, "document_type": "dashboard_documentation",
    }


# ---------------------------------------------------------------------------
# Textos
# ---------------------------------------------------------------------------

def _lista(items: list[str], maximo: int) -> str:
    resto = len(items) - maximo
    return ", ".join(items[:maximo]) + (f" y {resto} más" if resto > 0 else "")


def _cuantos(n: int, singular: str, plural: str = "") -> str:
    return f"{n} {singular if n == 1 else (plural or singular + 's')}"


def _fichas(texto: str) -> set[str]:
    palabras = re.findall(r"[a-z0-9]+", plegar(texto).replace("_", " "))
    return {(p[:-1] if len(p) > 4 and p.endswith("s") else p) for p in palabras} - _VACIAS - _GENERICAS


def coincidencias(pagina: str, nombres: list[str]) -> list[str]:
    """Nombres del modelo cuyas palabras contienen las de la página o al revés (sin palabras genéricas)."""
    de_pagina = _fichas(pagina)
    if not de_pagina:
        return []
    return [n for n in nombres if _fichas(n) and (_fichas(n) <= de_pagina or de_pagina <= _fichas(n))]


def _columnas_por_tabla(modelo: dict) -> dict[str, list[tuple[str, dict]]]:
    salida: dict[str, list] = {t: [] for t in modelo["tablas"]}
    for (tabla, col), c in modelo["columnas"].items():
        if not es_credencial(col, tabla):  # las credenciales constan solo en Observaciones
            salida.setdefault(tabla, []).append((col, c))
    return salida


def _modo(tabla: dict) -> str:
    return tabla.get("modo") or "modo por confirmar"


def _texto_tabla(t: dict, columnas: list[tuple[str, dict]], medidas: list[str]) -> str:
    cols = [c for c, d in columnas if not d.get("oculta")]
    calculadas = [c for c, d in columnas if d.get("calculada")]
    visibles = f", con {len(cols)} columnas visibles: {_lista(cols, MAX_COLUMNAS)}." if cols else ", sin columnas visibles."
    partes = [f"Tabla {'calculada con DAX' if t.get('dax') else 'del modelo'} en modo {_modo(t)}"
              + (", oculta" if t.get("oculta") else "") + visibles]
    if calculadas:
        partes.append(f"Columnas calculadas: {_lista(calculadas, MAX_NOMBRES)}.")
    if medidas:
        partes.append(f"Guarda las medidas {_lista(medidas, MAX_NOMBRES)}.")
    partes.append(SIN_REVISAR_TABLA)
    return " ".join(partes)


def _fuentes(modelo: dict, sincronizado: str) -> list[F.Entrada]:
    columnas = _columnas_por_tabla(modelo)
    entradas, modos = [], {}
    for tabla, t in modelo["tablas"].items():
        medidas = [n for n, m in modelo["medidas"].items() if m["tabla"] == tabla]
        modos[_modo(t)] = modos.get(_modo(t), 0) + 1
        entradas.append(F.Entrada(tabla, _texto_tabla(t, columnas.get(tabla, []), medidas)))
    reparto = ", ".join(f"{n} en modo {m}" for m, n in sorted(modos.items()))
    entradas.append(F.Entrada(
        "Origen de los datos",
        f"Según el modelo publicado (sincronizado el {sincronizado}), de {_cuantos(len(modelo['tablas']), 'tabla')} hay {reparto}. "
        "El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar."))
    return entradas


def _definiciones(modelo: dict) -> list[F.Entrada]:
    medidas, tablas = set(modelo["medidas"]), list(modelo["tablas"])
    entradas = []
    for nombre, m in modelo["medidas"].items():
        frase = describir(D.dax_en_una_linea(m.get("dax") or ""), medidas, tablas) or "Fórmula no disponible en los metadatos."
        descripcion = f" {D.quitar_punto(m['descripcion'])}." if m.get("descripcion") else ""
        entradas.append(F.Entrada(
            f"Medida {nombre}"[:F.MAX_NOMBRE],
            f"{frase}{descripcion} {SIN_REVISAR_MEDIDA} Medida [{nombre}] de la tabla {m['tabla']}; "
            "la fórmula DAX literal está en el diccionario."))
    return entradas


def _sensibles(modelo: dict, clase: str) -> list[str]:
    """Columnas de la clase dada según el mismo criterio con que el motor las bloquea (src.comun.columnas_sensibles)."""
    return [f"{t}[{c}]" for (t, c) in modelo["columnas"] if clase_sensible(c, t) == clase]


def _observaciones(modelo: dict, info: dict) -> list[F.Entrada]:
    paginas = info["paginas"]
    obs = [F.Entrada(
        "Sin PBIP",
        "No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la "
        "navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).")]
    if modelo["medidas"]:
        obs.append(F.Entrada(
            "Qué se puede consultar",
            f"Constan las {len(modelo['medidas'])} medidas del modelo con su fórmula (Definiciones y diccionario) y las tablas, "
            "columnas y relaciones. No consta qué medida o columna muestra cada página: por confirmar."))
    else:
        obs.append(F.Entrada(
            "Sin medidas",
            "El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, "
            "columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no "
            "constan. Por confirmar qué columnas agrega cada página."))
    obs += _observaciones_sensibles(modelo)
    if info.get("otros_informes"):
        obs.append(F.Entrada(
            "Otros informes",
            f"El modelo también alimenta {_lista(info['otros_informes'], 6)}; aquí solo se documentan las páginas de "
            f"{info['report']}. Por confirmar si las demás deben documentarse."))
    genericas = [p["nombre"] for p in paginas if re.fullmatch(r"P[aá]gina \d+", p["nombre"])]
    if genericas:
        obs.append(F.Entrada(
            "Página sin nombre propio",
            f"«{genericas[0]}» es el nombre por defecto de Power BI; el informe no le puso un nombre de negocio."))
    obs.append(F.Entrada(
        "Sin documentación del propietario",
        "Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe "
        "validarlo el área dueña del tablero."))
    return obs


# ---------------------------------------------------------------------------
# Documentos
# ---------------------------------------------------------------------------

def _observaciones_sensibles(modelo: dict) -> list[F.Entrada]:
    obs = []
    credenciales = _sensibles(modelo, CREDENCIAL)
    if credenciales:
        obs.append(F.Entrada(
            "Credenciales",
            f"El modelo trae columnas de credenciales ({_lista(credenciales, MAX_NOMBRES)}). Solo se deja constancia de que "
            "existen: no se listan entre las columnas de sus tablas y sus valores no se documentan."))
    personales = _sensibles(modelo, PERSONAL)
    if personales:
        obs.append(F.Entrada(
            "Datos personales",
            f"Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: "
            f"{_lista(personales, MAX_NOMBRES)}. Sus valores no se documentan. Los nombres de colaboradores (médicos, "
            "cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras."))
    return obs


def _nombres_de_pagina(paginas: list[dict]) -> list[str]:
    """Nombre documental de cada página: sin repetir y sin chocar con la página GENERAL del formato."""
    vistos: dict[str, int] = {}
    salida = []
    for p in paginas:
        nombre = p["nombre"] or p["id"] or "PAGINA"
        if F.normalizar_nombre(nombre) == F.normalizar_nombre(PAGINA_GENERAL):
            nombre = PREFIJO_PAGINA_GENERAL + nombre.upper()
        clave = R.slug(nombre)
        vistos[clave] = vistos.get(clave, 0) + 1
        salida.append(nombre if vistos[clave] == 1 else f"{nombre} ({vistos[clave]})")
    return salida


def _general(info: dict, modelo: dict, manifest: dict, fecha: str, sincronizado: str,
             resumen: str, nombre_funcional: str) -> F.Documento:
    paginas = info["paginas"]
    calculadas = sum(1 for c in modelo["columnas"].values() if c.get("calculada"))
    relaciones = len(D.relaciones_unicas(modelo["relaciones"]))
    nombres = ", ".join(p["nombre"] for p in paginas)
    cuenta = (f"El informe {manifest['report']} del área de trabajo {manifest['workspace']} usa el modelo semántico "
              f"«{info['semantic_model']}» y tiene {len(paginas)} página{'s' if len(paginas) != 1 else ''} en Power BI: {nombres}. "
              f"El modelo tiene {_cuantos(len(modelo['tablas']), 'tabla')}, {_cuantos(len(modelo['medidas']), 'medida')}, "
              f"{_cuantos(calculadas, 'columna calculada', 'columnas calculadas')} y {_cuantos(relaciones, 'relación', 'relaciones')}. Sin PBIP local, no constan los visuales ni los filtros de las páginas.")
    doc = F.Documento(
        meta={"tablero": manifest["report"], "pagina": PAGINA_GENERAL,
              "nombre_funcional": nombre_funcional or "Descripción general del tablero (significado por confirmar)",
              "bloque": "General", "tablas": list(modelo["tablas"])[:20], "actualizado": fecha, "version": 1},
        titulo=PAGINA_GENERAL,
        proposito=(resumen.strip() + "\n\n" + cuenta) if resumen.strip() else cuenta,
    )
    doc.secciones["Fuentes de datos"] = _fuentes(modelo, sincronizado)
    definiciones = _definiciones(modelo)
    if definiciones:
        doc.secciones["Definiciones"] = definiciones
    doc.secciones["Observaciones"] = _observaciones(modelo, info)
    doc.secciones[F.SECCION_HISTORIAL] = [F.Entrada(
        f"{fecha} · v1",
        f"Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado ({sincronizado}), "
        "sin PBIP ni documentación del propietario.")]
    return doc


def _pagina(indice: int, nombre: str, info: dict, modelo: dict, manifest: dict, fecha: str) -> F.Documento:
    original = info["paginas"][indice]
    total = len(info["paginas"])
    es_dia = "dia" in re.findall(r"[a-z0-9]+", plegar(nombre).replace("_", " "))
    meta = {"tablero": manifest["report"], "pagina": nombre,
            "nombre_funcional": "Contenido por confirmar (solo consta el nombre de la página)",
            "bloque": "Día" if es_dia else "Histórico", "tablas": [], "actualizado": fecha, "version": 1}
    if original["id"]:
        meta["id_pagina"] = original["id"]
    if nombre != original["nombre"]:
        meta["pagina_pbip"] = original["nombre"]
    doc = F.Documento(meta=meta, titulo=nombre, proposito=(
        f"Página «{original['nombre']}» del informe {manifest['report']}, la número {indice + 1} de {total} en Power BI. "
        "Solo consta su nombre en el catálogo de enlaces: no hay PBIP con sus visuales, filtros ni segmentadores, así que "
        "su contenido está por confirmar. El modelo completo (tablas, columnas, medidas y relaciones) está en la página "
        "GENERAL y en el diccionario del tablero."))
    doc.secciones["Observaciones"] = _observaciones_pagina(nombre, original["nombre"], modelo)
    doc.secciones[F.SECCION_HISTORIAL] = [F.Entrada(
        f"{fecha} · v1", "Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.")]
    return doc


def _con_articulo(nombres: list[str], singular: str, plural: str) -> list[str]:
    return [f"{singular if len(nombres) == 1 else plural} {_lista(nombres, 6)}"] if nombres else []


def _observaciones_pagina(nombre: str, original: str, modelo: dict) -> list[F.Entrada]:
    obs = [F.Entrada("Contenido por confirmar",
                     "No constan los visuales, indicadores, filtros ni segmentadores de esta página. Por confirmar con el "
                     "propietario del tablero o con el PBIP del informe.")]
    partes = (_con_articulo(coincidencias(original, list(modelo["tablas"])), "la tabla", "las tablas")
              + _con_articulo(coincidencias(original, list(modelo["medidas"])), "la medida", "las medidas"))
    if partes:
        obs.append(F.Entrada("Coincidencia por nombre",
                             f"El nombre de la página coincide con {' y con '.join(partes)} del modelo. No consta que la "
                             "página use esos elementos: por confirmar."))
    if plegar(original).startswith("duplicado de"):
        obs.append(F.Entrada("Copia de otra página", "Por su nombre es una copia de otra página del informe. Por confirmar si se usa."))
    if nombre != original:
        obs.append(F.Entrada("Nombre en Power BI",
                             f"En Power BI la página se llama «{original}»; aquí se nombra {nombre} para no "
                             "confundirla con la descripción general del tablero ni con otra página."))
    return obs


def generar(info: dict, project_root=None, *, fecha: str | None = None, resumen: str = "",
            nombre_funcional: str = "") -> dict:
    """{"manifest": dict, "documentos": [Documento]} (general primero). No escribe nada.
    Lanza FileNotFoundError si no están los metadatos del modelo."""
    raiz = D.raiz_datos(project_root)
    carpeta = raiz / "data" / "model_metadata" / info["semantic_model_key"]
    if not (carpeta / "tables.csv").exists():
        raise FileNotFoundError(f"No hay metadatos del modelo en {carpeta}.")
    modelo = D.modelo_desde_csv(carpeta)
    sincronizado = str((leer_json(carpeta / "_metadata_sync.json", {}) or {}).get("synced_at") or "")[:10] or "fecha desconocida"
    fecha = fecha or date.today().isoformat()
    manifest = manifest_de(info)
    documentos = [_general(info, modelo, manifest, fecha, sincronizado, resumen, nombre_funcional)]
    for i, nombre in enumerate(_nombres_de_pagina(info["paginas"])):
        documentos.append(_pagina(i, nombre, info, modelo, manifest, fecha))
    return {"manifest": manifest, "documentos": documentos}


def escribir(info: dict, project_root=None, *, raiz_docs=None, fecha: str | None = None, resumen: str = "",
             nombre_funcional: str = "", con_diccionario: bool = True) -> dict:
    """Escribe manifest, páginas y diccionario del grupo sin pisar archivos existentes.
    Devuelve {"source_group", "escritos": [rutas], "omitidos": [rutas]}."""
    resultado = generar(info, project_root, fecha=fecha, resumen=resumen, nombre_funcional=nombre_funcional)
    grupo = resultado["manifest"]["source_group"]
    carpeta = R.raiz_documentos(raiz_docs) / grupo
    escritos, omitidos = [], []
    ruta_manifest = carpeta / "manifest.json"
    if ruta_manifest.exists():
        omitidos.append(str(ruta_manifest))
    else:
        escribir_json(resultado["manifest"], ruta_manifest)
        escritos.append(str(ruta_manifest))
    for doc in resultado["documentos"]:
        destino = carpeta / R.CARPETA_MD / R.archivo_para(doc)
        if destino.exists():
            omitidos.append(str(destino))
        else:
            escritos.append(str(R.guardar_pagina(grupo, doc, raiz_docs)))
    if con_diccionario:
        escritos += D.escribir_esqueleto(grupo, project_root, raiz_docs=raiz_docs, fecha=fecha)["escritos"]
    return {"source_group": grupo, "escritos": escritos, "omitidos": omitidos}

