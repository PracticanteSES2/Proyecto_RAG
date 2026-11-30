---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: TIEMPO ASIGNACIÓN CAMAS
nombre_funcional: Tiempo para asignación de camas, histórico (Sala Tucán)
bloque: Histórico
tablas: [Calendario, TIEMPO_PARA_EGRESO]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionc7b852a8ba4c18635c76
---

# TIEMPO ASIGNACIÓN CAMAS

## Propósito
Muestra por año y mes la cantidad de pacientes de urgencias con orden de salida y el tiempo promedio entre su admisión y el inicio de su primera estancia (asignación de cama). Ningún botón lleva a esta página; solo se ve en modo edición y su botón de regreso lleva a RESUMEN.

## Fuentes de datos
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **TIEMPO_PARA_EGRESO**: Órdenes de salida desde el 01/01/2023 de todas las unidades; FECHA es la fecha de la orden; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….

## Indicadores
- **Pacientes**: Número de ingresos de urgencias con orden de salida. CALCULATE(DISTINCTCOUNT(TIEMPO_PARA_EGRESO[INGRESO]), TIEMPO_PARA_EGRESO[SUBGRUPO] = "URGENCIAS").
- **Tiempo para asignación de cama**: Minutos entre la admisión (FECHAINGRESO) y el inicio de la primera estancia (FECINGCAMA). CALCULATE(AVERAGE(TIEMPO_PARA_EGRESO[TIEMPO_ASIG_CAMA]), TIEMPO_PARA_EGRESO[SUBGRUPO] = "URGENCIAS").

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha de la orden de salida.
- **Gráfico de pacientes y tiempo por mes**: Columnas PACIENTES y línea TIEMPO PARA ASIGNACIÓN DE CAMA en minutos, por año y mes. Filtro: SUBGRUPO = URGENCIAS.
- **Botón de regreso**: Lleva a RESUMEN.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Año», «Date Mes», «Date Día».

## Reglas de negocio
- **Mes del indicador**: El mes corresponde a la fecha de la orden de salida, no a la de admisión.
- **Sin filtro de validez**: El gráfico no excluye egresos con VALIDADOR = -1.

## Observaciones
- **Página inaccesible**: En modo lectura no se puede abrir porque ningún botón lleva a ella. Por confirmar si debe agregarse un botón en RESUMEN o eliminarse.
- **Qué mide realmente**: En urgencias el inicio de la estancia coincide con el ingreso por enfermería, así que este tiempo incluye la espera de consulta y de ingreso. Por confirmar si la intención era medir la asignación de cama de hospitalización.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
