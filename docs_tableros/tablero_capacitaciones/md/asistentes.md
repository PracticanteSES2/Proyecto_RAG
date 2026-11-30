---
tablero: TABLERO CAPACITACIONES
pagina: ASISTENTES
nombre_funcional: Detalle de asistentes por capacitación
bloque: Histórico
tablas: [Asistentes, Capacitaciones]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection3d91c54d8f10c41b274b
---

# ASISTENTES

## Propósito
Muestra las personas capacitadas internas y externas (documentos distintos) y la lista de asistentes con su documento, fecha y capacitación, con segmentadores de año, mes, día y documento. Página oculta en el informe; se llega desde RESUMEN, DETALLE, CAPACITACIONES X AREA, CAPACITACIONES X ESTRATEGIA, CAPACITACIONES X OBJETIVO, CAPACITACIONES X TEMA y CAPACITADOS X ESTRATEGIA.

## Fuentes de datos
- **Asistentes**: Tabla en Import con consulta SQL a la base DWSES.
- **Capacitaciones**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: TipoEvento in (1).

## Indicadores
- **COLABORADORES CAPACITADOS**: Conteo de valores distintos de Asistentes[Cedula]. Unidad: conteo. Cálculo: DISTINCTCOUNT(Asistentes[Cedula]).

## Visuales
- **Tarjeta COLABORADORES CAPACITADOS**: Campos: COLABORADORES CAPACITADOS (DISTINCTCOUNT(Asistentes[Cedula])). Filtros: Asistentes[TIPO_USUARIO] = 'INTERNO'.
- **Tarjeta EXTERNOS CAPACITADOS**: Campos: EXTERNOS CAPACITADOS (DISTINCTCOUNT(Asistentes[Cedula])). Filtros: Asistentes[TIPO_USUARIO] = 'EXTERNO'.
- **Tabla NOMBRE**: Campos: NOMBRE (Asistentes[NOMBRE_COMPLETO]), CEDULA (Asistentes[Cedula]), FECHA (Capacitaciones[FechaRealizacion]), CAPACITACIÓN (Capacitaciones[NOMBRE_CAP]). Filtros: Asistentes[Nombre] no en (vacío, '_')
- **Segmentaciones**: Filtran la página por Capacitaciones[FechaRealizacion] (Año), Capacitaciones[FechaRealizacion] (Mes), Capacitaciones[FechaRealizacion] (Día) y Asistentes[Cedula].
- **Botones de navegación**: Un botón lleva a RESUMEN, «DETALLE CAPACITACIONES» lleva a DETALLE, «CAPACITACIONES POR ÁREA» lleva a CAPACITACIONES X AREA, «CAPACITACIONES POR ESTRATEGIA» lleva a CAPACITACIONES X ESTRATEGIA, «CAPACITACIONES POR OBJETIVO» lleva a CAPACITACIONES X OBJETIVO, «CAPACITACIONES POR TEMA» lleva a CAPACITACIONES X TEMA y «CAPACITADOS POR ESTRATEGIA» lleva a CAPACITADOS X ESTRATEGIA.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «Tablero Capacitaciones»).
