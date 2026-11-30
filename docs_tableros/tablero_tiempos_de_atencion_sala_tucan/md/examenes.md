---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: EXAMENES
nombre_funcional: Exámenes de laboratorio, histórico (Sala Tucán)
bloque: Histórico
tablas: [Calendario, EXAMENES]
actualizado: 2026-11-30
version: 2
id_pagina: d171ed6f62f76bf99a82
---

# EXAMENES

## Propósito
Muestra por año y mes la cantidad de solicitudes de exámenes con respuesta y el tiempo promedio de respuesta en minutos. Se llega desde RESUMEN.

## Fuentes de datos
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **EXAMENES**: Por confirmar. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: C.GENARESER in (166); CAST(A.HCSFECSOL AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C.O…; ….

## Indicadores
- **Tiempo promedio de respuesta a exámenes**: Minutos entre la solicitud del examen y la respuesta. AVERAGE(EXAMENES[TIEMPO_RESPUESTA]).
- **Cantidad de solicitudes**: Número de filas, una por ingreso con examen respondido. SUM(EXAMENES[CANT_EXAMENES]).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha de la solicitud.
- **Tarjeta tiempo de respuesta**: Tiempo promedio de respuesta a exámenes en minutos.
- **Gráfico de solicitudes y tiempo por mes**: Columnas CANTIDAD SOLICITUDES y línea TIEMPO DE RESPUESTA PROMEDIO en minutos, por año y mes.
- **Botón de regreso**: Lleva a RESUMEN.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Año», «Date Mes», «Date Día».

## Reglas de negocio
- **Solo exámenes respondidos**: EXAMENES solo carga solicitudes con respuesta (unión interna con DIM_RESPUESTA_EXAMENES).
- **Una fila por ingreso**: Se conserva solo la primera respuesta de cada ingreso; la cantidad de solicitudes es en realidad la cantidad de ingresos con al menos un examen respondido.

## Observaciones
- **Sin filtro de laboratorio**: A diferencia de LABORATORIOS_DIA (área 15), la sentencia no filtra el área de laboratorio y podría incluir otros tipos de examen. Por confirmar.
- **Área 42**: El área de servicio 42 es la de ginecobstetricia: la consulta PACIENTES OBSERVADOS del BRIEFING HOSPITALARIO, sobre la misma tabla de áreas de Dinámica, anota «2=urgencias 42=ginecop».
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
