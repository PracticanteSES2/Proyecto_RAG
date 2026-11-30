---
tablero: DASHBOARD GESTION
pagina: CIRUGÍAS AGENDADAS
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, FACT_CIRUGIAS_PROGRAMADAS, FACT_SOLICITUD_CAMAS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionb9bf169d70eebe5bfccd
---

# CIRUGÍAS AGENDADAS

## Propósito
Muestra los visuales Tarjeta CANTIDAD CIRUGÍAS, Tarjeta CIRUGÍAS PROGRAMADAS, Tarjeta URGENCIA HOSPITALARIA DIFERIDA, Tabla NOMBRE PACIENTE, Gráfico de anillos TIPO INGRESO. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **FACT_CIRUGIAS_PROGRAMADAS**: Origen: consulta SQL sobre FACT_CIRUGIAS_PROGRAMADAS en la base DWSES (Import).
- **FACT_SOLICITUD_CAMAS**: Origen: consulta SQL sobre fact_solicitud_cama en la base DWSES (Import).

## Indicadores
- **CANTIDAD CIRUGÍAS**: Calcula el conteo de valores de la columna OIDQX de FACT_CIRUGIAS_PROGRAMADAS. Unidad: cantidad (conteo). Cálculo: COUNT(FACT_CIRUGIAS_PROGRAMADAS[OIDQX]).
- **CIRUGÍAS PROGRAMADAS**: Calcula el conteo de valores de la columna TIPO_INGRESO de FACT_CIRUGIAS_PROGRAMADAS. Unidad: cantidad (conteo). Cálculo: COUNT(FACT_CIRUGIAS_PROGRAMADAS[TIPO_INGRESO]).

## Visuales
- **Tarjeta CANTIDAD CIRUGÍAS**: Campos: CANTIDAD CIRUGÍAS (COUNT(FACT_CIRUGIAS_PROGRAMADAS[OIDQX]))
- **Tarjeta CIRUGÍAS PROGRAMADAS**: Campos: CIRUGÍAS PROGRAMADAS (COUNT(FACT_CIRUGIAS_PROGRAMADAS[TIPO_INGRESO])). Filtros: FACT_CIRUGIAS_PROGRAMADAS[TIPO_INGRESO] = 'CIRUGÍA PROGRAMADA'.
- **Tarjeta URGENCIA HOSPITALARIA DIFERIDA**: Campos: URGENCIA HOSPITALARIA DIFERIDA (COUNT(FACT_CIRUGIAS_PROGRAMADAS[TIPO_INGRESO])). Filtros: FACT_CIRUGIAS_PROGRAMADAS[TIPO_INGRESO] = 'URGENCIA HOSPITALARIA DIFERIDA'.
- **Tabla NOMBRE PACIENTE**: Campos: NOMBRE PACIENTE (FACT_CIRUGIAS_PROGRAMADAS[NOMBRE]), FECHA CIRUGÍA (FACT_CIRUGIAS_PROGRAMADAS[FECHA])
- **Gráfico de anillos TIPO INGRESO**: Campos: TIPO INGRESO (FACT_CIRUGIAS_PROGRAMADAS[TIPO_INGRESO]), Recuento de TIPO_INGRESO (COUNT(FACT_CIRUGIAS_PROGRAMADAS[TIPO_INGRESO]))
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
