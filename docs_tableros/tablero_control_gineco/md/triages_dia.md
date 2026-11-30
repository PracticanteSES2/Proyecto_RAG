---
tablero: TABLERO CONTROL GINECO
pagina: TRIAGES_DIA
nombre_funcional: Triages del día: pacientes en espera de triage y tiempos de triage de hoy
bloque: Día
tablas: [TRIAGES DIA, TRIAGES PENDIENTES]
actualizado: 2026-11-30
version: 2
id_pagina: 8d91a56b4863b7839000
---

# TRIAGES_DIA

## Propósito
Lista los turnos pendientes de triage con su tiempo de espera y los triages de hoy con la hora de llegada, la hora del triage y el tiempo de espera, con semáforo de oportunidad de 0-15, 16-30 y 31 o más minutos. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **TRIAGES DIA**: Triages de hoy de las clasificaciones de triage 17 a 21 (sin UA), con llegada, hora del triage, clasificación y aseguradora. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.OID IN (17,18,19,20,21)
- **TRIAGES PENDIENTES**: Turnos del digiturno de los consultorios de triage 5 y 6 pendientes de triage (estado 0), con los minutos de espera desde el turno hasta ahora. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: B.HCCESTADO=0; b.hcnconcotri in (5,6)

## Indicadores
- **TIEMPO EN ESPERA**: Suma de los minutos desde el turno del digiturno hasta ahora de las pacientes pendientes de triage; en las tablas es el valor de cada paciente. Unidad: minutos. Cálculo: SUM(TRIAGES PENDIENTES[TIEMPO_MAX_ESPERA_PAC])

## Visuales
- **Cuadro de texto OPORTUNIDAD EN LA ATENCIÓN | 0-15 MINUTOS / 16-30 MINUTOS /…**: Texto: «OPORTUNIDAD EN LA ATENCIÓN | 0-15 MINUTOS / 16-30 MINUTOS / 31 MINUTOS O MÁS»
- **Tabla TURNO**: Campos: TURNO (TRIAGES PENDIENTES[TURNO]), PACIENTE (TRIAGES PENDIENTES[Paciente]), TIEMPO EN ESPERA (SUM(TRIAGES PENDIENTES[TIEMPO_MAX_ESPERA_PAC])). Con semáforo en TIEMPO EN ESPERA.
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (TRIAGES DIA[GPADOCUME]), PACIENTE (TRIAGES DIA[NOMBRE_COMP]), HORA LLEGADA (TRIAGES DIA[HORA_LLEGADA]), HORA TRIAGE (TRIAGES DIA[HORA_TRIAGE]), TIEMPO DE ESPERA (TRIAGES DIA[TIEMPO_PARA_TRIAGE_DIA]). Con semáforo en TIEMPO DE ESPERA.
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Semáforo TIEMPO EN ESPERA**: Verde de 0 a 15, amarillo más de 15 y hasta 30 y rojo más de 30. Unidad: minutos. Se aplica en Tabla TURNO.
- **Semáforo TIEMPO DE ESPERA**: Verde de 0 a 15, amarillo más de 15 y hasta 30 y rojo más de 30. Unidad: minutos. Se aplica en Tabla DOCUMENTO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día porque la página muestra tablas del día (filtradas a la fecha de hoy en su consulta).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
