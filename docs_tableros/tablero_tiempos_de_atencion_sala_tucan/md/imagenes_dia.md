---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: IMAGENES DIA
nombre_funcional: Imágenes diagnósticas del día (Sala Tucán)
bloque: Día
tablas: [IMAGENES DIA, TRIAGES_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: 73cea4a528abdddc1e38
---

# IMAGENES DIA

## Propósito
Muestra el seguimiento de los estudios de imágenes diagnósticas solicitados en urgencias en cada etapa: solicitud, toma, lectura del radiólogo y resultado, para ver en qué etapa se demoran. Todos los tiempos están en horas. Se llega desde el botón de imágenes de RESUMEN_D y el botón superior izquierdo regresa a RESUMEN_D.

## Fuentes de datos
- **IMAGENES DIA**: Una solicitud de imagen diagnóstica por ingreso, hecha desde urgencias en los últimos 3 días; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: CAST(A.HCSFECSOL AS date) BETWEEN CAST(GETDATE()-3 AS DATE) AND CAST(GETDATE() AS DATE); B.OID IS NOT NULL; D.GENARESER IN (166); ….
- **TRIAGES_DIA**: Triages registrados hoy, excepto el código UA; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); ( EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C…; ….

## Indicadores
- **Tiempo de toma**: Horas entre la solicitud y la toma del estudio (tmfecha); sin toma, hasta la hora actual. Columna IMAGENES DIA[TIEMPO_TOMA].
- **Tiempo de lectura**: Horas entre la toma (o la solicitud si no hay toma) y la lectura del radiólogo (FechaLecRadiologo); sin lectura, hasta la hora actual. Columna IMAGENES DIA[TIEMPO_LECTURA].
- **Tiempo de resultado de imágenes**: Horas entre la solicitud y la confirmación del resultado (HCRFECCONF); sin resultado, hasta la hora actual. Columna IMAGENES DIA[tiempo_respuesta].

## Visuales
- **Tabla en espera imágenes**: Estudios sin resultado confirmado con hasta 48 horas desde la solicitud. Columnas DOCUMENTO, PACIENTE, IMAGEN SOLICITADA, FECHA SOLICITUD, FECHA TOMA, FECHA LECTURA, FECHA RESULTADO, TIEMPO TOMA, TIEMPO LECTURA y TIEMPO RESULTADO.
- **Tabla imágenes tomadas últimas 24 horas**: Estudios con resultado confirmado en 24 horas o menos. Mismas columnas que la tabla de espera.

## Reglas de negocio
- **Sin semáforo**: Las tablas no tienen semáforo efectivo; sus reglas de color se refieren a TRIAGES_DIA[MIN], que no está en las tablas.
- **Solicitudes consideradas**: Solicitudes con registro en HCNRESSVFC (estudios de imágenes) hechas desde un folio del área de servicio 166 en los últimos 3 días.
- **Una fila por ingreso**: Se conserva una sola solicitud por ingreso, la primera según la fecha de confirmación del resultado y con las pendientes primero.

## Observaciones
- **Título de la tabla de tomadas**: El filtro no limita a las últimas 24 horas sino a los estudios con resultado en 24 horas o menos, solicitados en los últimos 3 días.
- **Sin leyenda ni semáforo**: A diferencia de las demás páginas del día, no hay leyenda de oportunidad ni semáforo. Por confirmar si se requiere.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
