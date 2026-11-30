---
tablero: DASHBOARD GESTION
pagina: EGRESOS PROBABLES
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, FACT_EGRESOS_PROBABLES]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection97bc21dd9bc3b4c25756
---

# EGRESOS PROBABLES

## Propósito
Muestra los visuales Tarjeta EGRESOS PROBABLES, Tabla SERVICIO. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **FACT_EGRESOS_PROBABLES**: Origen: consulta SQL sobre FACT_EGRESOS_PROBABLES en la base DWSES (Import).

## Indicadores
- **EGRESOS PROBABLES**: Calcula el conteo de valores de la columna GPANOMCOM de FACT_EGRESOS_PROBABLES. Unidad: cantidad (conteo). Cálculo: COUNT(FACT_EGRESOS_PROBABLES[GPANOMCOM]).

## Visuales
- **Tarjeta EGRESOS PROBABLES**: Campos: EGRESOS PROBABLES (COUNT(FACT_EGRESOS_PROBABLES[GPANOMCOM]))
- **Tabla SERVICIO**: Campos: SERVICIO (FACT_EGRESOS_PROBABLES[HSUNOMBRE]), NOMBRE PACIENTE (FACT_EGRESOS_PROBABLES[GPANOMCOM]), CAMA (FACT_EGRESOS_PROBABLES[HCACODIGO]), FECHA PROBABLE EGRESO (FACT_EGRESOS_PROBABLES[FechaSalida])
- **Botones de navegación**: Un botón lleva a INICIO, «GENERAL» lleva a el marcador «EGR_GEN» (EGRESOS PROBABLES), «HOSPITALIZACIÓN» lleva a el marcador «EGR_HOS» (EGRESOS PROBABLES), «SEXTO PISO» lleva a el marcador «EGR_SEXTO» (EGRESOS PROBABLES), «OBSTETRICIA» lleva a el marcador «EGR_OBS» (EGRESOS PROBABLES) y «CUIDADO INTENSIVO» lleva a el marcador «EGR_UCI» (EGRESOS PROBABLES)

## Reglas de negocio
- **Filtro de página**: DIM_UNIDAD[HSUNOMBRE] en ('UCI NORTE', 'UNIDAD DE CUIDADO CRITICO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
