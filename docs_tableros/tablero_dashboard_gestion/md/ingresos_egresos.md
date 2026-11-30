---
tablero: DASHBOARD GESTION
pagina: INGRESOS/EGRESOS
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_EGRESO, DIM_INGRESOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection1ff7fa95a86ede0056c2
---

# INGRESOS/EGRESOS

## Propósito
Muestra los visuales Tarjeta INGRESOS, Tarjeta EGRESOS, Gráfico de dispersión INGRESOS Y EGRESOS POR TRAMO HORARIO. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INGRESOS y EGRESOS.

## Fuentes de datos
- **DIM_EGRESO**: Origen: consulta SQL sobre DIM_EGRESO, DIM_INGRESO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: CAST(ADEFECSAL AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); D.OID <>'16'; A.AEEGRCORCU<>'1'.
- **DIM_INGRESOS**: Origen: consulta SQL sobre DIM_INGRESO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: CAST(AINFECING AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); C.OID<>'16'.

## Indicadores
- **INGRESOS**: Calcula el conteo de valores distintos de la columna OID de DIM_INGRESOS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(DIM_INGRESOS[OID]).
- **EGRESOS**: Calcula el conteo de valores distintos de la columna OID de DIM_EGRESO. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(DIM_EGRESO[OID]).

## Visuales
- **Tarjeta INGRESOS**: Campos: INGRESOS (DISTINCTCOUNT(DIM_INGRESOS[OID]))
- **Tarjeta EGRESOS**: Campos: EGRESOS (DISTINCTCOUNT(DIM_EGRESO[OID]))
- **Gráfico de dispersión INGRESOS Y EGRESOS POR TRAMO HORARIO**: Campos: TRAMO HORARIO (DIM_INGRESOS[TramoHorario]), TRAMO HORARIO (DIM_INGRESOS[TramoHorario]), INGRESOS (DISTINCTCOUNT(DIM_INGRESOS[OID])), EGRESOS (DISTINCTCOUNT(DIM_EGRESO[OID]))
- **Segmentaciones**: Filtran la página por DIM_INGRESOS[AINFECING], DIM_INGRESOS[SERVICIO] y DIM_INGRESOS[Hora mañana-tarde].
- **Botones de navegación**: Un botón lleva a INICIO, «INGRESOS» lleva a INGRESOS y «EGRESOS» lleva a EGRESOS.

## Reglas de negocio
- **Filtro de página**: DIM_INGRESOS[SERVICIO] no en (vacío, 'ATENCION DOMICILIARIA', 'HOSPITALIZACION PARCIAL', 'QUIROFANO', 'SEXTO PISO', 'IMAGENES')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
