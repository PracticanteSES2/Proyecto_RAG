---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: EGRESOS DIA
nombre_funcional: Oportunidad en los egresos del día (Sala Tucán)
bloque: Día
tablas: [ADMISIONES_DIA, CONSULTAS_DIA, EGRESOS_DIA, ESPERA_EGRESO]
actualizado: 2026-11-30
version: 2
id_pagina: a72e51c2a88d97326033
---

# EGRESOS DIA

## Propósito
Muestra la oportunidad del egreso de urgencias: a la izquierda los pacientes con indicación médica de salida que aún no tienen orden de salida y cuánto llevan, y a la derecha los egresos del día con la hora del último folio, la hora de salida y el tiempo para el egreso, con semáforo. Se llega desde el botón de egreso de RESUMEN_D y el botón superior izquierdo regresa a RESUMEN_D.

## Fuentes de datos
- **ADMISIONES_DIA**: Triages con admisión cuya fecha de admisión es la del día de la última actualización; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CAST(B.AINFECING AS DATE)= CAST(GETDATE() AS DATE); ( EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C…; TU_E.ADNINGRES = B.OID; ….
- **CONSULTAS_DIA**: Triages de hoy con su admisión y su primer folio de historia clínica; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **EGRESOS_DIA**: Órdenes de salida de hoy de pacientes de la unidad URGENCIAS; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….
- **ESPERA_EGRESO**: Por confirmar. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: hcitipind in (5,6); fol.genareser=166; OIDSERVICIO = 37; ….

## Indicadores
- **Tiempo en espera de egreso**: Minutos desde el folio con la indicación de salida hasta la hora actual. Columna ESPERA_EGRESO[TIEMPO_PARA_EGRESO].
- **Tiempo para el egreso**: Minutos entre el último folio de historia clínica del ingreso y la orden de salida. Columna EGRESOS_DIA[TIEMPO_EGRESO_OK].

## Visuales
- **Leyenda de oportunidad**: Texto con los rangos del semáforo: 0-60 minutos, 61-90 minutos y 91 minutos o más.
- **Tabla en espera egreso**: Columnas DOCUMENTO, PACIENTE y TIEMPO DE ESPERA. Filtro: menos de 361 minutos.
- **Tabla egresos**: Columnas DOCUMENTO, PACIENTE, HORA FOLIO SALIDA (último folio), HORA SALIDA (orden de salida) y TIEMPO PARA EGRESO. Filtro: tiempo mayor que 0 y menor que 361 minutos; su filtro sobre CONSULTAS_DIA[HORA_CONSULTA] no tiene efecto.

## Reglas de negocio
- **Semáforo de egresos**: En la tabla de egresos, verde de 0 a 60 minutos, amarillo de 61 a 90, rojo de 91 o más y naranja para valores negativos.
- **Semáforo de espera de egreso**: Verde de 0 a menos de 60 minutos, amarillo de 61 a menos de 90 y rojo de 91 o más.
- **Límite de 6 horas**: Ambas tablas muestran solo tiempos menores que 361 minutos; el indicador de RESUMEN_D usa el criterio de validez de 1 a 720 minutos.

## Observaciones
- **Huecos en el semáforo de espera**: En la tabla de espera los valores de 60 y 90 minutos quedan sin color.
- **Tipos de indicación 5 y 6**: Se interpretan como indicaciones de salida o alta. Por confirmar.
- **Espera sin excluir egresados**: La lista de espera no excluye pacientes que ya tienen egreso (esas condiciones están comentadas en la sentencia SQL); el filtro de 6 horas limita el efecto. Por confirmar.
- **Límites distintos**: La tabla usa 360 minutos y el indicador del resumen 720. Por confirmar cuál es el criterio oficial.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
