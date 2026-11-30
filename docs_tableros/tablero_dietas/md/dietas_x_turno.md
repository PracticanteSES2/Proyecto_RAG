---
tablero: TABLERO DIETAS
pagina: DIETAS X TURNO
nombre_funcional: Dietas y costos por servicio y turno
bloque: Histórico
tablas: [DIETAS, DIETAS_R, SERVICIO]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection
---

# DIETAS X TURNO

## Propósito
Consolidado de los costos de las dietas asignadas a cada servicio del hospital, con los valores de los tres turnos y su valor total; muestra además la proporción de dietas por turno y el conteo por tipo de dieta. Página oculta; se llega con el botón «DIETAS POR TURNO» de INICIO.

## Fuentes de datos
- **DIETAS_R**: Consulta SQL a la base DWSES (Import) sobre las órdenes de servicio de alimentación liquidadas: turno, fecha, dieta cobrada, tipo de dieta, servicio, cantidad y valores (ración, sin IVA, IVA y total). Solo liquidaciones no anuladas con valor mayor que 0 y fecha de orden desde 2024-01-01 hasta hoy.
- **SERVICIO**: Consulta SQL a la base DWSES (Import) de la dimensión de unidades (DIM_UNIDAD): código y nombre del servicio.

## Indicadores
- **DIETAS**: Número de dietas liquidadas. Unidad: dietas. Cálculo: SUM(DIETAS_R[CANTIDAD]).
- **VALOR TOTAL**: Valor total de las dietas (valor de liquidación por la cantidad). Unidad: valor monetario. Cálculo: SUM(DIETAS_R[VALOR_TOTAL]).

## Visuales
- **Matriz TURNO**: Detalle y costos de dietas por servicio y turno. Campos: DIETAS_R[TURNO], SERVICIO (DIETAS_R[HSUNOMBRE]), DIETAS (SUM(DIETAS_R[CANTIDAD])) y VALOR TOTAL (SUM(DIETAS_R[VALOR_TOTAL])).
- **Gráfico circular TURNO**: Proporción de dietas según el turno. Campos: DIETAS_R[TURNO] y SUM(DIETAS_R[CANTIDAD]).
- **Gráfico de columnas agrupadas TIPO DIETA**: Conteo de dietas por tipo de dieta. Campos: DIETAS_R[TIPO_DIETA] y SUM(DIETAS_R[CANTIDAD]); filtro: DIETAS[TipoDieta] no está vacío.
- **Segmentaciones**: Año, Mes y Día de DIETAS_R[FechaOrden] y servicio (DIETAS_R[HSUNOMBRE]).
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Periodo cargado**: Solo órdenes con fecha desde 2024-01-01 hasta hoy, liquidación no anulada y valor de liquidación mayor que 0.

## Observaciones
- **Tipo de gráfico**: El Word lo llama «Gráfico de Barras»; en el PBIP es un gráfico de columnas agrupadas.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, segmentaciones y navegación (fuente: Word «2 Documentacion Tablero Dietas por Turno.docx» / PBIP).
