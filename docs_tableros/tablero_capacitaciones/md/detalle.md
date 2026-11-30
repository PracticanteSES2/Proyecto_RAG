---
tablero: TABLERO CAPACITACIONES
pagina: DETALLE
nombre_funcional: Detalle de capacitaciones con entidad, origen y asistentes
bloque: Histórico
tablas: [Asistentes, Capacitaciones]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection86ca6481eec980adb408
---

# DETALLE

## Propósito
Lista cada capacitación con su fecha, entidad, origen del capacitador y número de asistentes distintos, y el total de capacitaciones, con segmentadores de año, mes y día. Página oculta en el informe; se llega desde RESUMEN, ASISTENTES, CAPACITACIONES X AREA, CAPACITACIONES X ESTRATEGIA, CAPACITACIONES X OBJETIVO, CAPACITACIONES X TEMA y CAPACITADOS X ESTRATEGIA.

## Fuentes de datos
- **Asistentes**: Tabla en Import con consulta SQL a la base DWSES.
- **Capacitaciones**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: TipoEvento in (1).

## Indicadores
- **TOTAL DE CAPACITACIONES**: Conteo de valores distintos de Capacitaciones[Oid]. Unidad: conteo. Cálculo: DISTINCTCOUNT(Capacitaciones[Oid]).
- **ASISTENTES**: Conteo de valores distintos de Asistentes[Cedula]. Unidad: conteo. Cálculo: DISTINCTCOUNT(Asistentes[Cedula]).

## Visuales
- **Tarjeta TOTAL DE CAPACITACIONES**: Campos: TOTAL DE CAPACITACIONES (DISTINCTCOUNT(Capacitaciones[Oid]))
- **Tabla NOMBRE**: Campos: NOMBRE (Capacitaciones[NOMBRE_CAP]), FECHA (Capacitaciones[FechaRealizacion]), ENTIDAD (Capacitaciones[CAPACITADOR_OK]), ORIGEN (Capacitaciones[ORIGEN_CAP]), ASISTENTES (DISTINCTCOUNT(Asistentes[Cedula])). Filtros: Capacitaciones[NOMBRE_CAP] no está vacío.
- **Segmentaciones**: Filtran la página por Capacitaciones[FechaRealizacion] (Año), Capacitaciones[FechaRealizacion] (Mes) y Capacitaciones[FechaRealizacion] (Día)
- **Botones de navegación**: Un botón lleva a RESUMEN, «DETALLE ASISTENTES» lleva a ASISTENTES, «CAPACITACIONES POR ÁREA» lleva a CAPACITACIONES X AREA, «CAPACITACIONES POR ESTRATEGIA» lleva a CAPACITACIONES X ESTRATEGIA, «CAPACITACIONES POR OBJETIVO» lleva a CAPACITACIONES X OBJETIVO, «CAPACITACIONES POR TEMA» lleva a CAPACITACIONES X TEMA y «CAPACITADOS POR ESTRATEGIA» lleva a CAPACITADOS X ESTRATEGIA.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «Tablero Capacitaciones»).
