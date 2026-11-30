---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: LLEGADAS
nombre_funcional: Mapa de calor de llegadas (Sala Tucán)
bloque: Histórico
tablas: [Calendario, OPORTUNIDAD_TRIAGE]
actualizado: 2026-11-30
version: 2
id_pagina: 951f4c3b10ca05041b17
---

# LLEGADAS

## Propósito
Muestra cuántos pacientes llegan al servicio por día de la semana y hora de llegada (hora del turno del digiturno), con color de verde a rojo. Sirve para reconocer los picos de demanda y anticipar la carga asistencial. Se llega desde MAPA DE CALOR TRIAGE.

## Fuentes de datos
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **OPORTUNIDAD_TRIAGE**: Triages desde el 01/01/2023, excepto el código UA; FECHA es la fecha del triage; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE)BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C.O…; ….

## Indicadores
- **Llegadas**: Número de triages con documento registrado y hora de llegada. COUNT(OPORTUNIDAD_TRIAGE[GPADOCUME]).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha del triage.
- **Mapa de calor de llegadas**: Matriz con filas tramo horario de llegada (TramoHorario_Llegada), columnas día de la semana (DIA_SEMANA) y valor el número de llegadas. Filtro: hora de llegada no vacía.
- **Botón de regreso**: Lleva a MAPA DE CALOR TRIAGE.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Año», «Date Mes», «Date Día».

## Reglas de negocio
- **Color del mapa de calor**: Degradado verde, amarillo y rojo relativo a los valores mostrados.
- **Conteo de triages**: Se cuentan triages, no pacientes distintos; un paciente con dos triages cuenta dos veces.
- **Solo con turno**: Solo cuentan los triages con turno de digiturno (con hora de llegada).

## Observaciones
- **Día de la semana del triage**: El día corresponde a la fecha del triage, no a la del turno; solo difieren si turno y triage caen en días distintos.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
