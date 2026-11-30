---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: OBSERVACIÓN HISTORICO
nombre_funcional: Observación, histórico (Sala Tucán)
bloque: Histórico
tablas: [CONSULTA_URGENCIAS, Calendario, INICIO_TRAT_HIST, OBSERV_HIST]
actualizado: 2026-11-30
version: 2
id_pagina: e5863de0e53c16e17293
---

# OBSERVACIÓN HISTORICO

## Propósito
Muestra por año y mes la cantidad de pacientes que pasaron por observación y el tiempo promedio que permanecieron en ella. Se llega desde RESUMEN.

## Fuentes de datos
- **CONSULTA_URGENCIAS**: Triages desde el 01/01/2023 con admisión no anulada y su primer folio; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **INICIO_TRAT_HIST**: Ingresos desde el 01/01/2023 con primer folio en urgencias e ingreso por enfermería; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: B.ADNINGRES = A.OID; Z.ADNINGRESO = A.OID; (CAST(Z.HCFECFOL AS date)BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE)); ….
- **OBSERV_HIST**: Ingresos desde el 01/01/2023 con primer folio en urgencias, estancia iniciada y fin de observación definido; FECHA es la fecha de egreso; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: B.ADNINGRES = A.OID; Z.ADNINGRESO = A.OID; (CAST(Z.HCFECFOL AS date) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE)); ….

## Indicadores
- **Pacientes observados**: Número de ingresos que terminaron la observación. DISTINCTCOUNT(OBSERV_HIST[INGRESO]).
- **Tiempo en observación**: Minutos entre el inicio de la estancia y el fin de la observación (solicitud de hospitalización o egreso). AVERAGE(OBSERV_HIST[TIEMPO_OBSERVACION]).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha de egreso.
- **Gráfico de observados y tiempo por mes**: Columnas PACIENTES OBSERVADOS y línea TIEMPO EN OBSERVACIÓN en minutos, por año y mes. Sus filtros sobre CONSULTA_URGENCIAS e INICIO_TRAT_HIST no tienen efecto.
- **Botón de regreso**: Lleva a RESUMEN.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Año», «Date Mes», «Date Día».

## Reglas de negocio
- **Fecha de la tabla**: El filtro por año y mes usa la fecha de egreso del paciente.

## Observaciones
- **Pacientes sin egreso**: Los pacientes cuya observación terminó con solicitud de hospitalización y aún no tienen egreso quedan sin fecha y no se ubican en ningún mes. Por confirmar si la fecha debería ser la del fin de la observación.
- **Filtro de 240 minutos sin efecto**: El visual parece pensado para excluir tiempos de más de 240 minutos (TIEMPO_INGRESO < 241), pero el filtro está sobre INICIO_TRAT_HIST y no se aplica.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
