---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: TIEMPO EGRESO
nombre_funcional: Tiempo para el egreso, histórico (Sala Tucán)
bloque: Histórico
tablas: [Calendario, TIEMPO_PARA_EGRESO]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionf676b4bd3a5e54ff0f06
---

# TIEMPO EGRESO

## Propósito
Muestra por año y mes la cantidad de egresos válidos de urgencias y el tiempo promedio entre el último folio y la orden de salida. Se llega desde RESUMEN.

## Fuentes de datos
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **TIEMPO_PARA_EGRESO**: Órdenes de salida desde el 01/01/2023 de todas las unidades; FECHA es la fecha de la orden; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….

## Indicadores
- **Tiempo promedio para el egreso**: Minutos entre el último folio de historia clínica y la orden de salida, egresos válidos de urgencias. CALCULATE(AVERAGE(TIEMPO_PARA_EGRESO[TIEMPO_EGRESO_OK]), TIEMPO_PARA_EGRESO[SUBGRUPO] = "URGENCIAS", TIEMPO_PARA_EGRESO[VALIDADOR] <> -1).
- **Egresos válidos**: Número de ingresos de urgencias con tiempo válido. CALCULATE(DISTINCTCOUNT(TIEMPO_PARA_EGRESO[INGRESO]), TIEMPO_PARA_EGRESO[SUBGRUPO] = "URGENCIAS", TIEMPO_PARA_EGRESO[VALIDADOR] <> -1).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha de la orden de salida.
- **Tarjeta tiempo para el egreso**: Tiempo promedio para el egreso en minutos, con SUBGRUPO = URGENCIAS y VALIDADOR distinto de -1.
- **Gráfico de egresos y tiempo por mes**: Columnas EGRESOS VÁLIDOS y línea TIEMPO PROMEDIO PARA EL EGRESO en minutos, por año y mes, con los mismos filtros que la tarjeta.
- **Botón de regreso**: Lleva a RESUMEN.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Año», «Date Mes», «Date Día».

## Reglas de negocio
- **Egresos válidos**: Tiempo mayor que 0 y hasta 720 minutos; los demás tienen VALIDADOR = -1 y se excluyen.
- **Restricción a urgencias**: La tabla trae todas las unidades; cada visual filtra SUBGRUPO = URGENCIAS.

## Observaciones
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
