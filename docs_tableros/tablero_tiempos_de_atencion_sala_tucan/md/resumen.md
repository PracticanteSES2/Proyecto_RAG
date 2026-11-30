---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: RESUMEN
nombre_funcional: Datos históricos: resumen (inicio del bloque histórico) (Sala Tucán)
bloque: Histórico
tablas: [CONSULTA_URGENCIAS, Calendario, OPORTUNIDAD_TRIAGE, TIEMPO_HOSPI, TIEMPO_PARA_EGRESO, TIEMPO_URGENCIAS]
actualizado: 2026-11-30
version: 2
id_pagina: 83571f027d1f65d964df
---

# RESUMEN

## Propósito
Página de inicio del bloque histórico. Resume para el periodo elegido el tiempo para triage, entre triage y admisión, para consulta, para el egreso, el tiempo total en urgencias y el de los pacientes que se hospitalizan, con la evolución mensual de los tres primeros. Desde aquí se navega a la página histórica de cada etapa. Se llega desde RESUMEN_D y el botón superior izquierdo regresa a RESUMEN_D.

## Fuentes de datos
- **CONSULTA_URGENCIAS**: Triages desde el 01/01/2023 con admisión no anulada y su primer folio; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **OPORTUNIDAD_TRIAGE**: Triages desde el 01/01/2023, excepto el código UA; FECHA es la fecha del triage; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE)BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C.O…; ….
- **TIEMPO_HOSPI**: Solicitudes de hospitalización de ingresos desde el 01/01/2024; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: OidCatServicio IN (188); ServicioOid IN (1); CAST(AINFECING AS DATE) BETWEEN '2024-01-01' AND CAST(GETDATE() AS DATE); ….
- **TIEMPO_PARA_EGRESO**: Órdenes de salida desde el 01/01/2023 de todas las unidades; FECHA es la fecha de la orden; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….
- **TIEMPO_URGENCIAS**: Órdenes de salida desde el 01/01/2024 de pacientes de la unidad URGENCIAS; FECHA es la fecha de la orden; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: AA.Ingreso=B.AINCONSEC; OidCatServicio IN (188); ServicioOid IN (1); ….

## Indicadores
- **Tiempo promedio para atención en triage**: Minutos entre el turno del digiturno y el triage; los triages sin turno no cuentan. AVERAGE(OPORTUNIDAD_TRIAGE[MIN]).
- **Tiempo entre triage y admisión**: Minutos entre el triage y la admisión, sin MUERTO, II-G ni III-G. CALCULATE(AVERAGE(CONSULTA_URGENCIAS[MINUTOS_ADMISION]), NOT CONSULTA_URGENCIAS[TIPO_TRIAGE] IN {"MUERTO", "URGENCIA MEDICA OBSTETRICA - II-G", "URGENCIA OBSTETRICA - III-G"}).
- **Tiempo promedio para atención en consulta**: Minutos entre la admisión y el primer folio, solo triage I a V. CALCULATE(AVERAGE(CONSULTA_URGENCIAS[MINUTOS_CONSULTA]), CONSULTA_URGENCIAS[TIPO_TRIAGE] IN {"I", "II", "III", "IV", "V"}).
- **Tiempo promedio para el egreso**: Minutos entre el último folio y la orden de salida, egresos válidos de urgencias. CALCULATE(AVERAGE(TIEMPO_PARA_EGRESO[TIEMPO_EGRESO_OK]), TIEMPO_PARA_EGRESO[SUBGRUPO] = "URGENCIAS", TIEMPO_PARA_EGRESO[VALIDADOR] <> -1).
- **Tiempo promedio en urgencias (egreso)**: Horas entre la admisión y la orden de salida. AVERAGE(TIEMPO_URGENCIAS[TiempoMinutosSalidaUrgencias]).
- **Tiempo promedio en urgencias (hospitalización)**: Horas entre la admisión y el cierre de la solicitud de hospitalización. AVERAGE(TIEMPO_HOSPI[TIEMPO_HOSPI]).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran cada tabla por su propia FECHA.
- **Tarjetas de triage, admisión y consulta**: Los tres primeros indicadores en minutos, con los filtros de tipo de triage indicados.
- **Gráfico de áreas de tiempos por mes**: Por año y mes, promedio en minutos de TIEMPO PARA TRIAGE, TIEMPO PARA ADMISIÓN y TIEMPO PARA ATENCIÓN EN CONSULTA, sin filtro de tipo de triage. Sus filtros sobre TIEMPO_PARA_EGRESO no tienen efecto.
- **Medidor de egreso**: Tiempo promedio para el egreso en minutos; escala de 0 a 60.
- **Tarjetas de tiempo en urgencias**: Tiempo promedio en urgencias del egreso y de la hospitalización, en horas.
- **Botones de navegación**: Llevan a RESUMEN_D (regreso), TIEMPO TRIAGE, TIEMPO TRIAGE-ADMISION, TIEMPO PARA CONSULTA, INICIO TRATAMIENTO HISTORICOS, OBSERVACIÓN HISTORICO, EXAMENES, IMAGENES, INTERCONSULTAS HISTORICO, TIEMPO EGRESO, TIEMPO HOSPI y TIEMPO ESTANCIA.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Año», «Date Mes».

## Reglas de negocio
- **Fecha de cada tabla**: OPORTUNIDAD_TRIAGE se filtra por fecha del triage, CONSULTA_URGENCIAS y TIEMPO_HOSPI por fecha de admisión, y TIEMPO_PARA_EGRESO y TIEMPO_URGENCIAS por fecha de la orden de salida.
- **Datos desde 2024**: Los indicadores de tiempo en urgencias solo tienen datos desde el 01/01/2024.

## Observaciones
- **Criterios de triage distintos**: Las tarjetas de admisión y de consulta filtran tipos de triage distintos y el gráfico no filtra ninguno; pueden no coincidir. Por confirmar el criterio común.
- **Horas en columna de minutos**: TiempoMinutosSalidaUrgencias está en horas pese a su nombre.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
