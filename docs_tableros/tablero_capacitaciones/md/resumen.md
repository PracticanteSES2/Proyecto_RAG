---
tablero: TABLERO CAPACITACIONES
pagina: RESUMEN
nombre_funcional: Resumen de capacitaciones y personas capacitadas
bloque: Histórico
tablas: [Asistentes, Capacitaciones]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection
---

# RESUMEN

## Propósito
Muestra el total de capacitaciones (eventos distintos), las personas capacitadas internas (COLABORADORES) y externas, su distribución por tipo de persona y las capacitaciones por área, con segmentadores de año, mes y día de realización. Sus botones llevan a las demás páginas. Página visible del informe; se llega desde DETALLE, ASISTENTES, CAPACITACIONES X AREA, CAPACITACIONES X ESTRATEGIA, CAPACITACIONES X OBJETIVO, CAPACITACIONES X TEMA y CAPACITADOS X ESTRATEGIA.

## Fuentes de datos
- **Asistentes**: Tabla en Import con consulta SQL a la base DWSES.
- **Capacitaciones**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: TipoEvento in (1).

## Indicadores
- **TOTAL DE CAPACITACIONES**: Conteo de valores distintos de Capacitaciones[Oid]. Unidad: conteo. Cálculo: DISTINCTCOUNT(Capacitaciones[Oid]).
- **CANTIDAD**: Conteo de valores distintos de Asistentes[Cedula]. Unidad: conteo. Cálculo: DISTINCTCOUNT(Asistentes[Cedula]).

## Visuales
- **Tarjeta TOTAL DE CAPACITACIONES**: Campos: TOTAL DE CAPACITACIONES (DISTINCTCOUNT(Capacitaciones[Oid]))
- **Gráfico circular TIPO PERSONA**: Campos: TIPO PERSONA (Asistentes[TIPO_USUARIO]), CANTIDAD (DISTINCTCOUNT(Asistentes[Cedula])). Filtros: Asistentes[TIPO_USUARIO] no está vacío.
- **Tarjeta COLABORADORES CAPACITADOS**: Campos: COLABORADORES CAPACITADOS (DISTINCTCOUNT(Asistentes[Cedula])). Filtros: Asistentes[TIPO_USUARIO] = 'INTERNO'.
- **Gráfico de columnas agrupadas ÁREA**: Campos: ÁREA (Capacitaciones[GDPNOMBRE]), CAPACITACIONES (DISTINCTCOUNT(Capacitaciones[Oid]))
- **Tarjeta EXTERNOS CAPACITADOS**: Campos: EXTERNOS CAPACITADOS (DISTINCTCOUNT(Asistentes[Cedula])). Filtros: Asistentes[TIPO_USUARIO] = 'EXTERNO'.
- **Segmentaciones**: Filtran la página por Capacitaciones[FechaRealizacion] (Año), Capacitaciones[FechaRealizacion] (Mes) y Capacitaciones[FechaRealizacion] (Día)
- **Botones de navegación**: «DETALLE CAPACITACIONES» lleva a DETALLE, «DETALLE ASISTENTES» lleva a ASISTENTES, «CAPACITACIONES POR ÁREA» lleva a CAPACITACIONES X AREA, «CAPACITACIONES POR ESTRATEGIA» lleva a CAPACITACIONES X ESTRATEGIA, «CAPACITACIONES POR OBJETIVO» lleva a CAPACITACIONES X OBJETIVO, «CAPACITACIONES POR TEMA» lleva a CAPACITACIONES X TEMA y «CAPACITADOS POR ESTRATEGIA» lleva a CAPACITADOS X ESTRATEGIA.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «Tablero Capacitaciones»).
