"""
Documentación inicial de los tableros que no tienen carpeta en docs_tableros/ (sin PBIP local).

Genera `manifest.json`, `_general.md`, un .md por página y el diccionario a partir del catálogo de
enlaces (`data/catalog/report_links.json`) y de los metadatos del modelo publicado
(`data/model_metadata/<clave>/`). No consulta Power BI y nunca pisa un archivo que ya existe.
La lógica está en `src/docs_md/esqueleto_modelo.py` y `src/docs_md/refresco_modelo.py`.

Uso (desde la raíz del proyecto):
    python -X utf8 -m tools.documentar_tableros listar
    python -X utf8 -m tools.documentar_tableros generar <clave del modelo>          # lo imprime
    python -X utf8 -m tools.documentar_tableros generar <clave del modelo> --escribir
    python -X utf8 -m tools.documentar_tableros generar --faltantes --escribir [--textos textos.json]
    python -X utf8 -m tools.documentar_tableros refrescar <clave del modelo> | --todos   # rehace lo generado

`--textos`: JSON `{clave: {"resumen": "...", "nombre_funcional": "..."}}` con el resumen redactado por
una persona para el Propósito de `_general.md` (sin él, el Propósito solo enumera lo que consta).
`refrescar` rehace, con la versión actual del generador, solo lo que sigue sin revisar en los grupos ya
escritos (tablas, medidas, credenciales y datos personales); el Propósito y lo revisado no se tocan.
`--raiz` (o `DOCS_MD_DATA_ROOT`) indica dónde está `data/` cuando se trabaja en un worktree.
Después, para que el RAG la vea: `src.catalogo.indexacion.reindexar_grupo(<source_group>)` por cada grupo nuevo.
"""

from __future__ import annotations

import argparse
import sys

from src.comun.json_io import leer_json
from src.comun.registro import consola_utf8
from src.docs_md import esqueleto_modelo as E
from src.docs_md import formato as F
from src.docs_md import refresco_modelo
from src.docs_md import repositorio as R


def _listar(modelos: list[dict]) -> None:
    hechos = E.grupos_documentados()
    for m in modelos:
        clave = m["semantic_model_key"]
        grupo = hechos.get(clave) or (E.grupo_de(clave) if E.grupo_de(clave) in hechos.values() else "")
        print(f"{'documentado' if grupo else 'FALTA':12} {clave:55} {len(m['paginas']):>3} páginas  {grupo}")


def _generar(info: dict, raiz, escribir: bool, textos: dict) -> None:
    propio = textos.get(info["semantic_model_key"]) or {}
    opciones = {"resumen": propio.get("resumen", ""), "nombre_funcional": propio.get("nombre_funcional", "")}
    if escribir:
        res = E.escribir(info, raiz, **opciones)
        print(f"{res['source_group']}: {len(res['escritos'])} archivos escritos, {len(res['omitidos'])} ya existían.")
        return
    for doc in E.generar(info, raiz, **opciones)["documentos"]:
        print(f"<!-- {E.grupo_de(info['semantic_model_key'])}/{R.archivo_para(doc)} -->")
        print(F.serializar(doc))


def _refrescar(modelos: list[dict], raiz) -> None:
    hechos = E.grupos_documentados()
    for info in modelos:
        if info["semantic_model_key"] not in hechos and E.grupo_de(info["semantic_model_key"]) not in hechos.values():
            continue
        try:
            res = refresco_modelo.refrescar(info, raiz)
        except FileNotFoundError as exc:
            print(f"{info['semantic_model_key']}: {exc}", file=sys.stderr)
            continue
        estado = res.get("omitido") or f"{len(res['escritos'])} archivos actualizados"
        print(f"{res['source_group']}: {estado}.")


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m tools.documentar_tableros",
                                     description="Documentación inicial de tableros sin PBIP.")
    parser.add_argument("--raiz", default=None, help="Raíz con data/ (por defecto DOCS_MD_DATA_ROOT o este repositorio)")
    sub = parser.add_subparsers(dest="orden", required=True)
    sub.add_parser("listar", help="Modelos del catálogo y si tienen documentación")
    p_gen = sub.add_parser("generar", help="Genera la documentación de un modelo o de todos los que faltan")
    p_gen.add_argument("clave", nargs="?", help="semantic_model_key del modelo")
    p_gen.add_argument("--faltantes", action="store_true", help="Todos los modelos del catálogo sin documentación")
    p_gen.add_argument("--escribir", action="store_true", help="Escribe en docs_tableros (sin pisar archivos existentes)")
    p_gen.add_argument("--textos", default=None, help="JSON {clave: {resumen, nombre_funcional}} redactado por una persona")
    p_ref = sub.add_parser("refrescar", help="Rehace lo generado y sin revisar de grupos ya escritos")
    p_ref.add_argument("clave", nargs="?", help="semantic_model_key del modelo")
    p_ref.add_argument("--todos", action="store_true", help="Todos los modelos del catálogo con documentación")
    return parser


def _elegidos(parser: argparse.ArgumentParser, args, modelos: list[dict]) -> list[dict]:
    if getattr(args, "faltantes", False):
        return E.faltantes(args.raiz)
    if getattr(args, "todos", False):
        return modelos
    if not args.clave:
        parser.error("indique la clave de un modelo o --faltantes")
    elegidos = [m for m in modelos if m["semantic_model_key"] == args.clave]
    if not elegidos:
        parser.error(f"«{args.clave}» no está en el catálogo de enlaces")
    return elegidos


def main(argv=None) -> int:
    consola_utf8()
    parser = _parser()
    args = parser.parse_args(argv)
    modelos = E.modelos_del_catalogo(args.raiz)
    if args.orden == "listar":
        _listar(modelos)
        return 0
    if args.orden == "refrescar":
        _refrescar(_elegidos(parser, args, modelos), args.raiz)
        return 0
    textos = leer_json(args.textos, bom=True) if args.textos else {}
    for info in _elegidos(parser, args, modelos):
        try:
            _generar(info, args.raiz, args.escribir, textos)
        except FileNotFoundError as exc:
            print(f"{info['semantic_model_key']}: {exc}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
