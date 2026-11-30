---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: INTERCONSULTAS
nombre_funcional: Interconsultas, histórico (Sala Tucán)
bloque: Histórico
tablas: [CONSULTA_URGENCIAS, Calendario, INTERCONSULTA]
actualizado: 2026-11-30
version: 2
id_pagina: 26925fb9635b71b8a321
---

# INTERCONSULTAS

## Propósito
En Power BI esta página se llama INTERCONSULTAS, igual que la página del día; aquí se documenta como INTERCONSULTAS HISTORICO para distinguirlas. Muestra el total de interconsultas solicitadas desde urgencias, las respondidas, el porcentaje de atención y, por año y mes, la cantidad y el tiempo promedio de respuesta en minutos. Se llega desde RESUMEN.

## Fuentes de datos
- **CONSULTA_URGENCIAS**: Triages desde el 01/01/2023 con admisión no anulada y su primer folio; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **INTERCONSULTA**: Por confirmar. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: A.GENARESER IN (166); C.HCFECFOL BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C.O…; ….

## Indicadores
- **Interconsultas solicitadas**: Número de interconsultas solicitadas. SUM(INTERCONSULTA[SOLICITUDES]).
- **Interconsultas respondidas**: Número de interconsultas con respuesta. SUM(INTERCONSULTA[RESPUESTAS]).
- **Porcentaje de atención**: Respondidas sobre solicitadas. Medida %ATENDIDO = SUM(INTERCONSULTA[RESPUESTAS]) / SUM(INTERCONSULTA[SOLICITUDES]).
- **Tiempo promedio de respuesta a interconsulta**: Minutos entre el folio de solicitud y el folio de respuesta, solo respondidas. AVERAGE(INTERCONSULTA[TIEMPO_RESPUESTA_INTERCONSULTA]).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha de solicitud.
- **Segmentador de especialidad**: Filtra por la especialidad solicitada, INTERCONSULTA[GEEDESCRI].
- **Tarjetas de solicitadas, respondidas y porcentaje**: Muestran los tres primeros indicadores.
- **Gráfico de interconsultas y tiempo por mes**: Columnas con el conteo distinto de OID_SOLICITUD y línea con el tiempo promedio de respuesta en minutos, por año y mes. Su filtro sobre CONSULTA_URGENCIAS[TIPO_TRIAGE] no tiene efecto.
- **Botón de regreso**: Lleva a RESUMEN.

## Reglas de negocio
- **Tiempo solo de respondidas**: El tiempo de respuesta histórico se mide en minutos y solo existe para interconsultas respondidas; en INTERCONSULTAS DIA se mide en horas.

## Observaciones
- **Interconsultas de hoy excluidas**: La sentencia compara la fecha y hora del folio con la fecha de hoy sin hora, por lo que excluye las solicitadas hoy después de la medianoche. Efecto menor.
- **Nombre repetido**: Se recomienda renombrar la página en Power BI para no confundirla con la del día.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
