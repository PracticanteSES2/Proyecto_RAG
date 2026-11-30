---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: CONSULTAS PRIORITARIAS
nombre_funcional: Consultas prioritarias del día (Sala Tucán)
bloque: Día
tablas: [EN_OBSERVACION, PRIORITARIAS_DIA, TRIAGES_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: 6fe5e7a6af120dd16746
---

# CONSULTAS PRIORITARIAS

## Propósito
Muestra las citas de consulta prioritaria del día: cuántas hay asignadas, cómo se reparten por médico y por hora, y el detalle de cada cita con la hora de asignación y la hora programada. Según los rótulos del resumen del día, esta consulta atiende triage IV y V. Se llega desde el botón de consulta prioritaria de RESUMEN_D y el botón superior izquierdo regresa a RESUMEN_D.

## Fuentes de datos
- **EN_OBSERVACION**: Pacientes con ingreso en los últimos 10 días que siguen en observación; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: B.ADNINGRES = A.OID; Z.ADNINGRESO = A.OID; (CAST(Z.HCFECFOL AS date)BETWEEN CAST(GETDATE()-10 AS DATE) AND CAST(GETDATE() AS DATE)); ….
- **PRIORITARIAS_DIA**: Citas con actividad PRIORITARIA programadas para hoy; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: CAST(CITAS_MEDICAS.CCMFECCIT AS DATE) = CAST(GETDATE() AS DATE); CMANOMBRE LIKE '%PRIORITARIA%'; CITAS_MEDICAS.CCMPACDOC NOT IN('30','31','32','33','34','35','36','37','38','39'); ….
- **TRIAGES_DIA**: Triages registrados hoy, excepto el código UA; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); ( EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C…; ….

## Indicadores
- **Consultas asignadas**: Número de citas prioritarias de hoy no anuladas. DISTINCTCOUNT(PRIORITARIAS_DIA[OID]).
- **Tiempo de espera de consulta prioritaria**: Minutos entre la asignación de la cita (CCMFECASI) y la hora programada (CCMFECCIT). Columna PRIORITARIAS_DIA[TIEMPO_ESPERA_PRIORITARIA].

## Visuales
- **Matriz citas por médico y tramo horario**: Filas TRAMO HORARIO (hora programada), columnas nombre del médico y valor número de citas, DISTINCTCOUNT(PRIORITARIAS_DIA[OID]).
- **Tarjeta consultas asignadas**: Conteo distinto de citas del día no anuladas.
- **Segmentador de médico**: Filtra la página por PRIORITARIAS_DIA[NOMBRE_MEDICO].
- **Tabla consultas prioritarias**: Columnas DOCUMENTO, PACIENTE, HORA ASIGNACION, HORA CONSULTA (hora programada), MÉDICO y TIEMPO ESPERA. Sin semáforo efectivo; su filtro sobre EN_OBSERVACION no tiene efecto.

## Reglas de negocio
- **Semáforo de citas por hora**: En la matriz, rojo para 0 o 1 cita por hora y médico, amarillo para 2 y verde para 3; con 4 o más la celda queda sin color.
- **Cita prioritaria**: Cita cuya actividad (CMNTIPACT.CMANOMBRE) contiene la palabra PRIORITARIA.
- **Citas anuladas**: Filtro de página que excluye el estado ANULADO. Los estados son REGISTRADO (0), ANULADO (1) y CONFIRMADO (2).
- **Documentos excluidos**: Se excluyen las citas con CCMPACDOC entre 30 y 39.

## Observaciones
- **Interpretación del semáforo de citas**: El significado de los colores por número de citas está por confirmar con el área.
- **Espera real no medida**: El tiempo mide la anticipación de la cita, no la espera real; la fecha de cumplimiento (CCMFECCUM) está en la tabla pero no se usa. Por confirmar.
- **Valores de CCMPACDOC**: El significado de los valores 30 a 39 excluidos está por confirmar.
- **Reglas de color sin efecto**: Las reglas de color de la tabla de detalle se refieren a TRIAGES_DIA[MIN], que no está en la tabla.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
