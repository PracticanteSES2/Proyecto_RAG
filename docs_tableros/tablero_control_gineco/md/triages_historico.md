---
tablero: TABLERO CONTROL GINECO
pagina: TRIAGES HISTORICO
nombre_funcional: Triages históricos: cantidad mensual y tiempo promedio para triage
bloque: Histórico
tablas: [CALENDARIO, HISTORICO_TRIAGES]
actualizado: 2026-11-30
version: 2
id_pagina: 44e31da76db22e8ca590
---

# TRIAGES HISTORICO

## Propósito
Muestra por mes y año la cantidad de triages y el tiempo promedio para triage (en minutos) desde 2024, con segmentadores de año, mes y día. Página oculta en el informe; se llega desde DATOS HISTORICOS y MAPA DE CALOR TRIAGES.

## Fuentes de datos
- **CALENDARIO**: Calendario diario del 01/01/2024 a hoy; filtra las tablas históricas por su FECHA. Tabla calculada con DAX: CALENDAR("2024-01-01",TODAY())
- **HISTORICO_TRIAGES**: Triages desde el 01/01/2024 de las clasificaciones de triage 17 a 21 (sin UA), con llegada, hora del triage, clasificación, aseguradora y día de la semana. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2024-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.OID IN (17,18,19,20,21)

## Indicadores
- **TRIAGES**: Triages distintos. Unidad: triages. Cálculo: DISTINCTCOUNT(HISTORICO_TRIAGES[OID_TRIAGE])
- **TIEMPO PROMEDIO PARA TRIAGE**: Promedio de los minutos entre el turno del digiturno y el triage. Unidad: minutos. Cálculo: AVERAGE(HISTORICO_TRIAGES[MIN])

## Visuales
- **Gráfico combinado de líneas y columnas apiladas Date Mes**: Campos: Date Mes (CALENDARIO[Date] (Mes)), Date Año (CALENDARIO[Date] (Año)), TRIAGES (DISTINCTCOUNT(HISTORICO_TRIAGES[OID_TRIAGE])), TIEMPO PROMEDIO PARA TRIAGE (AVERAGE(HISTORICO_TRIAGES[MIN]))
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y CALENDARIO[Date] (Día)
- **Botones de navegación**: Un botón lleva a DATOS HISTORICOS y «MAPA DE CALOR» lleva a MAPA DE CALOR TRIAGES.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
