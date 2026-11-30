---
tablero: DASHBOARD GESTION
pagina: SOLICITUDES CAMA
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_ASEGURADORA, DIM_CAMAS, DIM_PACIENTE, DIM_UNIDAD, FACT_SOLICITUD_CAMAS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionabd83686e97c717a3b77
---

# SOLICITUDES CAMA

## Propósito
Muestra los visuales Tarjeta NÚMERO SOLICITUDES, Tarjeta HOMBRES, Tarjeta MUJERES, Tabla ID SOLICITUD. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **DIM_ASEGURADORA**: Origen: consulta SQL sobre dim_aseguradora en la base DWSES (Import).
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_PACIENTE**: Origen: consulta SQL sobre DIM_PACIENTES en la base DWSES (Import).
- **DIM_UNIDAD**: Origen: consulta SQL sobre DIM_UNIDAD en la base DWSES (Import).
- **FACT_SOLICITUD_CAMAS**: Origen: consulta SQL sobre fact_solicitud_cama en la base DWSES (Import).

## Indicadores
- **NÚMERO SOLICITUDES**: Calcula el conteo de valores distintos de la columna oid de FACT_SOLICITUD_CAMAS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(FACT_SOLICITUD_CAMAS[oid]).
- **HOMBRES**: Calcula la suma de la columna HOMBRES de DIM_PACIENTE. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(DIM_PACIENTE[HOMBRES]); DIM_PACIENTE[HOMBRES] es una columna calculada: IF(DIM_PACIENTE[GPASEXPAC]=1,1,0).
- **MUJERES**: Calcula la suma de la columna MUJERES de DIM_PACIENTE. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(DIM_PACIENTE[MUJERES]); DIM_PACIENTE[MUJERES] es una columna calculada: IF(DIM_PACIENTE[GPASEXPAC]=2,1,0).

## Visuales
- **Tarjeta NÚMERO SOLICITUDES**: Campos: NÚMERO SOLICITUDES (DISTINCTCOUNT(FACT_SOLICITUD_CAMAS[oid])). Filtros: FACT_SOLICITUD_CAMAS[camaoid] está vacío; FACT_SOLICITUD_CAMAS[estadooid] en (2, 3); FACT_SOLICITUD_CAMAS[ssfechafin] está vacío.
- **Tarjeta HOMBRES**: Campos: HOMBRES (SUM(DIM_PACIENTE[HOMBRES])). Filtros: FACT_SOLICITUD_CAMAS[camaoid] está vacío; FACT_SOLICITUD_CAMAS[estadooid] en (2, 3); FACT_SOLICITUD_CAMAS[ssfechafin] está vacío.
- **Tarjeta MUJERES**: Campos: MUJERES (SUM(DIM_PACIENTE[MUJERES])). Filtros: FACT_SOLICITUD_CAMAS[camaoid] está vacío; FACT_SOLICITUD_CAMAS[estadooid] en (2, 3); FACT_SOLICITUD_CAMAS[ssfechafin] está vacío.
- **Tabla ID SOLICITUD**: Campos: ID SOLICITUD (FACT_SOLICITUD_CAMAS[oid]), NOMBRE PACIENTE (DIM_PACIENTE[GPANOMCOM]), EPS (DIM_ASEGURADORA[GDENOMBRE]), SERVICIO (DIM_UNIDAD[HSUNOMBRE]), FECHA DE CIERRE SOLICITIUD (FACT_SOLICITUD_CAMAS[ssfechafin]), RESPUESTA (FACT_SOLICITUD_CAMAS[RESPUESTA]), CAMA ASIGNADA (FACT_SOLICITUD_CAMAS[HCACODIGO]). Filtros: FACT_SOLICITUD_CAMAS[HCACODIGO] está vacío; FACT_SOLICITUD_CAMAS[estadooid] en (2, 3). Con semáforo en RESPUESTA.
- **Segmentaciones**: Filtran la página por DIM_PACIENTE[GENERO].
- **Botones de navegación**: Un botón lleva a INICIO, «GENERAL» lleva a el marcador «SOLIC_GEN» (SOLICITUDES CAMA), «HOSPITALIZACIÓN» lleva a el marcador «SOLIC_HOS» (SOLICITUDES CAMA), «URGENCIAS» lleva a el marcador «SOLIC_URG» (SOLICITUDES CAMA), «SEXTO PISO» lleva a el marcador «SOLIC_SEXTO» (SOLICITUDES CAMA), «OBSTETRICIA» lleva a el marcador «SOLIC_OBS» (SOLICITUDES CAMA), «CUIDADO INTENSIVO» lleva a el marcador «SOLIC_UCI» (SOLICITUDES CAMA) y «QUIRÓFANO» lleva a el marcador «SOLIC_QUIROFANO» (SOLICITUDES CAMA)

## Reglas de negocio
- **Semáforo RESPUESTA**: Rojo MIN(FACT_SOLICITUD_CAMAS[RESPUESTA]) ≠ 'ASIGNADA' y verde MIN(FACT_SOLICITUD_CAMAS[RESPUESTA]) = 'ASIGNADA'. Unidad por confirmar. Se aplica en Tabla ID SOLICITUD.
- **Filtro de página**: DIM_UNIDAD[HSUNOMBRE] = 'QUIROFANO'.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
