---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: MAPA DE CALOR ADMISIONES
nombre_funcional: Mapa de calor del tiempo entre triage y admisión (Sala Tucán)
bloque: Histórico
tablas: [CONSULTA_URGENCIAS, Calendario, OPORTUNIDAD_TRIAGE]
actualizado: 2026-11-30
version: 2
id_pagina: 968cde3ff2eafbeaf0c9
---

# MAPA DE CALOR ADMISIONES

## Propósito
Muestra el tiempo promedio entre triage y admisión por día de la semana y hora de la admisión, con color de verde a rojo. No estaba en la documentación versión 1. Se llega desde TIEMPO TRIAGE-ADMISION.

## Fuentes de datos
- **CONSULTA_URGENCIAS**: Triages desde el 01/01/2023 con admisión no anulada y su primer folio; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **OPORTUNIDAD_TRIAGE**: Triages desde el 01/01/2023, excepto el código UA; FECHA es la fecha del triage; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE)BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C.O…; ….

## Indicadores
- **Tiempo promedio para admisión**: Minutos entre el registro del triage y la admisión, por tramo horario y día de la semana. AVERAGE(CONSULTA_URGENCIAS[MINUTOS_ADMISION]).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha de admisión.
- **Mapa de calor de admisiones**: Matriz con filas tramo horario de la admisión (TramoHorario_ADM), columnas día de la semana (DIA_SEMANA_CONSULTA) y valor el promedio de MINUTOS_ADMISION. Filtros: día de la semana no vacío y MINUTOS_ADMISION mayor o igual a 0.
- **Botón de regreso**: Lleva a TIEMPO TRIAGE-ADMISION.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Año», «Date Mes», «Date Día».

## Reglas de negocio
- **Color del mapa de calor**: Degradado de verde (mínimo) a rojo (máximo) relativo a los valores mostrados.
- **Tiempos negativos excluidos**: Se excluyen las admisiones registradas antes que el triage.

## Observaciones
- **Día de la semana de la consulta**: El día se calcula sobre la fecha del primer folio (consulta), mientras que la hora es la de la admisión. Por confirmar si debería usarse la fecha de admisión.
- **Sin exclusión de clasificaciones**: A diferencia de TIEMPO TRIAGE-ADMISION, esta matriz no excluye clasificaciones obstétricas ni MUERTO.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
