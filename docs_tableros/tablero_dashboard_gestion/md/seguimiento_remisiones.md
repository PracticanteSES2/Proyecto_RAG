---
tablero: DASHBOARD GESTION
pagina: SEGUIMIENTO REMISIONES
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, DIM_CAMAS_DIRECT, DIM_ESTADOS_ACEPTACION, DIM_ESTADO_REMISION, DIM_UNIDAD_DIRECT, FACT_CIRUGIAS_PROGRAMADAS, MEDICAMENTOS_DESABASTECIDOS, SEGUIMIENTO_REMISIONES]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection889e445809002096b700
---

# SEGUIMIENTO REMISIONES

## Propósito
Muestra los visuales Tabla INGRESO, Gráfico de anillos EPS, Gráfico de anillos SERVICIO. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_CAMAS_DIRECT**: Origen: consulta SQL sobre [DGempres10].[dbo].HPNDEFCAM, [DGempres10].[dbo].HPNSUBGRU en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_ESTADOS_ACEPTACION**: Origen: consulta SQL sobre DIM_ESTADOS_ACEPTACION en la base DWSES (Import).
- **DIM_ESTADO_REMISION**: Origen: consulta SQL sobre dim_estado_remision en la base DWSES (Import).
- **DIM_UNIDAD_DIRECT**: Origen: consulta SQL sobre [DGempres10].[dbo].HPNSUBGRU en la base DWSES (Import).
- **FACT_CIRUGIAS_PROGRAMADAS**: Origen: consulta SQL sobre FACT_CIRUGIAS_PROGRAMADAS en la base DWSES (Import).
- **MEDICAMENTOS_DESABASTECIDOS**: Origen: consulta SQL sobre planillausuario.dbo.DnSoliServicio_new, DGempres10.dbo.INNPRODUC en la base DWSES (DirectQuery). Condiciones SQL: INNPRODUC is not null; estadooid not in (4,5)
- **SEGUIMIENTO_REMISIONES**: Origen: consulta SQL sobre planillausuario.dbo.Con_SeguimientoRemisiones en la base DWSES (Import). Condiciones SQL: ((FechaIngreso BETWEEN CONVERT (DATETIME,GETDATE()-200,102) AND GETDATE())); EstadoOid = '1'; EstadosRecOid = 4.

## Indicadores
- **REMISIONES**: Calcula el conteo de valores distintos de la columna Ingreso de SEGUIMIENTO_REMISIONES. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(SEGUIMIENTO_REMISIONES[Ingreso]).

## Visuales
- **Tabla INGRESO**: Campos: INGRESO (SEGUIMIENTO_REMISIONES[Ingreso]), REMISIÓN (SEGUIMIENTO_REMISIONES[Remision]), CÉDULA (SEGUIMIENTO_REMISIONES[Cedula]), PACIENTE (SEGUIMIENTO_REMISIONES[Paciente]), EPS (SEGUIMIENTO_REMISIONES[EPS]), FECHA REMISIÓN (SEGUIMIENTO_REMISIONES[FECHA_REMISION]), SERVICIO (SEGUIMIENTO_REMISIONES[SERVICIO]), ESTADO TRÁMITE (SEGUIMIENTO_REMISIONES[ESTADO_TRAMITE])
- **Gráfico de anillos EPS**: Campos: EPS (SEGUIMIENTO_REMISIONES[EPS]), REMISIONES (DISTINCTCOUNT(SEGUIMIENTO_REMISIONES[Ingreso]))
- **Gráfico de anillos SERVICIO**: Campos: SERVICIO (SEGUIMIENTO_REMISIONES[SERVICIO]), REMISIONES (DISTINCTCOUNT(SEGUIMIENTO_REMISIONES[Ingreso]))
- **Segmentaciones**: Filtran la página por SEGUIMIENTO_REMISIONES[EPS] y DIM_UNIDAD_DIRECT[HSUNOMBRE].
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (DirectQuery, Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
