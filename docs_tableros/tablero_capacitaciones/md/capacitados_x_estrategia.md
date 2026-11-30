---
tablero: TABLERO CAPACITACIONES
pagina: CAPACITADOS X ESTRATEGIA
nombre_funcional: Asistencias por estrategia
bloque: Histórico
tablas: [Asistentes, Capacitaciones, Estrategia]
actualizado: 2026-11-30
version: 2
id_pagina: 6f5f1131397d4e599bc7
---

# CAPACITADOS X ESTRATEGIA

## Propósito
Muestra en embudo el recuento de documentos de asistentes (COUNT, cuenta asistencias, no personas distintas) por estrategia, con segmentadores de año, mes y día. Página oculta en el informe; se llega desde RESUMEN, DETALLE, ASISTENTES, CAPACITACIONES X AREA, CAPACITACIONES X ESTRATEGIA, CAPACITACIONES X OBJETIVO y CAPACITACIONES X TEMA.

## Fuentes de datos
- **Asistentes**: Tabla en Import con consulta SQL a la base DWSES.
- **Capacitaciones**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: TipoEvento in (1).
- **Estrategia**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **Recuento de Cedula**: Conteo de Asistentes[Cedula]. Unidad: conteo. Cálculo: COUNT(Asistentes[Cedula]).

## Visuales
- **Embudo ESTRATEGIA**: Campos: ESTRATEGIA (Estrategia[Nombre]), Recuento de Cedula (COUNT(Asistentes[Cedula])). Filtros: Capacitaciones[GDPNOMBRE] no está vacío.
- **Segmentaciones**: Filtran la página por Capacitaciones[FechaRealizacion] (Año), Capacitaciones[FechaRealizacion] (Mes) y Capacitaciones[FechaRealizacion] (Día)
- **Botones de navegación**: Un botón lleva a RESUMEN, «DETALLE CAPACITACIONES» lleva a DETALLE, «DETALLE ASISTENTES» lleva a ASISTENTES, «CAPACITACIONES POR ÁREA» lleva a CAPACITACIONES X AREA, «CAPACITACIONES POR OBJETIVO» lleva a CAPACITACIONES X OBJETIVO, «CAPACITACIONES POR TEMA» lleva a CAPACITACIONES X TEMA y «CAPACITACIONES POR ESTRATEGIA» lleva a CAPACITACIONES X ESTRATEGIA.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «Tablero Capacitaciones»).
