---
tablero: TABLERO DIETAS
pagina: LIQUIDACION DIETAS
nombre_funcional: Detalle de dietas liquidadas por turno, servicio y valor
bloque: Histórico
tablas: [DIETAS, DIETAS_R]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection178758d6912d98aeaad2
---

# LIQUIDACION DIETAS

## Propósito
Detalle operacional del servicio de alimentación hospitalaria: qué dietas se sirvieron, en qué servicio, en qué turno y con qué costo. Página oculta; se llega con el botón «LIQUIDACIÓN» de INICIO.

## Fuentes de datos
- **DIETAS_R**: Consulta SQL a la base DWSES (Import) sobre las órdenes de servicio de alimentación liquidadas: turno, fecha, dieta cobrada, tipo de dieta, servicio, cantidad y valores (ración, sin IVA, IVA y total). Solo liquidaciones no anuladas con valor mayor que 0 y fecha de orden desde 2024-01-01 hasta hoy.

## Indicadores
- **DIETAS**: Número de dietas suministradas. Unidad: dietas. Cálculo: SUM(DIETAS_R[CANTIDAD]).
- **VALOR TOTAL**: Valor total de las dietas (valor de liquidación por la cantidad). Unidad: valor monetario. Cálculo: SUM(DIETAS_R[VALOR_TOTAL]).

## Visuales
- **Tabla TIPO DIETA**: Detalle de dietas con su turno, servicio, cantidad y valor. Campos: TIPO DIETA (DIETAS_R[DIETA_COBRADA]), TIPO 2 (DIETAS_R[TIPO_DIETA]), TURNO (DIETAS_R[TURNO]), SERVICIO (DIETAS_R[HSUNOMBRE]), DIETAS (SUM(DIETAS_R[CANTIDAD])) y VALOR TOTAL (SUM(DIETAS_R[VALOR_TOTAL])).
- **Segmentaciones**: Año, Mes y Día de DIETAS_R[FechaOrden], turno (DIETAS_R[TURNO]), dieta (DIETAS_R[DIETA_COBRADA]) y servicio (DIETAS_R[HSUNOMBRE]).
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Periodo cargado**: Solo órdenes con fecha desde 2024-01-01 hasta hoy, liquidación no anulada y valor de liquidación mayor que 0.
- **Dieta adicional**: Cuando la liquidación no tiene dieta asociada, DIETA_COBRADA vale «ADICIONAL».

## Observaciones
- **Nombres de columnas**: En la tabla, la columna «TIPO DIETA» muestra la dieta cobrada (DIETA_COBRADA) y «TIPO 2» el tipo de dieta (TIPO_DIETA). El filtro que el Word llama «Tipo de Dieta» es DIETAS_R[DIETA_COBRADA].

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, segmentaciones y navegación (fuente: Word «3 Documentacion Tablero Liquidacion.docx» / PBIP).
