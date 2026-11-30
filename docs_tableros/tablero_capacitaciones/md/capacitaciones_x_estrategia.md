---
tablero: TABLERO CAPACITACIONES
pagina: CAPACITACIONES X ESTRATEGIA
nombre_funcional: Capacitaciones por estrategia
bloque: Histórico
tablas: [Capacitaciones, Estrategia]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection3e84e34ff62380393603
---

# CAPACITACIONES X ESTRATEGIA

## Propósito
Muestra en embudo el número de capacitaciones (eventos distintos) por estrategia, con segmentadores de año, mes y día. Página oculta en el informe; se llega desde RESUMEN, DETALLE, ASISTENTES, CAPACITACIONES X AREA, CAPACITACIONES X OBJETIVO, CAPACITACIONES X TEMA y CAPACITADOS X ESTRATEGIA.

## Fuentes de datos
- **Capacitaciones**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: TipoEvento in (1).
- **Estrategia**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **CAPACITACIONES**: Conteo de valores distintos de Capacitaciones[Oid]. Unidad: conteo. Cálculo: DISTINCTCOUNT(Capacitaciones[Oid]).

## Visuales
- **Embudo ESTRATEGIA**: Campos: ESTRATEGIA (Estrategia[Nombre]), CAPACITACIONES (DISTINCTCOUNT(Capacitaciones[Oid])). Filtros: Capacitaciones[GDPNOMBRE] no está vacío.
- **Segmentaciones**: Filtran la página por Capacitaciones[FechaRealizacion] (Año), Capacitaciones[FechaRealizacion] (Mes) y Capacitaciones[FechaRealizacion] (Día)
- **Botones de navegación**: Un botón lleva a RESUMEN, «DETALLE CAPACITACIONES» lleva a DETALLE, «DETALLE ASISTENTES» lleva a ASISTENTES, «CAPACITACIONES POR ÁREA» lleva a CAPACITACIONES X AREA, «CAPACITACIONES POR OBJETIVO» lleva a CAPACITACIONES X OBJETIVO, «CAPACITACIONES POR TEMA» lleva a CAPACITACIONES X TEMA y «CAPACITADOS POR ESTRATEGIA» lleva a CAPACITADOS X ESTRATEGIA.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «Tablero Capacitaciones»).
