---
tablero: TABLERO CONTROL GINECO
pagina: MAPA DE CALOR TRIAGES
nombre_funcional: Mapa de calor de triages por día de la semana y tramo horario
bloque: Histórico
tablas: [CALENDARIO, HISTORICO_TRIAGES]
actualizado: 2026-11-30
version: 2
id_pagina: d305b8808b61852eaa71
---

# MAPA DE CALOR TRIAGES

## Propósito
Muestra la cantidad de triages por día de la semana y tramo horario en una matriz con escala de color, y su distribución por clasificación de triage. Página oculta en el informe; se llega desde TRIAGES HISTORICO.

## Fuentes de datos
- **CALENDARIO**: Calendario diario del 01/01/2024 a hoy; filtra las tablas históricas por su FECHA. Tabla calculada con DAX: CALENDAR("2024-01-01",TODAY())
- **HISTORICO_TRIAGES**: Triages desde el 01/01/2024 de las clasificaciones de triage 17 a 21 (sin UA), con llegada, hora del triage, clasificación, aseguradora y día de la semana. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2024-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.OID IN (17,18,19,20,21)

## Indicadores
- **TRIAGES**: Triages distintos. Unidad: triages. Cálculo: DISTINCTCOUNT(HISTORICO_TRIAGES[OID_TRIAGE])

## Visuales
- **Matriz DIA**: Campos: DIA (HISTORICO_TRIAGES[DIA_SEMANA]), TRAMO HORARIO (HISTORICO_TRIAGES[TramoHorario_TRIAG_DIA]), TRIAGES (DISTINCTCOUNT(HISTORICO_TRIAGES[OID_TRIAGE])). Con semáforo en TRIAGES.
- **Gráfico circular CLASIFICACIÓN TRIAGE**: Campos: CLASIFICACIÓN TRIAGE (HISTORICO_TRIAGES[DESCRI_TRIGE]), CANTIDAD (DISTINCTCOUNT(HISTORICO_TRIAGES[OID_TRIAGE]))
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y CALENDARIO[Date] (Día)
- **Botones de navegación**: Un botón lleva a DATOS HISTORICOS y «TIEMPOS TRIAGE» lleva a TRIAGES HISTORICO.

## Reglas de negocio
- **Semáforo TRIAGES**: Degradado de color: verde en el mínimo, rojo en el máximo. Unidad: triages. Se aplica en Matriz DIA.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
