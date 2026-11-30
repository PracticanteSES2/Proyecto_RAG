---
tablero: DASHBOARD GESTION
pagina: PACIENTES POR ESPECIALIDAD
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, DIM_CAMAS_DIRECT, DIM_ESTADOS_ACEPTACION, DIM_ESTADO_REMISION, FACT_CIRUGIAS_PROGRAMADAS, MEDICAMENTOS_DESABASTECIDOS, PACIENTES_X_ESPECIALIDAD]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection2782260e31c3e4870a3d
---

# PACIENTES POR ESPECIALIDAD

## Propósito
Muestra los visuales Tarjeta PACIENTES, Tabla ESPECIALIDAD, Embudo ASEGURADORA. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO y DETALLE ESPECIALIDAD.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_CAMAS_DIRECT**: Origen: consulta SQL sobre [DGempres10].[dbo].HPNDEFCAM, [DGempres10].[dbo].HPNSUBGRU en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_ESTADOS_ACEPTACION**: Origen: consulta SQL sobre DIM_ESTADOS_ACEPTACION en la base DWSES (Import).
- **DIM_ESTADO_REMISION**: Origen: consulta SQL sobre dim_estado_remision en la base DWSES (Import).
- **FACT_CIRUGIAS_PROGRAMADAS**: Origen: consulta SQL sobre FACT_CIRUGIAS_PROGRAMADAS en la base DWSES (Import).
- **MEDICAMENTOS_DESABASTECIDOS**: Origen: consulta SQL sobre planillausuario.dbo.DnSoliServicio_new, DGempres10.dbo.INNPRODUC en la base DWSES (DirectQuery). Condiciones SQL: INNPRODUC is not null; estadooid not in (4,5)
- **PACIENTES_X_ESPECIALIDAD**: Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.setespecialidad, DGempres10.dbo.GENESPECI, PLANILLAUSUARIO.DBO.Et_ConsultaGrl en la base DWSES (Import).

## Indicadores
- **PACIENTES**: Calcula el conteo de valores distintos de la columna DOCUMENTO de PACIENTES_X_ESPECIALIDAD. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(PACIENTES_X_ESPECIALIDAD[DOCUMENTO]).

## Visuales
- **Tarjeta PACIENTES**: Campos: PACIENTES (DISTINCTCOUNT(PACIENTES_X_ESPECIALIDAD[DOCUMENTO]))
- **Tabla ESPECIALIDAD**: Campos: ESPECIALIDAD (PACIENTES_X_ESPECIALIDAD[ESPECIALIDAD]), CÉDULA (DISTINCTCOUNT(PACIENTES_X_ESPECIALIDAD[DOCUMENTO]))
- **Embudo ASEGURADORA**: Campos: ASEGURADORA (PACIENTES_X_ESPECIALIDAD[ASEGURADORA]), PACIENTES (DISTINCTCOUNT(PACIENTES_X_ESPECIALIDAD[DOCUMENTO]))
- **Segmentaciones**: Filtran la página por PACIENTES_X_ESPECIALIDAD[ASEGURADORA] y PACIENTES_X_ESPECIALIDAD[ESPECIALIDAD].
- **Botones de navegación**: Un botón lleva a INICIO y «DETALLE» lleva a DETALLE ESPECIALIDAD.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (DirectQuery, Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
