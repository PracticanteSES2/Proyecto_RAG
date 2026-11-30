---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: ADMISIONES DIA
nombre_funcional: Oportunidad en las admisiones del día (Sala Tucán)
bloque: Día
tablas: [ADMISIONES_DIA, ESPERA_ADMISION, TRIAGES_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: b24476b72b1c4d97180b
---

# ADMISIONES DIA

## Propósito
Muestra la oportunidad de la admisión (registro administrativo o de facturación) después del triage: a la izquierda los pacientes con triage que aún no tienen admisión y su espera, y a la derecha los admitidos con hora del triage, hora de admisión y tiempo transcurrido, con semáforo. Se llega desde el botón de admisión de RESUMEN_D y el botón superior izquierdo regresa a RESUMEN_D.

## Fuentes de datos
- **ADMISIONES_DIA**: Triages con admisión cuya fecha de admisión es la del día de la última actualización; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CAST(B.AINFECING AS DATE)= CAST(GETDATE() AS DATE); ( EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C…; TU_E.ADNINGRES = B.OID; ….
- **ESPERA_ADMISION**: Triages sin admisión de las clasificaciones que requieren admisión, sin límite de fecha; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: AT.Documento = C.GPADOCUME COLLATE DATABASE_DEFAULT; CAST(AT.HoraEntrada AS DATE) = CAST(C.HCNFECINREG AS DATE); D.AINFECING IS NULL; ….
- **TRIAGES_DIA**: Triages registrados hoy, excepto el código UA; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); ( EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C…; ….

## Indicadores
- **Tiempo en espera de admisión**: Minutos desde el registro del triage hasta la hora actual, para triages sin admisión. Columna ESPERA_ADMISION[TIEMPO_ESPERA_ADMI].
- **Tiempo entre triage y admisión**: Minutos entre el registro del triage y la admisión. Columna ADMISIONES_DIA[TIEMPO_ESPERA].

## Visuales
- **Leyenda de oportunidad**: Texto con los rangos del semáforo: 0-10 minutos, 11-20 minutos y 21 minutos o más.
- **Tabla en espera admisión**: Columnas DOCUMENTO (registrado en el triage), PACIENTE y TIEMPO EN ESPERA.
- **Tabla pacientes con admisión**: Columnas DOCUMENTO, PACIENTE, HORA TRIAGE, HORA ADMISION y TIEMPO DE ESPERA. Sus filtros sobre TRIAGES_DIA (MIN no vacío y sin URGENCIA OBSTETRICA) no tienen efecto porque esa tabla no se relaciona con ADMISIONES_DIA.

## Reglas de negocio
- **Semáforo de admisión**: En ambas tablas, verde de 0 a 10 minutos, amarillo de 11 a 20 y rojo de 21 o más.
- **Paciente en espera de admisión**: Triage sin ingreso asociado, no confirmado (HCTCONFIR = 0) y con clasificación de identificador interno 2, 7, 9, 16, 17, 18 o 19.
- **Espera sin límite de fecha**: La lista de espera muestra todos los triages pendientes de admisión, sin importar el día.
- **Admisiones del día importadas**: La tabla de pacientes con admisión muestra el día de la última actualización del conjunto de datos, no necesariamente hoy.

## Observaciones
- **ADMISIONES_DIA en Import**: Entre actualizaciones la tabla de admitidos no cambia, mientras que la de espera (DirectQuery) sí. Por confirmar si debe pasarse a DirectQuery.
- **Identificadores de clasificación**: La correspondencia de los identificadores 2, 7, 9, 16, 17, 18 y 19 con los niveles I a V está por confirmar.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
