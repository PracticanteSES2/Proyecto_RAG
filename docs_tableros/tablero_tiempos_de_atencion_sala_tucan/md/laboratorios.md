---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: LABORATORIOS
nombre_funcional: Laboratorios del día (Sala Tucán)
bloque: Día
tablas: [LABORATORIOS_DIA, TRIAGES_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: 86b68071411650ec5bcb
---

# LABORATORIOS

## Propósito
Muestra la oportunidad de los resultados de laboratorio solicitados en urgencias: exámenes que esperan resultado y exámenes solicitados hoy que ya tienen resultado, con el tiempo hasta el resultado en minutos y semáforo. Se llega desde el botón de laboratorios de RESUMEN_D y el botón superior izquierdo regresa a RESUMEN_D.

## Fuentes de datos
- **LABORATORIOS_DIA**: Una solicitud de laboratorio por ingreso, hecha desde urgencias en los últimos 3 días; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: CAST(A.HCSFECSOL AS date) BETWEEN CAST(GETDATE()-3 AS DATE) AND CAST(GETDATE() AS DATE); D.GENARESER IN (166); A.GENARESER IN (15); ….
- **TRIAGES_DIA**: Triages registrados hoy, excepto el código UA; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); ( EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C…; ….

## Indicadores
- **Tiempo de resultado de laboratorio**: Minutos entre la solicitud del examen (HCSFECSOL) y el resultado (HCRFECRES); si está pendiente, hasta la hora actual. Columna LABORATORIOS_DIA[TIEMPO_RESULTADO].

## Visuales
- **Leyenda de oportunidad**: Texto con los rangos del semáforo: 0-90 minutos, 91-120 minutos y 120 minutos o más.
- **Tabla en espera laboratorios**: Exámenes sin resultado con menos de 1.440 minutos (24 horas) desde la solicitud. Columnas DOCUMENTO, NOMBRE PACIENTE, EXAMEN, FECHA SOLICITUD, FECHA RESULTADO y TIEMPO RESULTADO.
- **Tabla laboratorios últimas 24 horas**: Exámenes con resultado cuya fecha de solicitud es hoy. Mismas columnas que la tabla de espera.

## Reglas de negocio
- **Semáforo de laboratorios**: En ambas tablas, verde de 0 a 90 minutos, amarillo de más de 90 hasta 120 y rojo de más de 120.
- **Una fila por ingreso**: Se conserva una sola solicitud por ingreso, la primera según la fecha de resultado y con las pendientes primero; un paciente con varios exámenes aparece una vez, con el pendiente si lo tiene.

## Observaciones
- **Título de la tabla de resultados**: El filtro es fecha de solicitud igual a hoy, no las últimas 24 horas.
- **Un examen por paciente**: La página no muestra todos los exámenes de cada paciente sino uno. Por confirmar si es el comportamiento esperado.
- **Leyenda y regla de 120 minutos**: La leyenda dice «120 minutos o más», pero el rojo empieza en más de 120; el valor exacto 120 queda en amarillo.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
