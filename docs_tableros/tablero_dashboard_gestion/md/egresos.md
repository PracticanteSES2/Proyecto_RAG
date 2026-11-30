---
tablero: DASHBOARD GESTION
pagina: EGRESOS
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_EGRESO]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection8906349b042572c55573
---

# EGRESOS

## Propósito
Muestra los visuales Tarjeta EGRESOS, Matriz EGRESOS POR TRAMO HORARIO. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INGRESOS y INGRESOS/EGRESOS.

## Fuentes de datos
- **DIM_EGRESO**: Origen: consulta SQL sobre DIM_EGRESO, DIM_INGRESO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: CAST(ADEFECSAL AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); D.OID <>'16'; A.AEEGRCORCU<>'1'.

## Indicadores
- **EGRESOS**: Calcula el conteo de valores distintos de la columna OID de DIM_EGRESO. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(DIM_EGRESO[OID]).

## Visuales
- **Tarjeta EGRESOS**: Campos: EGRESOS (DISTINCTCOUNT(DIM_EGRESO[OID]))
- **Matriz EGRESOS POR TRAMO HORARIO**: Campos: SERVICIO (DIM_EGRESO[SERVICIO]), TRAMO HORARIO (DIM_EGRESO[TramoHorario]), CANTIDAD DE EGRESOS (DISTINCTCOUNT(DIM_EGRESO[OID])). Con semáforo en CANTIDAD DE EGRESOS.
- **Segmentaciones**: Filtran la página por DIM_EGRESO[ADEFECSAL], DIM_EGRESO[SERVICIO] y DIM_EGRESO[Hora mañana-tarde egr].
- **Botones de navegación**: Un botón lleva a INICIO, «GRÁFICO DE DISPERSIÓN» lleva a INGRESOS/EGRESOS y «INGRESOS» lleva a INGRESOS.

## Reglas de negocio
- **Semáforo CANTIDAD DE EGRESOS**: Degradado de color: verde en el mínimo, amarillo en el medio, rojo en el máximo. Unidad por confirmar. Se aplica en Matriz EGRESOS POR TRAMO HORARIO.
- **Filtro de página**: DIM_EGRESO[SERVICIO] no en (vacío, 'ATENCION DOMICILIARIA', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'SEXTO PISO', 'QUIROFANO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
