---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: MAPA DE CALOR TRATAMIENTOS
nombre_funcional: Mapa de calor del tiempo para inicio de tratamiento (Sala Tucán)
bloque: Histórico
tablas: [CONSULTA_URGENCIAS, Calendario, INICIO_TRAT_HIST, OPORTUNIDAD_TRIAGE]
actualizado: 2026-11-30
version: 2
id_pagina: 5248d20f8b9778b19659
---

# MAPA DE CALOR TRATAMIENTOS

## Propósito
Muestra el tiempo promedio para inicio de tratamiento por día de la semana y hora del ingreso por enfermería, con color de verde a rojo. Se llega desde INICIO TRATAMIENTO HISTORICOS.

## Fuentes de datos
- **CONSULTA_URGENCIAS**: Triages desde el 01/01/2023 con admisión no anulada y su primer folio; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **INICIO_TRAT_HIST**: Ingresos desde el 01/01/2023 con primer folio en urgencias e ingreso por enfermería; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: B.ADNINGRES = A.OID; Z.ADNINGRESO = A.OID; (CAST(Z.HCFECFOL AS date)BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE)); ….
- **OPORTUNIDAD_TRIAGE**: Triages desde el 01/01/2023, excepto el código UA; FECHA es la fecha del triage; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE)BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C.O…; ….

## Indicadores
- **Tiempo promedio inicio tratamiento**: Minutos entre el primer folio en urgencias y el inicio de la estancia, por tramo horario y día de la semana. CALCULATE(AVERAGE(INICIO_TRAT_HIST[TIEMPO_INGRESO]), INICIO_TRAT_HIST[TIEMPO_INGRESO] < 241).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha de admisión.
- **Mapa de calor de tratamientos**: Matriz con filas tramo horario del ingreso (TramoHorario_ING), columnas día de la semana (DIA_SEMANA_TRAT, sobre la fecha de admisión) y valor el promedio de TIEMPO_INGRESO. Filtro: TIEMPO_INGRESO menor que 241; su filtro sobre CONSULTA_URGENCIAS no tiene efecto.
- **Botón de regreso**: Lleva a INICIO TRATAMIENTO HISTORICOS.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Mes», «Date Día».

## Reglas de negocio
- **Color del mapa de calor**: Degradado verde, amarillo y rojo relativo a los valores mostrados.
- **Límite de 4 horas**: Se excluyen los tiempos de 241 minutos o más.

## Observaciones
- **Orden del tramo horario**: TramoHorario_ING es texto; las filas pueden ordenarse alfabéticamente (por ejemplo «01:00 p. m.» junto a «01:00 a. m.»). Se recomienda cargarla como hora o agregar una columna de orden.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
