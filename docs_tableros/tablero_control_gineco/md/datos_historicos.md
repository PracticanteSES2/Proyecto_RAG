---
tablero: TABLERO CONTROL GINECO
pagina: DATOS HISTORICOS
nombre_funcional: Datos históricos: tiempos promedio mensuales de triage, ingreso y valoración
bloque: Histórico
tablas: [CALENDARIO, HISTORICO_CONSULTAS, HISTORICO_INGRESOS, HISTORICO_TRIAGES]
actualizado: 2026-11-30
version: 2
id_pagina: b19e2309d9d5041e075b
---

# DATOS HISTORICOS

## Propósito
Muestra los tiempos promedio históricos de espera para triage, ingreso y valoración (en minutos) y su evolución mensual por año, con segmentadores de año, mes y día y botones a cada página histórica. Página oculta en el informe; se llega desde INICIO, TRIAGES HISTORICO, INGRESOS HISTORICO, SALA GENERAL HISTORICO, MAPA DE CALOR TRIAGES, CUIDADO CRITICO HISTORICO, PARTOS, HISTORICO VALORACIONES y EGRESOS_HIST.

## Fuentes de datos
- **CALENDARIO**: Calendario diario del 01/01/2024 a hoy; filtra las tablas históricas por su FECHA. Tabla calculada con DAX: CALENDAR("2024-01-01",TODAY())
- **HISTORICO_CONSULTAS**: Triages desde el 01/01/2024 de las clasificaciones de triage 17 a 21 (sin UA) con admisión no anulada y su folio de consulta: horas de admisión y consulta y minutos entre ambas. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2024-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **HISTORICO_INGRESOS**: Admisiones desde el 01/01/2024 de pacientes con triage de las clasificaciones 17 a 21, con horas de triage y admisión y los minutos entre ambas. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CAST(B.AINFECING AS DATE) BETWEEN '2024-01-01' AND CAST(GETDATE() AS DATE); A.HCNCLAURGTR IN (17,18,19,20,21)
- **HISTORICO_TRIAGES**: Triages desde el 01/01/2024 de las clasificaciones de triage 17 a 21 (sin UA), con llegada, hora del triage, clasificación, aseguradora y día de la semana. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2024-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.OID IN (17,18,19,20,21)

## Indicadores
- **TIEMPO PROMEDIO TRIAGE**: Promedio de los minutos entre el turno del digiturno y el triage. Unidad: minutos. Cálculo: AVERAGE(HISTORICO_TRIAGES[MIN])
- **TIEMPO PROMEDIO INGRESO**: Promedio de los minutos entre el triage y la admisión. Unidad: minutos. Cálculo: AVERAGE(HISTORICO_INGRESOS[TIEMPO_ESPERA])
- **TIEMPO PROMEDIO VALORACIÓN**: Promedio de los minutos entre la admisión y el folio de consulta (valoración). Unidad: minutos. Cálculo: AVERAGE(HISTORICO_CONSULTAS[TIEMPO_ESPERA_CONS])

## Visuales
- **Tarjeta TIEMPO PROMEDIO TRIAGE**: Campos: TIEMPO PROMEDIO TRIAGE (AVERAGE(HISTORICO_TRIAGES[MIN]))
- **Tarjeta TIEMPO PROMEDIO INGRESO**: Campos: TIEMPO PROMEDIO INGRESO (AVERAGE(HISTORICO_INGRESOS[TIEMPO_ESPERA]))
- **Tarjeta TIEMPO PROMEDIO VALORACIÓN**: Campos: TIEMPO PROMEDIO VALORACIÓN (AVERAGE(HISTORICO_CONSULTAS[TIEMPO_ESPERA_CONS]))
- **Gráfico de áreas Date Mes**: Campos: Date Mes (CALENDARIO[Date] (Mes)), Date Año (CALENDARIO[Date] (Año)), TIEMPO ESPERA TRIAGE (AVERAGE(HISTORICO_TRIAGES[MIN])), TIEMPO ESPERA INGRESO (AVERAGE(HISTORICO_INGRESOS[TIEMPO_ESPERA])), TIEMPO ESPERA VALORACIÓN (AVERAGE(HISTORICO_CONSULTAS[TIEMPO_ESPERA_CONS]))
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y CALENDARIO[Date] (Día)
- **Botones de navegación**: Un botón lleva a INICIO, «TRIAGES» lleva a TRIAGES HISTORICO, «INGRESOS» lleva a INGRESOS HISTORICO, «VALORACIONES» lleva a HISTORICO VALORACIONES, «SALA GENERAL» lleva a SALA GENERAL HISTORICO, «CUIDADO CRÍTICO» lleva a CUIDADO CRITICO HISTORICO, «TRABAJO DE PARTO» lleva a PARTOS y «EGRESOS» lleva a EGRESOS_HIST.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
