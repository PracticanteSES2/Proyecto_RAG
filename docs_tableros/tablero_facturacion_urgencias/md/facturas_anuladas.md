---
tablero: TABLERO FACTURACION URGENCIAS
pagina: FACTURAS ANULADAS
nombre_funcional: Facturas anuladas por mes, comparadas por año
bloque: Histórico
tablas: [CALENDARIO, INGRESOS]
actualizado: 2026-11-30
version: 2
id_pagina: 4f5074bd7bdf9a6f58f0
---

# FACTURAS ANULADAS

## Propósito
Muestra las facturas de ingresos anuladas por mes, comparando 2024, 2025 y lo que va de 2026. Página oculta; se llega con el botón «FACTURAS ANULADAS» de INICIO.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX `CALENDAR("2024-01-01",TODAY())`: un día por fila desde 2024-01-01 hasta hoy; filtra las demás tablas por su fecha.
- **INGRESOS**: Consulta SQL en Import a la base DWSES (ADNINGRESO con factura, egreso, usuario del ingreso, usuario de la factura y orden de salida): ingresos desde 2024-01-01 hasta hoy, con estado, anulación y tiempos de cierre.

## Indicadores
- **INGRESOS ANULADOS**: Número de facturas anuladas. Unidad: facturas. Cálculo: SUM(INGRESOS[ANULADOS]), donde ANULADOS vale 1 si SFADOCANU = 1.

## Visuales
- **Gráfico de líneas PROPORCIÓN DE INGRESOS ANULADOS**: SUM(INGRESOS[ANULADOS]) por mes de INGRESOS[FECHA_FACTURA], una línea por año de CALENDARIO[Date]; filtros: FECHA_FACTURA no vacía y [PRP_ANULADOS] de 0 o más.
- **Segmentaciones**: Año, Mes y Día de INGRESOS[FECHA_FACTURA].
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Conteo y no proporción**: El Word dice que la página mide la proporción de ingresos anulados y el título del gráfico dice «PROPORCIÓN»; en el PBIP el gráfico muestra el conteo SUM(INGRESOS[ANULADOS]), no [PRP_ANULADOS].

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, filtros y navegación (fuente: Word «1 Documentacion Tablero Facturación Urgencias - Inicio.docx» / PBIP).
