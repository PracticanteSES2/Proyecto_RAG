---
tablero: DASHBOARD GESTION
pagina: DETALLE ESPECIALIDAD
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, DIM_CAMAS_DIRECT, MEDICAMENTOS_DESABASTECIDOS, PACIENTES_X_ESPECIALIDAD]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection82ecdbc102650a5aa7c1
---

# DETALLE ESPECIALIDAD

## Propósito
Muestra los visuales Tarjeta PACIENTES, Tabla NOMBRE. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde PACIENTES POR ESPECIALIDAD.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_CAMAS_DIRECT**: Origen: consulta SQL sobre [DGempres10].[dbo].HPNDEFCAM, [DGempres10].[dbo].HPNSUBGRU en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **MEDICAMENTOS_DESABASTECIDOS**: Origen: consulta SQL sobre planillausuario.dbo.DnSoliServicio_new, DGempres10.dbo.INNPRODUC en la base DWSES (DirectQuery). Condiciones SQL: INNPRODUC is not null; estadooid not in (4,5)
- **PACIENTES_X_ESPECIALIDAD**: Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.setespecialidad, DGempres10.dbo.GENESPECI, PLANILLAUSUARIO.DBO.Et_ConsultaGrl en la base DWSES (Import).

## Indicadores
- **PACIENTES**: Calcula el conteo de valores distintos de la columna DOCUMENTO de PACIENTES_X_ESPECIALIDAD. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(PACIENTES_X_ESPECIALIDAD[DOCUMENTO]).

## Visuales
- **Tarjeta PACIENTES**: Campos: PACIENTES (DISTINCTCOUNT(PACIENTES_X_ESPECIALIDAD[DOCUMENTO]))
- **Tabla NOMBRE**: Campos: NOMBRE (PACIENTES_X_ESPECIALIDAD[NOMBRE]), DOCUMENTO (PACIENTES_X_ESPECIALIDAD[DOCUMENTO]), ESPECIALIDAD (PACIENTES_X_ESPECIALIDAD[ESPECIALIDAD]), CAMA (PACIENTES_X_ESPECIALIDAD[CAMA]), SERVICIO (PACIENTES_X_ESPECIALIDAD[SERVICIO]), ASEGURADORA (PACIENTES_X_ESPECIALIDAD[ASEGURADORA])
- **Segmentaciones**: Filtran la página por PACIENTES_X_ESPECIALIDAD[ASEGURADORA] y PACIENTES_X_ESPECIALIDAD[ESPECIALIDAD].
- **Botones de navegación**: Un botón lleva a PACIENTES POR ESPECIALIDAD.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (DirectQuery, Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
