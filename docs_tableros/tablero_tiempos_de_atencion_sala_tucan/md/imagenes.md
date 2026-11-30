---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: IMAGENES
nombre_funcional: Imágenes diagnósticas, histórico (Sala Tucán)
bloque: Histórico
tablas: [Calendario, IMAGENES]
actualizado: 2026-11-30
version: 2
id_pagina: b8b0c3afd9eb5a517502
---

# IMAGENES

## Propósito
Muestra por año y mes la cantidad de imágenes diagnósticas con resultado y el tiempo promedio de respuesta en minutos. Se llega desde RESUMEN.

## Fuentes de datos
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **IMAGENES**: Una imagen diagnóstica con resultado confirmado por ingreso, solicitada desde urgencias desde el 01/01/2023; FECHA es la fecha de la solicitud; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CAST(A.HCSFECSOL AS date) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); B.OID IS NOT NULL; D.GENARESER IN (166); ….

## Indicadores
- **Imágenes tomadas**: Número de imágenes con resultado. SUM(IMAGENES[SOLICITUDES_CANT]) en la tarjeta y DISTINCTCOUNT(IMAGENES[OID_SOLICITUD]) en el gráfico.
- **Tiempo promedio de respuesta de imágenes**: Minutos entre la solicitud y la confirmación del resultado. AVERAGE(IMAGENES[tiempo_respuesta]).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha de la solicitud.
- **Tarjetas de imágenes y tiempo**: Imágenes tomadas y tiempo promedio de respuesta en minutos.
- **Gráfico de imágenes y tiempo por mes**: Columnas IMÁGENES TOMADAS y línea TIEMPO PROMEDIO DE RESPUESTA en minutos, por año y mes.
- **Botón de regreso**: Lleva a RESUMEN.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Año», «Date Mes».

## Reglas de negocio
- **Solicitudes consideradas**: Solicitudes con confirmación de resultado en HCNRESSVFC, desde folios del área de servicio 166, con una fila por ingreso.
- **Unidad distinta al día**: El tiempo de respuesta histórico está en minutos; en IMAGENES DIA está en horas.

## Observaciones
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
