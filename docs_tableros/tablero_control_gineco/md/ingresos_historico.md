---
tablero: TABLERO CONTROL GINECO
pagina: INGRESOS HISTORICO
nombre_funcional: Ingresos históricos: admisiones mensuales y tiempo promedio de espera para ingreso
bloque: Histórico
tablas: [CALENDARIO, HISTORICO_INGRESOS]
actualizado: 2026-11-30
version: 2
id_pagina: a1cba0caeecb38aa457c
---

# INGRESOS HISTORICO

## Propósito
Muestra por mes y año la cantidad de admisiones y el tiempo promedio de espera del triage a la admisión (en minutos) desde 2024. Página oculta en el informe; se llega desde DATOS HISTORICOS.

## Fuentes de datos
- **CALENDARIO**: Calendario diario del 01/01/2024 a hoy; filtra las tablas históricas por su FECHA. Tabla calculada con DAX: CALENDAR("2024-01-01",TODAY())
- **HISTORICO_INGRESOS**: Admisiones desde el 01/01/2024 de pacientes con triage de las clasificaciones 17 a 21, con horas de triage y admisión y los minutos entre ambas. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CAST(B.AINFECING AS DATE) BETWEEN '2024-01-01' AND CAST(GETDATE() AS DATE); A.HCNCLAURGTR IN (17,18,19,20,21)

## Indicadores
- **INGRESOS**: Ingresos (admisiones) distintos. Unidad: ingresos. Cálculo: DISTINCTCOUNT(HISTORICO_INGRESOS[OID_INGRESO])
- **TIEMPO PROMEDIO DE ESPERA PARA INGRESO**: Promedio de los minutos entre el triage y la admisión. Unidad: minutos. Cálculo: AVERAGE(HISTORICO_INGRESOS[TIEMPO_ESPERA])

## Visuales
- **Gráfico combinado de líneas y columnas Date Mes**: Campos: Date Mes (CALENDARIO[Date] (Mes)), Date Año (CALENDARIO[Date] (Año)), INGRESOS (DISTINCTCOUNT(HISTORICO_INGRESOS[OID_INGRESO])), TIEMPO PROMEDIO DE ESPERA PARA INGRESO (AVERAGE(HISTORICO_INGRESOS[TIEMPO_ESPERA]))
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y CALENDARIO[Date] (Día)
- **Botones de navegación**: Un botón lleva a DATOS HISTORICOS.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
