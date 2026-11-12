"""
Sincroniza el lienzo real de las páginas de los informes (tamaño, orden, visibilidad, textos y marcadores).

SOLO LECTURA de los PBIP locales: lee `tableros/*/*.Report/definition/` (page.json, pages/pages.json, los
cuadros de texto de cada página y `bookmarks/`) y escribe `data/catalog/lienzo_paginas.json`. No abre los
modelos (`cache.abf`) ni consulta Power BI.

Con ese archivo, «¿De dónde sale este dato?» dibuja el esquema de la página con su tamaño real (sin la nota
«Esquema aproximado»), deja fuera los visuales aparcados fuera del lienzo y avisa cuando la página está oculta.
Los informes sin PBIR en `tableros/` no aparecen: su tamaño se sigue estimando. Es idempotente: si nada cambió
no reescribe el archivo. El backend lo relee solo (por fecha de modificación): no hace falta reiniciarlo.

Ejemplos:
  python -m tools.sync_lienzo_paginas
  python -m tools.sync_lienzo_paginas --dry-run                 # no escribe el archivo
  python -m tools.sync_lienzo_paginas --tableros D:/pbip --output otra/ruta.json
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from src.catalogo.lienzo import RUTA_POR_DEFECTO, leer_lienzo_de_tableros, resumen
from src.comun.json_io import escribir_json, leer_json
from src.comun.rutas import RAIZ_PROYECTO


def _argumentos(argv=None) -> argparse.Namespace:
    analizador = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    analizador.add_argument("--tableros", type=Path, default=RAIZ_PROYECTO / "tableros",
                            help="carpeta con los PBIP (por defecto: tableros/ del proyecto)")
    analizador.add_argument("--output", type=Path, default=RUTA_POR_DEFECTO,
                            help="archivo de salida (por defecto: data/catalog/lienzo_paginas.json)")
    analizador.add_argument("--dry-run", action="store_true", help="muestra el resumen sin escribir")
    return analizador.parse_args(argv)


def sincronizar(tableros: Path, salida: Path, escribir: bool = True) -> tuple[dict, bool]:
    """(resumen, ¿se escribió el archivo?)."""
    lienzo = leer_lienzo_de_tableros(tableros)
    cambio = lienzo != leer_json(salida, None)
    if escribir and cambio and lienzo["informes"]:
        escribir_json(lienzo, salida, atomico=True)
    return resumen(lienzo), bool(escribir and cambio and lienzo["informes"])


def main(argv=None) -> int:
    args = _argumentos(argv)
    if not args.tableros.is_dir():
        print(f"No existe la carpeta de tableros: {args.tableros}", file=sys.stderr)
        return 1
    datos, escrito = sincronizar(args.tableros, args.output, escribir=not args.dry_run)
    if not datos["informes"]:
        print(f"No se encontró ningún informe PBIR en {args.tableros} (*/*.Report/definition).", file=sys.stderr)
        return 1
    print(f"Informes: {datos['informes']} · páginas: {datos['paginas']} · con tamaño real: {datos['con_tamano']} "
          f"· ocultas: {datos['ocultas']} · cuadros de texto: {datos['textos']} · marcadores: {datos['marcadores']}")
    print(f"{'Escrito' if escrito else 'Sin cambios' if not args.dry_run else 'Simulación (no se escribe)'}: "
          f"{args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
