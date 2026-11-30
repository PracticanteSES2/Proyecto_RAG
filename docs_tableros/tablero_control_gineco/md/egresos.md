---
tablero: TABLERO CONTROL GINECO
pagina: EGRESOS
nombre_funcional: Egresos del día: pacientes con indicación de salida y tiempos del folio de salida al egreso
bloque: Día
tablas: [EGRESOS_DIA, ESPERA_EGRESO, ESTADOS_HIST, ESTADO_ACTUAL]
actualizado: 2026-11-30
version: 2
id_pagina: bf2a8bdf3018013d8d2e
---

# EGRESOS

## Propósito
Lista las pacientes con indicación médica de salida y su tiempo de espera, y los egresos de hoy con la hora del folio de salida, la hora de salida y el tiempo para el egreso, con semáforo de oportunidad de 0-60, 61-90 y 91 o más minutos. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **EGRESOS_DIA**: Órdenes de salida no anuladas de hoy de la unidad 12 (AINURGCON = 0), con tiempos en minutos (estancia, asignación de cama y del folio de salida a la salida) y un validador que marca -1 los tiempos de egreso de 0 o menos o de más de 720 minutos. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….
- **ESPERA_EGRESO**: Pacientes del servicio 12 con un folio del área de servicio 2 que tiene indicación médica de salida (tipos 5 y 6), con los minutos desde ese folio hasta ahora. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: hcitipind in (5,6); fol.genareser=2; OIDSERVICIO = 12; ….
- **ESTADOS_HIST**: Estancias en camas del subgrupo 12 con ingreso a la cama desde el 01/01/2025, con estado según el código de cama, horas de estancia en la cama y FECHA = fecha de salida de la cama. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CAST(HESFECING AS DATE) BETWEEN '2025-01-01' AND CAST(GETDATE() AS DATE); B.HPNSUBGRU=12.
- **ESTADO_ACTUAL**: Camas del subgrupo 12 ocupadas ahora, con paciente, cama, estado según el código de cama (TP: TRABAJO DE PARTO; CRIT: CUIDADO CRITICO; otras: SALA GENERAL) y horas desde el ingreso a la cama. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: A.HPNSUBGRU=12; A.ADNINGRESO IS NOT NULL.

## Indicadores
- **TIEMPO EN ESPERA**: Suma de los minutos desde el folio con indicación de salida hasta ahora; en las tablas es el valor de cada paciente. Unidad: minutos. Cálculo: SUM(ESPERA_EGRESO[TIEMPO_PARA_EGRESO])
- **TIEMPO PARA EGRESO**: Suma de los minutos entre el folio de salida y la orden de salida, de los egresos de hoy; en las tablas es el valor de cada paciente. Unidad: minutos. Cálculo: SUM(EGRESOS_DIA[TIEMPO_EGRESO_OK])

## Visuales
- **Cuadro de texto OPORTUNIDAD EN LA ATENCIÓN | 0-60 MINUTOS / 61-90 MINUTOS /…**: Texto: «OPORTUNIDAD EN LA ATENCIÓN | 0-60 MINUTOS / 61-90 MINUTOS / 91 MINUTOS O MÁS»
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (ESPERA_EGRESO[PACNUMDOC]), PACIENTE (ESPERA_EGRESO[GPANOMCOM]), TIEMPO EN ESPERA (SUM(ESPERA_EGRESO[TIEMPO_PARA_EGRESO])). Filtros: ESTADO_ACTUAL[ESTADO] = 'TRABAJO DE PARTO'; ESTADO_ACTUAL[HESFECSAL] = vacío; SUM(ESPERA_EGRESO[TIEMPO_PARA_EGRESO]) <= 360. Con semáforo en TIEMPO EN ESPERA.
- **Tabla DOCUMENTO (2)**: Campos: DOCUMENTO (EGRESOS_DIA[DOCUMENTO]), PACIENTE (EGRESOS_DIA[PACIENTE]), HORA FOLIO SALIDA (EGRESOS_DIA[HORA_FOLIO_SALIDA]), HORA SALIDA (EGRESOS_DIA[HORA_SALIDA]), TIEMPO PARA EGRESO (SUM(EGRESOS_DIA[TIEMPO_EGRESO_OK])). Filtros: ESTADOS_HIST[ESTADO] = 'TRABAJO DE PARTO'; ESTADOS_HIST[FECHA] es hoy; EGRESOS_DIA[TIEMPO_EGRESO_OK] >= 0. Con semáforo en TIEMPO PARA EGRESO.
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Semáforo TIEMPO EN ESPERA**: Verde desde 0 y menos de 60, amarillo más de 60 y hasta 90 y rojo más de 90. Unidad: minutos. Se aplica en Tabla DOCUMENTO.
- **Semáforo TIEMPO PARA EGRESO**: Verde de 0 a 60, amarillo más de 60 y hasta 90 y rojo más de 90. Unidad: minutos. Se aplica en Tabla DOCUMENTO.

## Observaciones
- **Huecos en el semáforo TIEMPO EN ESPERA**: Los valores 60 quedan sin color. Por confirmar si es intencional.
- **Bloque deducido**: Se asignó el bloque Día porque la página muestra tablas del día (filtradas a la fecha de hoy en su consulta).
- **Filtros sin relación**: Las tablas filtran ESTADO_ACTUAL[ESTADO] o ESTADOS_HIST[ESTADO] = 'TRABAJO DE PARTO'. En el modelo solo las tablas históricas se relacionan (con CALENDARIO); por confirmar el efecto de ese filtro, que no tiene relación con la tabla del visual.
- **Espera de egreso hasta 360**: La tabla de pacientes en espera de egreso solo muestra esperas de hasta 360 minutos.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
