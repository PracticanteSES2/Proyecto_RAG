---
tablero: TABLERO CONTROL GINECO
pagina: VALORACIONES
nombre_funcional: Valoraciones del día por triage II-G y III-G: espera y tiempos de admisión a consulta
bloque: Día
tablas: [CONSULTAS_DIA, ESPERA_VALORACION]
actualizado: 2026-11-30
version: 2
id_pagina: 59fe2bc81ced871c1c45
---

# VALORACIONES

## Propósito
Separa por triage II-G y III-G las pacientes admitidas hoy que esperan valoración y las ya valoradas, con su tiempo de espera desde la admisión y semáforos de oportunidad (triage II: 0-15, 16-60 y 61 o más minutos; triage III: 0-60, 61-90 y 91 o más minutos). Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **CONSULTAS_DIA**: Triages de hoy de las clasificaciones de triage 17 a 21 (sin UA) con admisión no anulada y su folio de consulta: horas de admisión y consulta y minutos entre ambas. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) =CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **ESPERA_VALORACION**: Admisiones de hoy de pacientes con triage de las clasificaciones 17 a 21 que aún no tienen folio de consulta, con los minutos desde la admisión hasta ahora. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: AB.ADNINGRESO = D.OID; (CAST(d.ainfecing AS date)=CAST(GETDATE() AS date)); C.HCNCLAURGTR IN(17,18,19,20,21); ….

## Indicadores
- **TIEMPO EN ESPERA**: Suma de los minutos desde la admisión hasta ahora de las pacientes que aún no tienen folio de consulta; en las tablas es el valor de cada paciente. Unidad: minutos. Cálculo: SUM(ESPERA_VALORACION[TIEMPO_ESPERA_CONSUL])
- **TEIMPO EN ESPERA**: Suma de los minutos entre la admisión y el folio de consulta (valoración), de las consultas de hoy; en las tablas es el valor de cada paciente. Unidad: minutos. Cálculo: SUM(CONSULTAS_DIA[TIEMPO_ESPERA_CONS])

## Visuales
- **Cuadro de texto OPORTUNIDAD EN LA ATENCIÓN TRIAGE II | 0-15 MINUTOS / 16-60…**: Texto: «OPORTUNIDAD EN LA ATENCIÓN TRIAGE II | 0-15 MINUTOS / 16-60 MINUTOS / 61 MINUTOS O MÁS»
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (ESPERA_VALORACION[PACNUMDOC]), PACIENTE (ESPERA_VALORACION[GPANOMCOM]), TIEMPO EN ESPERA (SUM(ESPERA_VALORACION[TIEMPO_ESPERA_CONSUL])), TRIAGE ASIGNADO (ESPERA_VALORACION[HCCODIGO]). Filtros: ESPERA_VALORACION[HCCODIGO] = 'II-G'. Con semáforo en TIEMPO EN ESPERA.
- **Tabla DOCUMENTO (2)**: Campos: DOCUMENTO (CONSULTAS_DIA[DOCUMENTO]), PACIENTE (CONSULTAS_DIA[NOMBRE_COMP]), TEIMPO EN ESPERA (SUM(CONSULTAS_DIA[TIEMPO_ESPERA_CONS])), TRIAGE ASIGNADO (CONSULTAS_DIA[HCCODIGO]). Filtros: CONSULTAS_DIA[HCCODIGO] = 'II-G'. Con semáforo en TEIMPO EN ESPERA.
- **Cuadro de texto OPORTUNIDAD EN LA ATENCIÓN TRIAGE III | 0-60 MINUTOS / 61-9…**: Texto: «OPORTUNIDAD EN LA ATENCIÓN TRIAGE III | 0-60 MINUTOS / 61-90 MINUTOS / 91 MINUTOS O MÁS»
- **Tabla DOCUMENTO (3)**: Campos: DOCUMENTO (ESPERA_VALORACION[PACNUMDOC]), PACIENTE (ESPERA_VALORACION[GPANOMCOM]), TIEMPO EN ESPERA (SUM(ESPERA_VALORACION[TIEMPO_ESPERA_CONSUL])), TRIAGE ASIGNADO (ESPERA_VALORACION[HCCODIGO]). Filtros: ESPERA_VALORACION[HCCODIGO] = 'III-G'. Con semáforo en TIEMPO EN ESPERA.
- **Tabla DOCUMENTO (4)**: Campos: DOCUMENTO (CONSULTAS_DIA[DOCUMENTO]), PACIENTE (CONSULTAS_DIA[NOMBRE_COMP]), TEIMPO EN ESPERA (SUM(CONSULTAS_DIA[TIEMPO_ESPERA_CONS])), TRIAGE ASIGNADO (CONSULTAS_DIA[HCCODIGO]). Filtros: CONSULTAS_DIA[HCCODIGO] = 'III-G'. Con semáforo en TEIMPO EN ESPERA.
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Semáforo TIEMPO EN ESPERA**: Verde de 0 a 15, amarillo más de 15 y hasta 60 y rojo más de 60. Unidad: minutos. Se aplica en Tabla DOCUMENTO.
- **Semáforo TEIMPO EN ESPERA**: Verde de 0 a 15, amarillo más de 16 y hasta 60 y rojo más de 60. Unidad: minutos. Se aplica en Tabla DOCUMENTO.
- **Semáforo TIEMPO EN ESPERA (2)**: Verde de 0 a 60, amarillo más de 60 y hasta 90 y rojo más de 90. Unidad: minutos. Se aplica en Tabla DOCUMENTO.
- **Semáforo TEIMPO EN ESPERA (2)**: Verde de 0 a 60, amarillo más de 60 y hasta 90 y rojo más de 90. Unidad: minutos. Se aplica en Tabla DOCUMENTO.

## Observaciones
- **Huecos en el semáforo TEIMPO EN ESPERA**: Los valores 16 quedan sin color. Por confirmar si es intencional.
- **Bloque deducido**: Se asignó el bloque Día porque la página muestra tablas del día (filtradas a la fecha de hoy en su consulta).
- **Nombre TEIMPO**: Algunas columnas se llaman «TEIMPO EN ESPERA» en el PBIP (error de digitación de TIEMPO).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
