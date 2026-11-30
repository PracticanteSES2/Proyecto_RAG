---
tablero: DASHBOARD GESTION
pagina: REMISIONES
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_ASEGURADORA, DIM_CAMAS, DIM_ESTADOS_ACEPTACION, DIM_ESTADO_REMISION, FACT_CIRUGIAS_PROGRAMADAS, FACT_REMISION]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionc1bd659079603c99bf0a
---

# REMISIONES

## Propósito
Muestra los visuales Tarjeta CANTIDAD SOLICITUDES, Tarjeta SOLICITUDES ACEPTADAS, Medidor %ACEPTACIÓN, Gráfico combinado de líneas y columnas apiladas ASEGURADORA, Gráfico de anillos ESTADO. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **DIM_ASEGURADORA**: Origen: consulta SQL sobre dim_aseguradora en la base DWSES (Import).
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_ESTADOS_ACEPTACION**: Origen: consulta SQL sobre DIM_ESTADOS_ACEPTACION en la base DWSES (Import).
- **DIM_ESTADO_REMISION**: Origen: consulta SQL sobre dim_estado_remision en la base DWSES (Import).
- **FACT_CIRUGIAS_PROGRAMADAS**: Origen: consulta SQL sobre FACT_CIRUGIAS_PROGRAMADAS en la base DWSES (Import).
- **FACT_REMISION**: Origen: consulta SQL sobre fact_remision en la base DWSES (Import).

## Indicadores
- **CANTIDAD SOLICITUDES**: Calcula el conteo de valores de la columna OID de FACT_REMISION. Unidad: cantidad (conteo). Cálculo: COUNT(FACT_REMISION[OID]).
- **SOLICITUDES ACEPTADAS**: Calcula la suma de la columna ACEPTADO_R de FACT_REMISION. Unidad: por confirmar. Cálculo: SUM(FACT_REMISION[ACEPTADO_R]); FACT_REMISION[ACEPTADO_R] es una columna calculada: IF(FACT_REMISION[ESTADOOID]=1 || FACT_REMISION[ESTADOOID]=2,0,1).
- **%ACEPTACIÓN**: Muestra la medida [%ACEPTACIONR]. Calcula la división de la suma de la columna ACEPTADO_R de FACT_REMISION entre el conteo de valores de la columna OID de FACT_REMISION. Unidad: porcentaje (formato 0.00 %). Cálculo: FACT_REMISION[%ACEPTACIONR]; medida: SUM(FACT_REMISION[ACEPTADO_R])/COUNT(FACT_REMISION[OID]).
- **SOLICITUDES**: Calcula el conteo de valores distintos de la columna OID de FACT_REMISION. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(FACT_REMISION[OID]).

## Visuales
- **Tarjeta CANTIDAD SOLICITUDES**: Campos: CANTIDAD SOLICITUDES (COUNT(FACT_REMISION[OID]))
- **Tarjeta SOLICITUDES ACEPTADAS**: Campos: SOLICITUDES ACEPTADAS (SUM(FACT_REMISION[ACEPTADO_R]))
- **Medidor %ACEPTACIÓN**: Campos: %ACEPTACIÓN (FACT_REMISION[%ACEPTACIONR])
- **Gráfico combinado de líneas y columnas apiladas ASEGURADORA**: Campos: ASEGURADORA (DIM_ASEGURADORA[GDENOMBRE]), SOLICITUDES (COUNT(FACT_REMISION[OID]))
- **Gráfico de anillos ESTADO**: Campos: ESTADO (DIM_ESTADO_REMISION[NOMBRE]), SOLICITUDES (DISTINCTCOUNT(FACT_REMISION[OID]))
- **Botones de navegación**: Un botón lleva a INICIO y «COMPARATIVO POR SERVICIO» lleva a COMPARATIVO REMISIONES.

## Reglas de negocio
- **Filtro de página**: FACT_REMISION[FECHAREMISION] entre el día de ahora + 1 día(s) - 30 día(s) y hoy.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
