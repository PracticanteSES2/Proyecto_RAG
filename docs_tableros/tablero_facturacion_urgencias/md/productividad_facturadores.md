---
tablero: TABLERO FACTURACION URGENCIAS
pagina: PRODUCTIVIDAD FACTURADORES
nombre_funcional: Productividad de facturadores: ingresos, facturas y tiempo de cierre
bloque: Histórico
tablas: [CALENDARIO, INGRESOS, INGRESOS_FACTURADOS]
actualizado: 2026-11-30
version: 2
id_pagina: b27d3db3dbd391d7f4ed
---

# PRODUCTIVIDAD FACTURADORES

## Propósito
Muestra, por colaborador, los ingresos que realizó, las facturas de esos ingresos y el tiempo promedio de cierre de facturas, para controlar la eficiencia de los facturadores. Página oculta; se llega con el botón «PRODUCTIVIDAD FACTURADORES» de INICIO.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX `CALENDAR("2024-01-01",TODAY())`: un día por fila desde 2024-01-01 hasta hoy; filtra las demás tablas por su fecha.
- **INGRESOS**: Consulta SQL en Import a la base DWSES (ADNINGRESO con factura, egreso, usuario del ingreso, usuario de la factura y orden de salida): ingresos desde 2024-01-01 hasta hoy, con estado, anulación y tiempos de cierre.
- **INGRESOS_FACTURADOS**: Consulta SQL en Import a la base DWSES: facturas con fecha desde 2024-01-01 hasta hoy de ingresos del área de servicio 2, con facturador, estado y tiempos.

## Indicadores
- **INGRESOS**: Número de ingresos distintos. Unidad: ingresos. Cálculo: DISTINCTCOUNT(INGRESOS[INGRESO]).
- **FACTURADOS**: Ingresos facturados con factura no anulada. Unidad: ingresos. Cálculo: SUM(INGRESOS[FACTURAD0]).
- **Promedio de TIEMPO_CIERRE_FACTURA**: Días promedio entre el egreso y la factura. Unidad: días. Cálculo: AVERAGE(INGRESOS[TIEMPO_CIERRE_FACTURA]).

## Visuales
- **Tabla FACTURADOR**: Ingresos realizados por cada colaborador: INGRESOS[FACTURADOR_INGRESO] y DISTINCTCOUNT(INGRESOS[INGRESO]).
- **Tabla FACTURADOR1**: Facturación de esos ingresos por colaborador: INGRESOS_FACTURADOS[FACTURADOR] y SUM(INGRESOS[FACTURAD0]).
- **Gráfico de líneas TIEMPO PROMEDIO PARA CIERRE FACTURA (DÍAS)**: AVERAGE(INGRESOS[TIEMPO_CIERRE_FACTURA]) por mes y año de INGRESOS[FECHA_FACTURA]; filtros: FECHA_FACTURA no vacía, [PRP_ANULADOS] de 0 o más y TIEMPO_CIERRE_FACTURA de 0 o más.
- **Segmentaciones**: Año, Mes y Día de CALENDARIO[Date].
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Filtro de facturadores**: Las tablas FACTURADOR y FACTURADOR1 muestran solo una lista fija de facturadores escrita en el filtro del visual.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, filtros y navegación (fuente: Word «1 Documentacion Tablero Facturación Urgencias - Inicio.docx» / PBIP).
