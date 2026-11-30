---
tablero: DASHBOARD GESTION
pagina: SOLICITUD/ASIGNACION
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_UNIDAD, FACT_SOLICITUD_CAMAS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection8ffd9d6ede9c3346ce09
---

# SOLICITUD/ASIGNACION

## Propósito
Muestra los visuales Tarjeta NÚMERO SOLICITUDES, Tarjeta ASIGNADAS, Tarjeta TIEMPO PROMEDIO DE ASIGNACIÓN (MINUTOS), Embudo SERVICIO. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **DIM_UNIDAD**: Origen: consulta SQL sobre DIM_UNIDAD en la base DWSES (Import).
- **FACT_SOLICITUD_CAMAS**: Origen: consulta SQL sobre fact_solicitud_cama en la base DWSES (Import).

## Indicadores
- **NÚMERO SOLICITUDES**: Calcula el conteo de valores distintos de la columna oid de FACT_SOLICITUD_CAMAS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(FACT_SOLICITUD_CAMAS[oid]).
- **ASIGNADAS**: Calcula la suma de la columna ASIGNADA de FACT_SOLICITUD_CAMAS. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(FACT_SOLICITUD_CAMAS[ASIGNADA]); FACT_SOLICITUD_CAMAS[ASIGNADA] es una columna calculada: IF(AND(FACT_SOLICITUD_CAMAS[estadooid]=3 || FACT_SOLICITUD_CAMAS[estadooid]=4,NOT(ISBLANK(FACT_SOLICITUD_CAMAS[camaoid]))),1,0).
- **TIEMPO PROMEDIO DE ASIGNACIÓN (MINUTOS)**: Calcula el promedio de la columna TIEMPO_ASIGNACION de FACT_SOLICITUD_CAMAS. Unidad: minutos. Cálculo: AVERAGE(FACT_SOLICITUD_CAMAS[TIEMPO_ASIGNACION]); FACT_SOLICITUD_CAMAS[TIEMPO_ASIGNACION] es una columna calculada: DATEDIFF(FACT_SOLICITUD_CAMAS[ssfechac],FACT_SOLICITUD_CAMAS[fecasigcama],MINUTE).

## Visuales
- **Tarjeta NÚMERO SOLICITUDES**: Campos: NÚMERO SOLICITUDES (DISTINCTCOUNT(FACT_SOLICITUD_CAMAS[oid]))
- **Tarjeta ASIGNADAS**: Campos: ASIGNADAS (SUM(FACT_SOLICITUD_CAMAS[ASIGNADA])). Filtros: FACT_SOLICITUD_CAMAS[camaoid] no está vacío.
- **Tarjeta TIEMPO PROMEDIO DE ASIGNACIÓN (MINUTOS)**: Campos: TIEMPO PROMEDIO DE ASIGNACIÓN (MINUTOS) (AVERAGE(FACT_SOLICITUD_CAMAS[TIEMPO_ASIGNACION]))
- **Embudo SERVICIO**: Campos: SERVICIO (DIM_UNIDAD[HSUNOMBRE]), TIEMPO PROMEDIO DE ASIGNACIÓN (AVERAGE(FACT_SOLICITUD_CAMAS[TIEMPO_ASIGNACION]))
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Filtro de página**: DIM_UNIDAD[HSUNOMBRE] en ('CUARTO PISO NORTE', 'CUARTO PISO SUR', 'CUIDADO ESPECIAL', 'HOSPITALIZACION NEONATOS', 'OBSTETRICIA', 'QUINTO PISO NORTE', 'QUINTO PISO SUR', 'QUIROFANO', 'SEGUNDO PISO SUR', 'SEXTO PISO', 'UCI NORTE', 'URGENCIAS')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
