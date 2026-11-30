---
tablero: DASHBOARD GESTION
pagina: ORDEN HOSPITALIZACION
nombre_funcional: Por confirmar
bloque: Día
tablas: [DIM_ASEGURADORA, DIM_CAMAS, DIM_CAMAS_DIRECT, MEDICAMENTOS_DESABASTECIDOS, ORDEN_HOSPITALIZACION]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection45ee3bf1b2ccae461232
---

# ORDEN HOSPITALIZACION

## Propósito
Muestra los visuales Tarjeta ORDENES HOSPITALIZACIÓN, Tarjeta T MAX, Tabla CAMA OCUPADA. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **DIM_ASEGURADORA**: Origen: consulta SQL sobre dim_aseguradora en la base DWSES (Import).
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_CAMAS_DIRECT**: Origen: consulta SQL sobre [DGempres10].[dbo].HPNDEFCAM, [DGempres10].[dbo].HPNSUBGRU en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **MEDICAMENTOS_DESABASTECIDOS**: Origen: consulta SQL sobre planillausuario.dbo.DnSoliServicio_new, DGempres10.dbo.INNPRODUC en la base DWSES (DirectQuery). Condiciones SQL: INNPRODUC is not null; estadooid not in (4,5)
- **ORDEN_HOSPITALIZACION**: Origen: consulta SQL sobre PLANILLAUSUARIO.dbo.DnSoliServicio_new, DGempres10.dbo.ADNINGRESO, DGempres10.dbo.HPNESTANC, DGempres10.dbo.HPNDEFCAM, DGEMPRES10.DBO.GENPACIEN en la base DWSES (DirectQuery). Condiciones SQL: (A.EstadoOid IN (1, 2, 3)); (A.OidCatServicio = 188); (A.ServicioOid = 1); ….

## Indicadores
- **ORDENES HOSPITALIZACIÓN**: Calcula el conteo de valores distintos de la columna DOCUMENTO de ORDEN_HOSPITALIZACION. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(ORDEN_HOSPITALIZACION[DOCUMENTO]).
- **T MAX**: Muestra el valor de la columna ORDEN_HOSPITALIZACION[TIEMPO_ESPERA] (agregado con MAX, un valor por fila del visual). Unidad: la de la columna. Cálculo: MAX(ORDEN_HOSPITALIZACION[TIEMPO_ESPERA]).
- **TIEMPO**: Calcula la suma de la columna TIEMPO_ESPERA de ORDEN_HOSPITALIZACION. Unidad: horas (la columna se calcula en la consulta SQL con DATEDIFF). Cálculo: SUM(ORDEN_HOSPITALIZACION[TIEMPO_ESPERA]).

## Visuales
- **Tarjeta ORDENES HOSPITALIZACIÓN**: Campos: ORDENES HOSPITALIZACIÓN (DISTINCTCOUNT(ORDEN_HOSPITALIZACION[DOCUMENTO]))
- **Tarjeta T MAX**: Campos: T MAX (MAX(ORDEN_HOSPITALIZACION[TIEMPO_ESPERA]))
- **Tabla CAMA OCUPADA**: Campos: CAMA OCUPADA (ORDEN_HOSPITALIZACION[CAMA_OCUPADA]), DOCUMENTO (ORDEN_HOSPITALIZACION[DOCUMENTO]), NOMBRE (ORDEN_HOSPITALIZACION[NOMBRE]), TIEMPO (SUM(ORDEN_HOSPITALIZACION[TIEMPO_ESPERA])), CAMA ASIGNADA (ORDEN_HOSPITALIZACION[CAMA_ASIGNADA]), ASEGURADORA (DIM_ASEGURADORA[GDENOMBRE])
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día según el modo de las tablas de la página (DirectQuery, Import). Antes figuraba como Histórico.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
