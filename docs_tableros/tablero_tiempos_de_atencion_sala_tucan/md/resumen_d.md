---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: RESUMEN_D
nombre_funcional: Resumen día (página de inicio del tablero) (Sala Tucán)
bloque: Día
tablas: [CONSULTAS_DIA, CONSULTA_URGENCIAS, Calendario, HOSPITALIZACION_DIA, TIEMPO_EGRESO_DIA, TIEMPO_PARA_EGRESO, TRIAGES_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: 803c68eee28de549b6c2
---

# RESUMEN_D

## Propósito
Página de inicio del tablero y única visible en modo lectura. Muestra el recorrido del paciente en urgencias como un diagrama con un botón sobre cada etapa para entrar a su detalle del día y, abajo, cuatro indicadores del día: tiempo para triage, para consulta, para el egreso y para hospitalización. Desde aquí se entra también al bloque histórico.

## Fuentes de datos
- **CONSULTAS_DIA**: Triages de hoy con su admisión y su primer folio de historia clínica; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **CONSULTA_URGENCIAS**: Triages desde el 01/01/2023 con admisión no anulada y su primer folio; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **HOSPITALIZACION_DIA**: Por confirmar. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: OidCatServicio = 188; ServicioOid = 1; FecAsigCama IS NOT NULL; ….
- **TIEMPO_EGRESO_DIA**: Órdenes de salida de hoy de todas las unidades; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….
- **TIEMPO_PARA_EGRESO**: Órdenes de salida desde el 01/01/2023 de todas las unidades; FECHA es la fecha de la orden; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….
- **TRIAGES_DIA**: Triages registrados hoy, excepto el código UA; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); ( EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C…; ….

## Indicadores
- **Tiempo promedio para triage**: Minutos entre la toma del turno en el digiturno y el registro del triage, para los triages de hoy. AVERAGE(TRIAGES_DIA[TIEMPO_PARA_TRIAGE_DIA]); los pacientes sin turno cuentan con 0 minutos.
- **Tiempo promedio para consulta urgencias**: Minutos entre la admisión y el primer folio de historia clínica, para los triages de hoy. AVERAGE(CONSULTAS_DIA[TIEMPO_CONSULTA]); los pacientes sin folio no cuentan.
- **Tiempo promedio para el egreso**: Minutos entre el último folio y la orden de salida, para órdenes de hoy de la unidad URGENCIAS con tiempo válido. CALCULATE(AVERAGE(TIEMPO_EGRESO_DIA[TIEMPO_EGRESO_OK]), TIEMPO_EGRESO_DIA[SUBGRUPO] = "URGENCIAS", TIEMPO_EGRESO_DIA[VALIDADOR] <> -1).
- **Tiempo promedio para hospitalización**: Horas entre la solicitud de hospitalización y la asignación de cama, para las camas asignadas hoy. AVERAGE(HOSPITALIZACION_DIA[TIEMPO_PARA_HOSPITALIZACION]).
- **Fecha de los datos**: Día al que corresponden los datos mostrados. MAX(Calendario[FECHA]).

## Visuales
- **Diagrama de flujo con botones**: Imagen con las etapas de urgencias y un botón sobre cada una hacia TIEMPOS TRIAGE DIA, ADMISIONES DIA, CONSULTAS DIA, CONSULTAS PRIORITARIAS, INGRESOS DIA, PACIENTES EN OBSERVACION, INTERCONSULTAS DIA, LABORATORIOS, IMAGENES DIA, HOSPITALIZACION DIA y EGRESOS DIA.
- **Botones al histórico**: En la esquina superior derecha, un botón lleva a MAPA DE CALOR TRIAGE y otro a RESUMEN, inicio del bloque histórico.
- **Tarjeta fecha de los datos**: Muestra el máximo de TRIAGES_DIA[FECHA].
- **Tarjeta tiempo para triage**: Promedio de TRIAGES_DIA[TIEMPO_PARA_TRIAGE_DIA] en minutos, sin filtros.
- **Tarjeta tiempo para consulta**: Promedio de CONSULTAS_DIA[TIEMPO_CONSULTA] en minutos. Su filtro (excluye MUERTO, II-G y III-G) está sobre CONSULTA_URGENCIAS, tabla sin relación, y no tiene efecto.
- **Medidor de egreso**: Promedio de TIEMPO_EGRESO_DIA[TIEMPO_EGRESO_OK] en minutos con SUBGRUPO = URGENCIAS y VALIDADOR distinto de -1; escala de 0 a 60.
- **Medidor de hospitalización**: Promedio de HOSPITALIZACION_DIA[TIEMPO_PARA_HOSPITALIZACION] en horas; escala de 0 a 60. Su filtro sobre TIEMPO_PARA_EGRESO[SUBGRUPO] no tiene efecto.
- **Nombres de campos**: Nombres de los campos en el informe: tarjeta «Última fecha: FECHA».

## Reglas de negocio
- **Recálculo en tiempo real**: Los cuatro indicadores se recalculan al abrir o actualizar la página porque sus tablas están en DirectQuery.
- **Egresos válidos en el resumen**: El indicador de egreso solo promedia egresos de la unidad URGENCIAS con tiempo mayor que 0 y hasta 720 minutos.
- **Unidades de la página**: Hospitalización está en horas; triage, consulta y egreso están en minutos.

## Observaciones
- **Pacientes sin turno en el promedio de triage**: La tarjeta cuenta con 0 minutos a los pacientes sin turno, mientras que la tabla de atendidos de TIEMPOS TRIAGE DIA los excluye; el promedio de la tarjeta puede ser menor. Por confirmar el criterio.
- **Escalas de los medidores**: La escala de 0 a 60 del medidor de hospitalización está en horas y la del medidor de egreso en minutos.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
