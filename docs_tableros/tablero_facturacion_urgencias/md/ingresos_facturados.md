---
tablero: TABLERO FACTURACION URGENCIAS
pagina: INGRESOS FACTURADOS
nombre_funcional: Proporción mensual de ingresos facturados, comparada por año
bloque: Histórico
tablas: [CALENDARIO, INGRESOS, INGRESOS_FACTURADOS]
actualizado: 2026-11-30
version: 2
id_pagina: 1416c01c322f08dea593
---

# INGRESOS FACTURADOS

## Propósito
Mide el porcentaje de ingresos o atenciones que se convirtieron en facturas cada mes, comparando 2024, 2025 y 2026. Página oculta; se llega con el botón «INGRESOS FACTURADOS» de INICIO.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX `CALENDAR("2024-01-01",TODAY())`: un día por fila desde 2024-01-01 hasta hoy; filtra las demás tablas por su fecha.
- **INGRESOS**: Consulta SQL en Import a la base DWSES (ADNINGRESO con factura, egreso, usuario del ingreso, usuario de la factura y orden de salida): ingresos desde 2024-01-01 hasta hoy, con estado, anulación y tiempos de cierre.
- **INGRESOS_FACTURADOS**: Consulta SQL en Import a la base DWSES: facturas con fecha desde 2024-01-01 hasta hoy de ingresos del área de servicio 2, con facturador, estado y tiempos.

## Indicadores
- **PROP_FACTURADOS**: Proporción de ingresos facturados: facturas facturadas y no anuladas sobre el total de facturas de INGRESOS_FACTURADOS. Unidad: porcentaje. Medida [PROP_FACTURADOS].

## Visuales
- **Gráfico de líneas PROPORCIÓN DE INGRESOS FACTURADOS**: [PROP_FACTURADOS] por mes de INGRESOS[FECHA_FACTURA], una línea por año de CALENDARIO[Date]; filtro: INGRESOS[FECHA_FACTURA] no vacía.
- **Segmentaciones**: Año, Mes y Día de INGRESOS[FECHA_FACTURA].
- **Botones de navegación**: Un botón lleva a INICIO.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, filtros y navegación (fuente: Word «1 Documentacion Tablero Facturación Urgencias - Inicio.docx» / PBIP).
