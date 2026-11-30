---
tablero: DASHBOARD GESTION
pagina: INGRESOS
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_INGRESOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectiondc64137bf5b38138eef8
---

# INGRESOS

## Propósito
Muestra los visuales Tarjeta INGRESOS, Matriz INGRESOS POR TRAMO HORARIO. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO, EGRESOS y INGRESOS/EGRESOS.

## Fuentes de datos
- **DIM_INGRESOS**: Origen: consulta SQL sobre DIM_INGRESO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: CAST(AINFECING AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); C.OID<>'16'.

## Indicadores
- **INGRESOS**: Calcula el conteo de valores distintos de la columna OID de DIM_INGRESOS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(DIM_INGRESOS[OID]).

## Visuales
- **Tarjeta INGRESOS**: Campos: INGRESOS (DISTINCTCOUNT(DIM_INGRESOS[OID]))
- **Matriz INGRESOS POR TRAMO HORARIO**: Campos: SERVICIO (DIM_INGRESOS[SERVICIO]), TRAMO HORARIO (DIM_INGRESOS[TramoHorario]), Recuento de OID1 (DISTINCTCOUNT(DIM_INGRESOS[OID])). Con semáforo en Recuento de OID1.
- **Segmentaciones**: Filtran la página por DIM_INGRESOS[AINFECING], DIM_INGRESOS[SERVICIO] y DIM_INGRESOS[Hora mañana-tarde].
- **Botones de navegación**: Un botón lleva a INICIO, «GRÁFICO DE DISPERSIÓN» lleva a INGRESOS/EGRESOS y «EGRESOS» lleva a EGRESOS.

## Reglas de negocio
- **Semáforo Recuento de OID1**: Degradado de color: verde en el mínimo, amarillo en el medio, rojo en el máximo. Unidad por confirmar. Se aplica en Matriz INGRESOS POR TRAMO HORARIO.
- **Filtro de página**: DIM_INGRESOS[SERVICIO] no en (vacío, 'ATENCION DOMICILIARIA', 'HOSPITALIZACION PARCIAL', 'QUIROFANO', 'SEXTO PISO', 'IMAGENES')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
