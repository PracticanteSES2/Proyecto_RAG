---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: TIEMPOS TRIAGE DIA
nombre_funcional: Oportunidad en la atención de triage del día (Sala Tucán)
bloque: Día
tablas: [EN ESPERA TRIAGE, TRIAGES_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: b7c837a0d78d9991053d
---

# TIEMPOS TRIAGE DIA

## Propósito
Muestra en tiempo real la oportunidad del triage: a la izquierda los turnos del digiturno que esperan triage y cuánto llevan, y a la derecha los pacientes clasificados hoy con la hora del turno, la hora del triage y la espera, con semáforo. Se llega desde el botón de triage de RESUMEN_D y el botón superior izquierdo regresa a RESUMEN_D.

## Fuentes de datos
- **EN ESPERA TRIAGE**: Turnos del digiturno pendientes de triage, sin límite de fecha; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: B.HCCESTADO = 0; B.HCNCONCOTRI IN (1, 2, 3, 4, 5, 6, 7, 17); CAST(B.HCCFECTUR AS DATE) = CAST(GETDATE() AS DATE); ….
- **TRIAGES_DIA**: Triages registrados hoy, excepto el código UA; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); ( EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C…; ….

## Indicadores
- **Tiempo en espera de triage**: Minutos desde la toma del turno hasta la hora actual, para turnos sin triage. Columna EN ESPERA TRIAGE[TIEMPO_MAX_ESPERA_PAC].
- **Tiempo de espera para triage**: Minutos entre la toma del turno (hora digiturno) y el registro del triage. Columna TRIAGES_DIA[MIN].

## Visuales
- **Leyenda de oportunidad**: Texto con los rangos del semáforo: 0-15 minutos, 16-30 minutos y 31 minutos o más.
- **Tabla en espera triage**: Columnas TURNO, PACIENTE (nombre en el digiturno) y TIEMPO EN ESPERA.
- **Tabla pacientes atendidos en triage**: Columnas DOCUMENTO, NOMBRE, HORA DIGITURNO, HORA TRIAGE y TIEMPO DE ESPERA. Filtros: MIN no vacío (excluye pacientes sin turno) y clasificación distinta de URGENCIA OBSTETRICA (III-G).

## Reglas de negocio
- **Semáforo de triage**: En ambas tablas, verde de 0 a 15 minutos, amarillo de 16 a 30 y rojo de 31 o más.
- **Turno en espera de triage**: Turno con estado 0 en el digiturno (HCCESTADO = 0) y concepto de turno 1 a 7 o 17 (HCNCONCOTRI).
- **Espera sin límite de fecha**: Un turno pendiente de días anteriores sigue en la tabla de espera con su tiempo acumulado hasta que cambie de estado.
- **Nombre del paciente en espera**: Se obtiene cruzando turno y fecha con PLANILLAUSUARIO.AdmisionTriage; si no hay cruce queda vacío.
- **Pacientes atendidos**: Triages con fecha de HCTFECTRI igual a hoy, excepto el código UA.

## Observaciones
- **Turnos sin cerrar**: Los turnos de días anteriores que nunca se cerraron inflan la lista de espera. Por confirmar si debe limitarse a los turnos del día.
- **Significado de los conceptos de turno**: Los conceptos 1 a 7 y 17 de HCNCONCOTRI no están descritos. Por confirmar.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
