---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: HOSPITALIZACION DIA
nombre_funcional: Oportunidad en la hospitalización del día (Sala Tucán)
bloque: Día
tablas: [ADMISIONES_DIA, CONSULTAS_DIA, ESPERA_HOSPITALIZACION, HOSPITALIZACION_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: 8ee2c268320094ea4787
---

# HOSPITALIZACION DIA

## Propósito
Muestra la oportunidad en la asignación de cama para los pacientes de urgencias que requieren hospitalización: los que esperan cama, los que están en remisión a otra institución y los que recibieron cama hoy. Todos los tiempos de la página están en horas. Se llega desde el botón de hospitalización de RESUMEN_D y el botón superior izquierdo regresa a RESUMEN_D.

## Fuentes de datos
- **ADMISIONES_DIA**: Triages con admisión cuya fecha de admisión es la del día de la última actualización; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CAST(B.AINFECING AS DATE)= CAST(GETDATE() AS DATE); ( EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C…; TU_E.ADNINGRES = B.OID; ….
- **CONSULTAS_DIA**: Triages de hoy con su admisión y su primer folio de historia clínica; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **ESPERA_HOSPITALIZACION**: Solicitudes de hospitalización activas de pacientes que ocupan una cama de urgencias, sin límite de fecha; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: (A.EstadoOid IN (1, 2, 3)); (A.OidCatServicio = 188); (A.ServicioOid = 1); ….
- **HOSPITALIZACION_DIA**: Por confirmar. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: OidCatServicio = 188; ServicioOid = 1; FecAsigCama IS NOT NULL; ….

## Indicadores
- **Tiempo en espera de hospitalización**: Horas desde la solicitud de hospitalización (SsFechaC) hasta la hora actual. Columna ESPERA_HOSPITALIZACION[TIEMPO_PARA_HOSPITALIZACION].
- **Tiempo para hospitalización**: Horas entre la solicitud de hospitalización y la asignación de cama (FecAsigCama). Columna HOSPITALIZACION_DIA[TIEMPO_PARA_HOSPITALIZACION].

## Visuales
- **Leyenda de oportunidad**: Texto con los rangos del semáforo: 0-4 horas, 5-6 horas y 7 horas o más.
- **Tabla en espera hospitalización**: Columnas DOCUMENTO, PACIENTE y TIEMPO ESPERA. Filtro: pacientes que no están en remisión.
- **Tabla pacientes en remisión**: Mismas columnas que la de espera. Filtro: pacientes con remisión registrada.
- **Tabla pacientes hospitalizados**: Columnas DOCUMENTO, PACIENTE, HORA_SOLICITUD, HORA_ASIGNACION y TIEMPO ESPERA. Su filtro sobre CONSULTAS_DIA no tiene efecto.

## Reglas de negocio
- **Semáforo de hospitalización**: En las tablas de espera y de remisión, verde de 0 a 4 horas, amarillo de 5 a 6 y rojo de 7 o más.
- **Semáforo de hospitalizados**: Verde de 0 a 4 horas, amarillo de 5 a menos de 6 y rojo de 7 o más.
- **Paciente en remisión**: Su ingreso tiene registro en PLANILLAUSUARIO.Con_RemisionMaestro_new; se muestra aparte y no en la lista de espera.
- **Pacientes hospitalizados**: Solicitudes del área de servicio 166 con fecha de asignación de cama igual a hoy.
- **Horas con DATEDIFF**: Las horas cuentan cambios de hora; 1 hora y 59 minutos se muestran como 1.

## Observaciones
- **Hueco en el semáforo de hospitalizados**: En la tabla de hospitalizados el valor de 6 horas queda sin color.
- **Estados de la solicitud**: Los estados 1, 2 y 3 se interpretan como solicitudes activas. Por confirmar su significado.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
