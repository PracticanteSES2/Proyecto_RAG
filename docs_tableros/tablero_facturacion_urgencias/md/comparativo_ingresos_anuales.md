---
tablero: TABLERO FACTURACION URGENCIAS
pagina: COMPARATIVO INGRESOS ANUALES
nombre_funcional: Comparativo anual de ingresos por mes
bloque: Histórico
tablas: [CALENDARIO, INGRESOS]
actualizado: 2026-11-30
version: 2
id_pagina: f6315da20e04d1067282
---

# COMPARATIVO INGRESOS ANUALES

## Propósito
Consolidado anual de los ingresos de cada mes de los últimos tres años hasta la fecha, con el conteo total de ingresos de 2024 y 2025. Página oculta; se llega con el botón «COMPARATIVO DE INGRESOS POR AÑO» de INICIO.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX `CALENDAR("2024-01-01",TODAY())`: un día por fila desde 2024-01-01 hasta hoy; filtra las demás tablas por su fecha.
- **INGRESOS**: Consulta SQL en Import a la base DWSES (ADNINGRESO con factura, egreso, usuario del ingreso, usuario de la factura y orden de salida): ingresos desde 2024-01-01 hasta hoy, con estado, anulación y tiempos de cierre.

## Indicadores
- **INGRESOS 2024**: Ingresos distintos con fecha de ingreso en 2024. Unidad: ingresos. Medida [INGRESOS_2024].
- **INGRESOS 2025**: Ingresos distintos con fecha de ingreso en 2025. Unidad: ingresos. Medida [INGRESOS_2025].
- **Recuento de INGRESO1**: Ingresos distintos del mes. Unidad: ingresos. Cálculo: DISTINCTCOUNT(INGRESOS[INGRESO]).

## Visuales
- **Tarjeta INGRESOS 2024**: [INGRESOS_2024].
- **Tarjeta INGRESOS 2025**: [INGRESOS_2025].
- **Gráfico de líneas INGRESOS POR AÑO**: Ingresos distintos por mes, una línea por año de CALENDARIO[Date].
- **Segmentaciones**: Año, Mes y Día de CALENDARIO[Date].
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Filtro de facturadores**: Las dos tarjetas y el gráfico cuentan solo una lista fija de facturadores escrita en el filtro del visual (INGRESOS[FACTURADOR_INGRESO]).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, filtros y navegación (fuente: Word «1 Documentacion Tablero Facturación Urgencias - Inicio.docx» / PBIP).
