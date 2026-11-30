---
tablero: DASHBOARD GESTION
pagina: COMPARATIVO REMISIONES
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_ASEGURADORA, DIM_ESTADO_REMISION, DIM_SERVICIO_REMISION, FACT_REMISION]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection0d50db04f52e216bb44b
---

# COMPARATIVO REMISIONES

## Propósito
Muestra los visuales Tarjeta CANTIDAD SOLICITUDES, Tarjeta SOLICITUDES ACEPTADAS, Medidor %ACEPTACIÓN, Embudo SERVICIO. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde REMISIONES.

## Fuentes de datos
- **DIM_ASEGURADORA**: Origen: consulta SQL sobre dim_aseguradora en la base DWSES (Import).
- **DIM_ESTADO_REMISION**: Origen: consulta SQL sobre dim_estado_remision en la base DWSES (Import).
- **DIM_SERVICIO_REMISION**: Origen: consulta SQL sobre DIM_SERVICIO_REMISION en la base DWSES (Import).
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
- **Embudo SERVICIO**: Campos: SERVICIO (DIM_SERVICIO_REMISION[GASNOMBRE]), SOLICITUDES (DISTINCTCOUNT(FACT_REMISION[OID]))
- **Segmentaciones**: Filtran la página por DIM_ESTADO_REMISION[NOMBRE] y DIM_ASEGURADORA[GDENOMBRE].
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Filtro de página**: FACT_REMISION[FECHAREMISION] entre el día de ahora + 1 día(s) - 30 día(s) y hoy.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
