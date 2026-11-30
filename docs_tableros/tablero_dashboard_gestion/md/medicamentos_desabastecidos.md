---
tablero: DASHBOARD GESTION
pagina: MEDICAMENTOS DESABASTECIDOS
nombre_funcional: Por confirmar
bloque: Día
tablas: [DIM_CAMAS, DIM_CAMAS_DIRECT, DIM_ESTADOS_ACEPTACION, DIM_ESTADO_REMISION, FACT_CIRUGIAS_PROGRAMADAS, MEDICAMENTOS_DESABASTECIDOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection4a8d4d705a32c18c0a70
---

# MEDICAMENTOS DESABASTECIDOS

## Propósito
Muestra los visuales Tabla INSUMO/MEDICAMENTO, Gráfico de anillos TIPO. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_CAMAS_DIRECT**: Origen: consulta SQL sobre [DGempres10].[dbo].HPNDEFCAM, [DGempres10].[dbo].HPNSUBGRU en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_ESTADOS_ACEPTACION**: Origen: consulta SQL sobre DIM_ESTADOS_ACEPTACION en la base DWSES (Import).
- **DIM_ESTADO_REMISION**: Origen: consulta SQL sobre dim_estado_remision en la base DWSES (Import).
- **FACT_CIRUGIAS_PROGRAMADAS**: Origen: consulta SQL sobre FACT_CIRUGIAS_PROGRAMADAS en la base DWSES (Import).
- **MEDICAMENTOS_DESABASTECIDOS**: Origen: consulta SQL sobre planillausuario.dbo.DnSoliServicio_new, DGempres10.dbo.INNPRODUC en la base DWSES (DirectQuery). Condiciones SQL: INNPRODUC is not null; estadooid not in (4,5)

## Indicadores
- **CANTIDAD**: Calcula el conteo de valores distintos de la columna nombre de MEDICAMENTOS_DESABASTECIDOS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(MEDICAMENTOS_DESABASTECIDOS[nombre]).

## Visuales
- **Tabla INSUMO/MEDICAMENTO**: Campos: INSUMO/MEDICAMENTO (MEDICAMENTOS_DESABASTECIDOS[nombre]), FECHA REGISTRO (MEDICAMENTOS_DESABASTECIDOS[SsFechaC])
- **Gráfico de anillos TIPO**: Campos: TIPO (MEDICAMENTOS_DESABASTECIDOS[TIPO]), CANTIDAD (DISTINCTCOUNT(MEDICAMENTOS_DESABASTECIDOS[nombre]))
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día según el modo de las tablas de la página (DirectQuery, Import). Antes figuraba como Histórico.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
