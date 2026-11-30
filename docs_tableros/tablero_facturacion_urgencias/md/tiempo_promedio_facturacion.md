---
tablero: TABLERO FACTURACION URGENCIAS
pagina: TIEMPO PROMEDIO FACTURACION
nombre_funcional: Tiempo promedio de cierre de facturas por mes, comparado por año
bloque: Histórico
tablas: [CALENDARIO, FACTU_PENDIENTE, INGRESOS]
actualizado: 2026-11-30
version: 2
id_pagina: 48b93fb002175bb37f92
---

# TIEMPO PROMEDIO FACTURACION

## Propósito
Muestra el promedio en días del cierre de facturas (del egreso a la factura) por mes, comparando 2024, 2025 y lo que va de 2026. Página oculta; se llega con el botón «TIEMPO DE CIERRE FACTURAS» de INICIO.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX `CALENDAR("2024-01-01",TODAY())`: un día por fila desde 2024-01-01 hasta hoy; filtra las demás tablas por su fecha.
- **FACTU_PENDIENTE**: Consulta SQL en Import a la base DWSES: ingresos de la unidad de urgencias (URG01, subgrupo de camas 16, AINURGCON = 0) desde 2024-01-01 con su factura, egreso y orden de salida.
- **INGRESOS**: Consulta SQL en Import a la base DWSES (ADNINGRESO con factura, egreso, usuario del ingreso, usuario de la factura y orden de salida): ingresos desde 2024-01-01 hasta hoy, con estado, anulación y tiempos de cierre.

## Indicadores
- **Promedio de TIEMPO_CIERRE_FACTURA**: Días promedio entre el egreso y la fecha de la factura, en ingresos de la unidad de urgencias. Unidad: días. Cálculo: AVERAGE(FACTU_PENDIENTE[TIEMPO_CIERRE_FACTURA]).

## Visuales
- **Gráfico de líneas TIEMPO PROMEDIO PARA CIERRE FACTURA (DÍAS)**: AVERAGE(FACTU_PENDIENTE[TIEMPO_CIERRE_FACTURA]) por mes, una línea por año de CALENDARIO[Date]; filtros sobre INGRESOS: FECHA_FACTURA no vacía, [PRP_ANULADOS] de 0 o más y TIEMPO_CIERRE_FACTURA de 0 o más.
- **Segmentaciones**: Año, Mes y Día de CALENDARIO[Date].
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Tabla distinta a INICIO**: Esta página promedia FACTU_PENDIENTE (solo unidad de urgencias URG01); la tarjeta de INICIO promedia INGRESOS (todos los ingresos desde 2024).
- **Filtros en otra tabla**: Los filtros del gráfico están sobre INGRESOS, que se relaciona con FACTU_PENDIENTE por una relación inactiva. Por confirmar si afectan al promedio.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, filtros y navegación (fuente: Word «1 Documentacion Tablero Facturación Urgencias - Inicio.docx» / PBIP).
