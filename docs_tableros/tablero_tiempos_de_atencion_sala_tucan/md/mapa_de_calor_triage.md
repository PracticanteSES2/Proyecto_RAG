---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: MAPA DE CALOR TRIAGE
nombre_funcional: Mapa de calor de tiempos de triage (Sala Tucán)
bloque: Histórico
tablas: [Calendario, OPORTUNIDAD_TRIAGE]
actualizado: 2026-11-30
version: 2
id_pagina: 7acdd524535fcbd87458
---

# MAPA DE CALOR TRIAGE

## Propósito
Muestra el tiempo promedio para triage por día de la semana y hora del triage, con color de verde (menor tiempo) a rojo (mayor tiempo), y la distribución de triages por clasificación. Sirve para ver los días y horas con más demora en triage y planear el personal. Se llega desde RESUMEN_D, TIEMPO TRIAGE y LLEGADAS.

## Fuentes de datos
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **OPORTUNIDAD_TRIAGE**: Triages desde el 01/01/2023, excepto el código UA; FECHA es la fecha del triage; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE)BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C.O…; ….

## Indicadores
- **Tiempo promedio para triage**: Minutos entre la toma del turno y el registro del triage, por tramo horario y día de la semana. AVERAGE(OPORTUNIDAD_TRIAGE[MIN]).
- **Cantidad por clasificación**: Número de triages por clasificación. DISTINCTCOUNT(OPORTUNIDAD_TRIAGE[OID_TRIAGE]).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha del triage.
- **Mapa de calor de triage**: Matriz con filas tramo horario del triage (TramoHorario), columnas día de la semana (DIA_SEMANA) y valor el promedio de MIN en minutos.
- **Gráfico circular por clasificación**: Cantidad de triages por DESCRI_TRIGE, sin clasificaciones obstétricas ni MUERTO.
- **Botones de navegación**: Llevan a RESUMEN (regreso), a TIEMPO TRIAGE y a LLEGADAS.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Año», «Date Mes», «Date Día».

## Reglas de negocio
- **Color del mapa de calor**: Degradado relativo a los valores mostrados, verde para el mínimo y rojo para el máximo; no hay umbrales fijos.
- **Tramo horario del triage**: Hora del triage truncada a la hora en punto.
- **Día de la semana del triage**: Se calcula sobre la fecha del triage, de 1. LUNES a 7. DOMINGO.

## Observaciones
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
