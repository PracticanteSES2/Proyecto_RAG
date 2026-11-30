---
tablero: DASHBOARD GESTION
pagina: REINGRESOS
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, DIM_ESTADOS_ACEPTACION, DIM_ESTADO_REMISION, DIM_UNIDAD, FACT_CIRUGIAS_PROGRAMADAS, REINGRESOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionc345de26a432df1fc91b
---

# REINGRESOS

## Propósito
Muestra los visuales Tarjeta REINGRESOS ÚLTIMOS 30 DÍAS, Tarjeta DÍAS PROMEDIO ENTRE INGRESOS, Tarjeta EGRESOS, Medidor %REINGRESO, Tabla INGRESO, Gráfico de anillos SERVICIO. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_ESTADOS_ACEPTACION**: Origen: consulta SQL sobre DIM_ESTADOS_ACEPTACION en la base DWSES (Import).
- **DIM_ESTADO_REMISION**: Origen: consulta SQL sobre dim_estado_remision en la base DWSES (Import).
- **DIM_UNIDAD**: Origen: consulta SQL sobre DIM_UNIDAD en la base DWSES (Import).
- **FACT_CIRUGIAS_PROGRAMADAS**: Origen: consulta SQL sobre FACT_CIRUGIAS_PROGRAMADAS en la base DWSES (Import).
- **REINGRESOS**: Origen: consulta SQL sobre DIM_INGRESO, DIM_EGRESO, DIM_EPICRI, DIM_PACIENTES, DIM_CAMAS en la base DWSES (Import). Condiciones SQL: CAST(AINFECING AS DATE) BETWEEN CAST(GETDATE()-30 AS DATE) AND CAST(GETDATE() AS DATE); AEEGRCORCU <>'1'.

## Indicadores
- **REINGRESOS ÚLTIMOS 30 DÍAS**: Calcula el conteo de valores de la columna GENPACIEN de REINGRESOS. Unidad: cantidad (conteo). Cálculo: COUNT(REINGRESOS[GENPACIEN]).
- **DÍAS PROMEDIO ENTRE INGRESOS**: Calcula el promedio de la columna DIAS_ENTRE_INGRESOS de REINGRESOS. Unidad: por confirmar. Cálculo: AVERAGE(REINGRESOS[DIAS_ENTRE_INGRESOS]).
- **EGRESOS**: Calcula el conteo de valores distintos de la columna EPICRISIS de REINGRESOS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(REINGRESOS[EPICRISIS]).
- **%REINGRESO**: Muestra la medida [%REINGRESO]. Calcula la división de la suma de la columna REING de REINGRESOS entre el conteo de valores distintos de la columna EPICRISIS de REINGRESOS. Unidad: porcentaje (formato 0.00 %). Cálculo: REINGRESOS[%REINGRESO]; medida: SUM(REINGRESOS[REING])/DISTINCTCOUNT(REINGRESOS[EPICRISIS]).
- **DÍAS ENTRE INGRESOS**: Calcula la suma de la columna DIAS_ENTRE_INGRESOS de REINGRESOS. Unidad: por confirmar. Cálculo: SUM(REINGRESOS[DIAS_ENTRE_INGRESOS]).
- **REINGRESOS**: Calcula la suma de la columna REING de REINGRESOS. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(REINGRESOS[REING]); REINGRESOS[REING] es una columna calculada: IF(REINGRESOS[VALIDACION_REINGRESO]="REINGRESO",1,0).

## Visuales
- **Tarjeta REINGRESOS ÚLTIMOS 30 DÍAS**: Campos: REINGRESOS ÚLTIMOS 30 DÍAS (COUNT(REINGRESOS[GENPACIEN])). Filtros: REINGRESOS[VALIDACION_REINGRESO] = 'REINGRESO'; REINGRESOS[FECHA_EGRESO] no está vacío.
- **Tarjeta DÍAS PROMEDIO ENTRE INGRESOS**: Campos: DÍAS PROMEDIO ENTRE INGRESOS (AVERAGE(REINGRESOS[DIAS_ENTRE_INGRESOS])). Filtros: REINGRESOS[VALIDACION_REINGRESO] = 'REINGRESO'; REINGRESOS[FECHA_EGRESO] no está vacío.
- **Tarjeta EGRESOS**: Campos: EGRESOS (DISTINCTCOUNT(REINGRESOS[EPICRISIS])). Filtros: REINGRESOS[FECHA_EGRESO] no está vacío.
- **Medidor %REINGRESO**: Campos: %REINGRESO (REINGRESOS[%REINGRESO]). Filtros: REINGRESOS[FECHA_EGRESO] no está vacío.
- **Tabla INGRESO**: Campos: INGRESO (REINGRESOS[INGRESO]), NOMBRE PACIENTE (REINGRESOS[GPANOMCOM]), DÍAS ENTRE INGRESOS (SUM(REINGRESOS[DIAS_ENTRE_INGRESOS])). Filtros: REINGRESOS[VALIDACION_REINGRESO] = 'REINGRESO'; REINGRESOS[FECHA_EGRESO] no está vacío.
- **Gráfico de anillos SERVICIO**: Campos: SERVICIO (DIM_UNIDAD[HSUNOMBRE]), REINGRESOS (SUM(REINGRESOS[REING])). Filtros: REINGRESOS[REING] = 1.
- **Botones de navegación**: Un botón lleva a INICIO, «GENERAL» lleva a el marcador «REINGRESOS_GENERAL» (REINGRESOS), «HOSPITALIZACIÓN» lleva a el marcador «REINGRESOS_HOSP» (REINGRESOS), «SEXTO PISO» lleva a el marcador «REINGRESO_SEXTO» (REINGRESOS), «OBSTETRICIA» lleva a el marcador «REINGRESO_OBS» (REINGRESOS) y «CUIDADO INTENSIVO» lleva a el marcador «REINGRESO_UCI» (REINGRESOS)

## Reglas de negocio
- **Filtro de página**: DIM_UNIDAD[HSUNOMBRE] en ('CUARTO PISO NORTE', 'CUARTO PISO SUR', 'CUIDADO ESPECIAL', 'HOSPITALIZACION NEONATOS', 'OBSTETRICIA', 'QUINTO PISO NORTE', 'QUINTO PISO SUR', 'SEGUNDO PISO SUR', 'SEXTO PISO', 'UCI NORTE', 'UNIDAD DE CUIDADO CRITICO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
