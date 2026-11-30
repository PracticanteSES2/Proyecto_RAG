---
tablero: TABLERO CONTROL GINECO
pagina: INGRESOS_DIA
nombre_funcional: Admisiones del día: pacientes en espera de admisión y tiempos de triage a admisión
bloque: Día
tablas: [ESPERA_INGRESO, INGRESOS_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: b2777e0718b863a7a12a
---

# INGRESOS_DIA

## Propósito
Lista las pacientes con triage que esperan admisión y las admisiones de hoy con la hora del triage, la hora de admisión y el tiempo de espera, con semáforo de oportunidad de 0-10, 11-20 y 21 o más minutos. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **ESPERA_INGRESO**: Triages de las clasificaciones 17 a 21 sin admisión y sin confirmar, con los minutos desde el registro del triage hasta ahora. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: AINFECING IS NULL; HCNCLAURGTR IN (17,18,19,20,21); HCTCONFIR=0.
- **INGRESOS_DIA**: Admisiones de hoy de pacientes con triage de las clasificaciones 17 a 21, con horas de triage y admisión y los minutos entre ambas. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: CAST(B.AINFECING AS DATE)= CAST(GETDATE() AS DATE); A.HCNCLAURGTR IN (17,18,19,20,21)

## Indicadores
- **TIEMPO EN ESPERA**: Suma de los minutos desde el registro del triage hasta ahora de las pacientes sin admisión; en las tablas es el valor de cada paciente. Unidad: minutos. Cálculo: SUM(ESPERA_INGRESO[TIEMPO_ESPERA_ADMI])
- **TIEMPO EN ESPERA (2)**: Suma de los minutos entre el triage y la admisión, de las admisiones de hoy; en las tablas es el valor de cada paciente. Unidad: minutos. Cálculo: SUM(INGRESOS_DIA[TIEMPO_ESPERA])

## Visuales
- **Cuadro de texto OPORTUNIDAD EN LA ATENCIÓN | 0-10 MINUTOS / 11-20 MINUTOS /…**: Texto: «OPORTUNIDAD EN LA ATENCIÓN | 0-10 MINUTOS / 11-20 MINUTOS / 21 MINUTOS O MÁS»
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (ESPERA_INGRESO[GPADOCUME]), PACIENTE (ESPERA_INGRESO[NOMBRE_COMP]), TIEMPO EN ESPERA (SUM(ESPERA_INGRESO[TIEMPO_ESPERA_ADMI])). Con semáforo en TIEMPO EN ESPERA.
- **Tabla DOCUMENTO (2)**: Campos: DOCUMENTO (INGRESOS_DIA[PACNUMDOC]), PACIENTE (INGRESOS_DIA[GPANOMCOM]), HORA TRIAGE (INGRESOS_DIA[HORA_TRIAGE]), HORA ADMISION (INGRESOS_DIA[HORA_ADMISION]), TIEMPO EN ESPERA (SUM(INGRESOS_DIA[TIEMPO_ESPERA])). Con semáforo en TIEMPO EN ESPERA.
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Semáforo TIEMPO EN ESPERA**: Verde de 0 a 10, amarillo más de 10 y hasta 20 y rojo más de 20. Unidad: minutos. Se aplica en Tabla DOCUMENTO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día porque la página muestra tablas del día (filtradas a la fecha de hoy en su consulta).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
