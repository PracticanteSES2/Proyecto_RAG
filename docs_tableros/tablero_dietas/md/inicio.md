---
tablero: TABLERO DIETAS
pagina: INICIO
nombre_funcional: Panel de dietas: valor total, dietas por turno y por tipo de dieta
bloque: Histórico
tablas: [DIETAS, DIETAS_R, SERVICIO]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionf2cdb3d82b413a64d67b
---

# INICIO

## Propósito
Panel de gestión de los servicios de alimentación hospitalaria: muestra el valor total de las dietas suministradas a pacientes, cuántas se asignaron a cada turno y cuántas hay por tipo de dieta. Es la página de entrada del tablero; sus botones llevan a DIETAS X TURNO y LIQUIDACION DIETAS.

## Fuentes de datos
- **DIETAS_R**: Consulta SQL a la base DWSES (Import) sobre las órdenes de servicio de alimentación liquidadas: turno, fecha, dieta cobrada, tipo de dieta, servicio, cantidad y valores (ración, sin IVA, IVA y total). Solo liquidaciones no anuladas con valor mayor que 0 y fecha de orden desde 2024-01-01 hasta hoy.
- **SERVICIO**: Consulta SQL a la base DWSES (Import) de la dimensión de unidades (DIM_UNIDAD): código y nombre del servicio.

## Indicadores
- **CANTIDAD**: Número de dietas liquidadas. Unidad: dietas. Cálculo: SUM(DIETAS_R[CANTIDAD]).
- **VALOR TOTAL**: Valor total asignado a las dietas (valor de liquidación por la cantidad). Unidad: valor monetario. Cálculo: SUM(DIETAS_R[VALOR_TOTAL]).

## Visuales
- **Tarjeta VALOR TOTAL**: Valor total de las dietas del periodo y servicio filtrados. Campo: SUM(DIETAS_R[VALOR_TOTAL]).
- **Gráfico circular TURNO**: Cantidad de dietas asignadas a cada turno. Campos: DIETAS_R[TURNO] y SUM(DIETAS_R[CANTIDAD]).
- **Embudo TIPO DIETA**: Conteo de dietas por tipo de dieta. Campos: DIETAS_R[TIPO_DIETA] y SUM(DIETAS_R[CANTIDAD]); filtro: DIETAS[TipoDieta] no está vacío.
- **Segmentaciones**: Año, Mes y Día de DIETAS_R[FechaOrden] y servicio (DIETAS_R[HSUNOMBRE]).
- **Botones de navegación**: «DIETAS POR TURNO» lleva a DIETAS X TURNO y «LIQUIDACIÓN» lleva a LIQUIDACION DIETAS.

## Reglas de negocio
- **Periodo cargado**: Solo órdenes con fecha desde 2024-01-01 hasta hoy, liquidación no anulada y valor de liquidación mayor que 0.

## Observaciones
- **Filtro del embudo en otra tabla**: El filtro «TipoDieta no está vacío» está sobre la tabla DIETAS, no sobre DIETAS_R; actúa sobre el embudo a través de la relación con SERVICIO.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, segmentaciones y navegación (fuente: Word «1 Documentacion Tablero Dietas - Inicio.docx» / PBIP).
