---
tablero: TABLERO FACTURACION URGENCIAS
pagina: TIEMPO ENTRE SALIDA Y CIERRE FACTURA
nombre_funcional: Tiempo promedio entre la orden de salida y el cierre de la factura
bloque: Histórico
tablas: [CALENDARIO, FACTU_PENDIENTE, INGRESOS]
actualizado: 2026-11-30
version: 2
id_pagina: 63f21a18550483588054
---

# TIEMPO ENTRE SALIDA Y CIERRE FACTURA

## Propósito
Muestra el promedio en días entre la orden de salida y el cierre de las facturas realizadas por los colaboradores, por mes y comparado por año. Página oculta; se llega con el botón «TIEMPO ENTRE SALIDA Y CIERRE DE FACTURA» de INICIO.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX `CALENDAR("2024-01-01",TODAY())`: un día por fila desde 2024-01-01 hasta hoy; filtra las demás tablas por su fecha.
- **FACTU_PENDIENTE**: Consulta SQL en Import a la base DWSES: ingresos de la unidad de urgencias (URG01, subgrupo de camas 16, AINURGCON = 0) desde 2024-01-01 con su factura, egreso y orden de salida.
- **INGRESOS**: Consulta SQL en Import a la base DWSES (ADNINGRESO con factura, egreso, usuario del ingreso, usuario de la factura y orden de salida): ingresos desde 2024-01-01 hasta hoy, con estado, anulación y tiempos de cierre.

## Indicadores
- **Promedio de TIEMPO_SALIDA_CIERRE**: Días promedio entre la orden de salida y la fecha de la factura, en ingresos de la unidad de urgencias. Unidad: días. Cálculo: AVERAGE(FACTU_PENDIENTE[TIEMPO_SALIDA_CIERRE]).

## Visuales
- **Gráfico de líneas TIEMPO PROMEDIO ENTRE SALIDA Y CIERRE FACTURA (DÍAS)**: Promedio de TIEMPO_SALIDA_CIERRE por mes, una línea por año de CALENDARIO[Date]; filtros sobre INGRESOS: FECHA_FACTURA no vacía, [PRP_ANULADOS] de 0 o más y TIEMPO_CIERRE_FACTURA de 0 o más.
- **Segmentaciones**: Año, Mes y Día de CALENDARIO[Date].
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Tabla distinta a INICIO**: Esta página promedia FACTU_PENDIENTE (solo unidad de urgencias URG01); la tarjeta de INICIO promedia INGRESOS[TIEMPO_SALIDA_FACTURA] (todos los ingresos desde 2024).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, filtros y navegación (fuente: Word «1 Documentacion Tablero Facturación Urgencias - Inicio.docx» / PBIP).
