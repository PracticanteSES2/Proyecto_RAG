---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: INTERCONSULTAS (2)
nombre_funcional: Interconsultas del día (Sala Tucán)
bloque: Día
tablas: [INTERCONSULTA_DIA, TRIAGES_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: 40b538b7decab0134a35
---

# INTERCONSULTAS (2)

## Propósito
En Power BI esta página se llama INTERCONSULTAS, igual que la página histórica; aquí se documenta como INTERCONSULTAS DIA para distinguirlas. Muestra las interconsultas solicitadas desde urgencias que esperan respuesta de otra especialidad y las ya respondidas, con semáforo. Todos los tiempos están en horas. Se llega desde el botón de interconsultas de RESUMEN_D y el botón superior izquierdo regresa a RESUMEN_D.

## Fuentes de datos
- **INTERCONSULTA_DIA**: Interconsultas solicitadas desde urgencias en los últimos 3 días; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: A.GENARESER IN (166); CAST(C.HCFECFOL AS DATE) BETWEEN CAST(GETDATE()-3 AS DATE) AND CAST(GETDATE() AS DATE); EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C.O…; ….
- **TRIAGES_DIA**: Triages registrados hoy, excepto el código UA; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); ( EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C…; ….

## Indicadores
- **Tiempo de respuesta de interconsulta**: Horas entre el folio de solicitud y el folio de respuesta; sin respuesta, hasta la hora actual. Columna INTERCONSULTA_DIA[TIEMPO_RESPUESTA_INTERCONSULTA].

## Visuales
- **Tabla en espera interconsulta**: Interconsultas sin respuesta con hasta 48 horas de espera. Columnas DOCUMENTO, NOMBRE_PACIENTE, ESPECIALIDAD y TIEMPO ESPERA.
- **Tabla respuestas a interconsulta**: Titulada «RESPUESTAS A INTERCONSULTA ÚLTIMAS 24 HORAS»; interconsultas respondidas en 24 horas o menos. Columnas DOCUMENTO, NOMBRE_PACIENTE, ESPECIALIDAD, FECHA SOLICITUD, FECHA RESPUESTA y TIEMPO ESPERA.

## Reglas de negocio
- **Semáforo de interconsultas**: En ambas tablas, verde de 0 a 12 horas, amarillo de más de 12 hasta 24 y rojo de más de 24.
- **Interconsulta en espera**: No tiene respuesta asociada (OID_RESPUESTA vacío).
- **Especialidad mostrada**: Es la especialidad solicitada (GENESPECI.GEEDESCRI).

## Observaciones
- **Título de la tabla de respuestas**: El filtro no limita a las respuestas de las últimas 24 horas sino a las respondidas en 24 horas o menos, solicitadas en los últimos 3 días.
- **Esperas de más de 48 horas ocultas**: Las interconsultas sin respuesta con más de 48 horas no aparecen en la tabla de espera. Por confirmar si es intencional.
- **Nombre repetido**: Se recomienda renombrar la página en Power BI (por ejemplo INTERCONSULTAS DIA) para no confundirla con la histórica.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
