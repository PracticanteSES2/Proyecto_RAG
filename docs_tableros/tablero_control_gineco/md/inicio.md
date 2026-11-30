---
tablero: TABLERO CONTROL GINECO
pagina: INICIO
nombre_funcional: Inicio: tiempos promedio del día para triage, ingreso y atención en el servicio de ginecobstetricia
bloque: Día
tablas: [ESTADO_INGRESO, INGRESOS_DIA, TRIAGES DIA]
actualizado: 2026-11-30
version: 2
id_pagina: 986ea8663a45957a4767
---

# INICIO

## Propósito
Muestra los tiempos promedio del día: para triage y para ingreso (en minutos) y para atención en el servicio (en horas), con botones a las páginas del día (triages, admisiones, valoraciones, trabajo de parto, sala general, UCI obstétrica y egresos) y a los datos históricos. Página visible del informe; se llega desde TRIAGES_DIA, INGRESOS_DIA, CONSULTAS_DIA, DATOS HISTORICOS, TRABAJO PARTO, SALA GENERAL, UCI OBSTETRICA, VALORACIONES y EGRESOS.

## Fuentes de datos
- **ESTADO_INGRESO**: Ingresos de hoy del área de servicio 42 (AINURGCON = 0) con su estado (TRABAJO DE PARTO, CESÁREA, SALA GENERAL o CUIDADO CRITICO OBSTETRICO, según los folios de parto, cesárea e ingreso y la cama) y las horas entre la admisión y el primer folio de ingreso. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: AB.ADNINGRESO = A.OID; HCNTIPHIS IN (53); A.OID=H.ADNINGRESO; ….
- **INGRESOS_DIA**: Admisiones de hoy de pacientes con triage de las clasificaciones 17 a 21, con horas de triage y admisión y los minutos entre ambas. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: CAST(B.AINFECING AS DATE)= CAST(GETDATE() AS DATE); A.HCNCLAURGTR IN (17,18,19,20,21)
- **TRIAGES DIA**: Triages de hoy de las clasificaciones de triage 17 a 21 (sin UA), con llegada, hora del triage, clasificación y aseguradora. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.OID IN (17,18,19,20,21)

## Indicadores
- **TIEMPO PROMEDIO PARA ATENCIÓN EN EL SERVICIO**: Promedio de las horas entre la admisión y el primer folio de ingreso (o hasta ahora si aún no lo tiene) de los ingresos de hoy. Unidad: horas. Cálculo: AVERAGE(ESTADO_INGRESO[TIEMPO_ESTADO])
- **TIEMPO PROMEDIO PARA TRIAGE**: Promedio de los minutos entre la llegada (turno del digiturno) y el triage, de los triages de hoy. Unidad: minutos. Cálculo: AVERAGE(TRIAGES DIA[TIEMPO_PARA_TRIAGE_DIA]); TRIAGES DIA[TIEMPO_PARA_TRIAGE_DIA] es una columna calculada: DATEDIFF('TRIAGES DIA'[LLEGADA_PORTERO],'TRIAGES DIA'[FECHA_TRIAGE],MINUTE)
- **TIEMPO PROMEDIO PARA INGRESO**: Promedio de los minutos entre el triage y la admisión, de las admisiones de hoy. Unidad: minutos. Cálculo: AVERAGE(INGRESOS_DIA[TIEMPO_ESPERA])

## Visuales
- **Tarjeta TIEMPO PROMEDIO PARA ATENCIÓN EN EL SERVICIO**: Campos: TIEMPO PROMEDIO PARA ATENCIÓN EN EL SERVICIO (AVERAGE(ESTADO_INGRESO[TIEMPO_ESTADO]))
- **Tarjeta TIEMPO PROMEDIO PARA TRIAGE**: Campos: TIEMPO PROMEDIO PARA TRIAGE (AVERAGE(TRIAGES DIA[TIEMPO_PARA_TRIAGE_DIA]))
- **Tarjeta TIEMPO PROMEDIO PARA INGRESO**: Campos: TIEMPO PROMEDIO PARA INGRESO (AVERAGE(INGRESOS_DIA[TIEMPO_ESPERA]))
- **Cuadro de texto Minutos**: Texto: «Minutos»
- **Cuadro de texto Minutos (2)**: Texto: «Minutos»
- **Cuadro de texto Horas**: Texto: «Horas»
- **Botones de navegación**: «DATOS HISTÓRICOS» lleva a DATOS HISTORICOS, «TRABAJO DE PARTO» lleva a TRABAJO PARTO, un botón lleva a TRIAGES_DIA, «ADMISIONES» lleva a INGRESOS_DIA, «TRABAJO DE PARTO» lleva a VALORACIONES, «SALA GENERAL» lleva a SALA GENERAL, «EGRESOS» lleva a EGRESOS y «UCI OBSTETRICA» lleva a UCI OBSTETRICA.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día porque la página muestra tablas del día (filtradas a la fecha de hoy en su consulta).
- **Botón TRABAJO DE PARTO repetido**: Dos botones dicen «TRABAJO DE PARTO»: uno lleva a TRABAJO PARTO y otro a VALORACIONES. Por confirmar el texto del segundo.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
