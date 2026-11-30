---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: CONSULTAS DIA
nombre_funcional: Oportunidad en la atención de consultas del día (triage II y III) (Sala Tucán)
bloque: Día
tablas: [ADMISIONES_DIA, CONSULTAS_DIA, EN_ESPERA_CONSULTA]
actualizado: 2026-11-30
version: 2
id_pagina: 2296f46c47b6da46ad17
---

# CONSULTAS DIA

## Propósito
Muestra en tiempo real la oportunidad de la consulta médica de urgencias, separada en triage II (mitad superior) y triage III (mitad inferior). En cada mitad hay una tabla de pacientes que esperan consulta y otra de pacientes ya atendidos, con semáforo. Se llega desde el botón de consulta de RESUMEN_D y el botón superior izquierdo regresa a RESUMEN_D.

## Fuentes de datos
- **ADMISIONES_DIA**: Triages con admisión cuya fecha de admisión es la del día de la última actualización; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CAST(B.AINFECING AS DATE)= CAST(GETDATE() AS DATE); ( EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C…; TU_E.ADNINGRES = B.OID; ….
- **CONSULTAS_DIA**: Triages de hoy con su admisión y su primer folio de historia clínica; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **EN_ESPERA_CONSULTA**: Ingresos de hoy que todavía no tienen folio de consulta; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: AB.ADNINGRESO = D.OID; (CAST(D.AINFECING AS DATE) = CAST(GETDATE() AS DATE)); C.HCNCLAURGTR IN (2, 7, 9, 16, 17, 18, 19); ….

## Indicadores
- **Tiempo de espera para consulta**: Minutos entre la admisión (AINFECING) y el primer folio de historia clínica (inicio de la consulta). Columna CONSULTAS_DIA[TIEMPO_ESPERA_CONS].
- **Tiempo en espera de consulta**: Minutos desde la admisión hasta el momento en que se consulta la página, para pacientes sin folio. Columna EN_ESPERA_CONSULTA[TIEMPO_ESPERA_CONSUL].

## Visuales
- **Tabla en espera consulta triage II**: Pacientes de triage II sin consulta con documento, nombre, tiempo en espera y triage asignado. Filtro TRIAGE_II = 1.
- **Tabla pacientes atendidos triage II**: Titulada «CONSULTAS REALIZADAS»; pacientes de triage II con hora de admisión, hora de consulta y tiempo de espera. Filtros TRIAGE_II = 1 y hora de consulta no vacía.
- **Tabla en espera consulta triage III**: Igual que la de triage II con el filtro TRIAGE_III = 1 (códigos III e IIIU).
- **Tabla pacientes atendidos triage III**: Igual que la de triage II con el filtro TRIAGE_III = 1.
- **Leyendas de oportunidad**: Textos sobre cada mitad con los rangos del semáforo de triage II y de triage III.

## Reglas de negocio
- **Semáforo triage II**: Verde de 0 a 15 minutos, amarillo de 16 a 30 y rojo de 31 o más.
- **Semáforo triage III**: Verde de 0 a 60 minutos, amarillo de 61 a 90 y rojo de 91 o más.
- **Marca de triage II**: TRIAGE_II vale 1 solo para el código II; IIP e IIS no entran en las tablas de triage II.
- **Marca de triage III**: TRIAGE_III vale 1 para los códigos III e IIIU.
- **Paciente en espera de consulta**: Ingreso de hoy, triage no confirmado (HCTCONFIR = 0) de las clasificaciones 2, 7, 9, 16, 17, 18 o 19 y sin ningún folio todavía.
- **Ingresos anulados**: CONSULTAS_DIA solo trae triages de hoy con ingreso de estado distinto de 2 (AINESTADO).
- **Triages fuera de esta página**: Los triages IV y V se atienden por consulta prioritaria (página CONSULTAS PRIORITARIAS).

## Observaciones
- **IIP e IIS excluidos**: Los códigos IIP e IIS se muestran como II pero no aparecen en las tablas de triage II. Por confirmar si deben incluirse.
- **Huecos en el semáforo**: En las tablas de atendidos de triage II los valores exactos de 16 y 31 minutos quedan sin color.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
