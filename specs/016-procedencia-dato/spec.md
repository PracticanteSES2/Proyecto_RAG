# 016 · «¿De dónde sale este dato?» (procedencia verificable)

## Problema
La respuesta trae un botón «Abrir en Power BI», pero no dice en qué visual está la cifra ni qué filtros poner
para comprobarla. Además el botón usa `result["dashboard"]` como página aunque la cifra venga de un visual de
otra página (caso real: «ocupación del hospital hoy» → enlace a INICIO, tarjeta y filtros de GESTIÓN CAMAS).

## Historias de usuario
1. Como usuario administrativo veo, bajo la respuesta, un panel plegado «¿De dónde sale este dato?» con la ruta
   tablero › página › visual, para saber dónde mirar.
2. Veo los filtros separados en «Lo que pediste» y «Lo que el tablero ya filtra», y unos pasos numerados que me
   dicen dónde hacer clic (incluido «Restablecer») para llegar a la misma cifra.
3. Veo un esquema de la página con el visual de origen resaltado y los segmentadores que debo tocar.
4. Sé qué tan reproducible es la cifra: «Ruta exacta», «Aproximada», «Calculada por el asistente» o «Documentación».
5. El botón «Abrir en Power BI» y el panel llevan a la misma página (la del visual de origen).

## Requisitos funcionales
- RF1 `Respuesta.procedencia` (contrato v1, aditivo, opcional). `null` en conversación, fuera de alcance,
  errores y contrapregunta.
- RF2 Niveles deterministas: exacta, aproximada, calculada, documental (reglas en plan.md).
- RF3 Por la API nunca salen `source_file`, DAX ni nombres técnicos `Tabla[Columna]`.
- RF4 Si el cálculo de la procedencia falla, la respuesta sale igual, sin panel.
- RF5 El frontend no decide nada: todos los textos llegan redactados del backend.
- RF6 Minimapa con tamaño estimado (caja envolvente) y nota «Esquema aproximado»; sin minimapa si el visual es
  inferido. Tope de 80 visuales.
- RF7 Nota corta: la cifra puede cambiar cuando el tablero se actualiza (todos los usuarios del chat ven lo
  mismo en Power BI: no se habla de permisos). Los PBIP locales son la versión publicada: minimapa y ubicación
  son fiables; «Esquema aproximado» solo cuando el tamaño de la página es estimado.
- RF8 Campo `verificacion` reservado (null) para la verificación automática, que es una fase aparte.

## Fuera de alcance
Verificación automática con DAX extra, `tools/sync_lienzo_paginas.py`, marcadores, incrustado.

## Criterios de aceptación
- Pruebas de `tests/procedencia/`, `tests/links/`, `tests/api/` y Vitest en verde; golden idéntico; doctor sin bajar.
