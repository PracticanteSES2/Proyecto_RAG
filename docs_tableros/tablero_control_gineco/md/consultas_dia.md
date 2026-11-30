---
tablero: TABLERO CONTROL GINECO
pagina: CONSULTAS_DIA
nombre_funcional: Consultas del día: pacientes en espera de valoración y tiempos de admisión a consulta
bloque: Día
tablas: [CONSULTAS_DIA, ESPERA_VALORACION]
actualizado: 2026-11-30
version: 2
id_pagina: f02cf7f3d84b0ac0b2d8
---

# CONSULTAS_DIA

## Propósito
Lista las pacientes admitidas hoy que esperan valoración y las consultas de hoy con hora de admisión, hora de consulta, tiempo de espera y triage asignado. No se llega a ella con botones. Página oculta en el informe.

## Fuentes de datos
- **CONSULTAS_DIA**: Triages de hoy de las clasificaciones de triage 17 a 21 (sin UA) con admisión no anulada y su folio de consulta: horas de admisión y consulta y minutos entre ambas. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) =CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **ESPERA_VALORACION**: Admisiones de hoy de pacientes con triage de las clasificaciones 17 a 21 que aún no tienen folio de consulta, con los minutos desde la admisión hasta ahora. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: AB.ADNINGRESO = D.OID; (CAST(d.ainfecing AS date)=CAST(GETDATE() AS date)); C.HCNCLAURGTR IN(17,18,19,20,21); ….

## Indicadores
- **TIEMPO EN ESPERA**: Suma de los minutos desde la admisión hasta ahora de las pacientes que aún no tienen folio de consulta; en las tablas es el valor de cada paciente. Unidad: minutos. Cálculo: SUM(ESPERA_VALORACION[TIEMPO_ESPERA_CONSUL])
- **TIEMPO EN ESPERA (2)**: Suma de los minutos entre la admisión y el folio de consulta (valoración), de las consultas de hoy; en las tablas es el valor de cada paciente. Unidad: minutos. Cálculo: SUM(CONSULTAS_DIA[TIEMPO_ESPERA_CONS])

## Visuales
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (ESPERA_VALORACION[PACNUMDOC]), PACIENTE (ESPERA_VALORACION[GPANOMCOM]), TIEMPO EN ESPERA (SUM(ESPERA_VALORACION[TIEMPO_ESPERA_CONSUL])), TIPO TRIAGE (ESPERA_VALORACION[TIPO_TRIAGE])
- **Tabla DOCUMENTO1**: Campos: DOCUMENTO1 (CONSULTAS_DIA[DOCUMENTO]), PACIENTE (CONSULTAS_DIA[NOMBRE_COMP]), HORA ADMISION (CONSULTAS_DIA[HORA_ADMISION]), HORA CONSULTA (CONSULTAS_DIA[HORA_CONSULTA]), TIEMPO EN ESPERA (SUM(CONSULTAS_DIA[TIEMPO_ESPERA_CONS])), TRIAGE ASIGNADO (CONSULTAS_DIA[TIPO_TRIAGE])
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día porque la página muestra tablas del día (filtradas a la fecha de hoy en su consulta).
- **Sin botón de llegada**: Ninguna página tiene un botón que lleve a CONSULTAS_DIA; el botón de INICIO para valoraciones lleva a VALORACIONES.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
