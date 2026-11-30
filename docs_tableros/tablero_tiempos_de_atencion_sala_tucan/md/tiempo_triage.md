---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: TIEMPO TRIAGE
nombre_funcional: Tiempo de triage histórico (Sala Tucán)
bloque: Histórico
tablas: [Calendario, OPORTUNIDAD_TRIAGE]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionf0494d4895ca148b5b76
---

# TIEMPO TRIAGE

## Propósito
Muestra por año y mes la cantidad de triages y el tiempo promedio entre la toma del turno y el triage, para relacionar la demanda con la oportunidad. Se llega desde RESUMEN y desde MAPA DE CALOR TRIAGE.

## Fuentes de datos
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **OPORTUNIDAD_TRIAGE**: Triages desde el 01/01/2023, excepto el código UA; FECHA es la fecha del triage; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE)BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C.O…; ….

## Indicadores
- **Cantidad de triages**: Número de triages. DISTINCTCOUNT(OPORTUNIDAD_TRIAGE[OID_TRIAGE]).
- **Tiempo promedio para triage**: Minutos entre la toma del turno en el digiturno y el registro del triage; los triages sin turno no cuentan. AVERAGE(OPORTUNIDAD_TRIAGE[MIN]).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha del triage.
- **Segmentador tipo de triage**: Filtra por OPORTUNIDAD_TRIAGE[DESCRI_TRIGE]; la lista excluye las clasificaciones obstétricas y MUERTO, así que solo ofrece I, II, III, IV y V.
- **Gráfico de triages y tiempo por mes**: Columnas CANTIDAD DE TRIAGES y línea con el promedio de MIN en minutos, por año y mes.
- **Botones de navegación**: Llevan a RESUMEN (regreso) y a MAPA DE CALOR TRIAGE.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Año», «Date Mes», «Date Día».

## Reglas de negocio
- **Sin selección de triage**: Si no se elige ningún tipo en el segmentador, el gráfico incluye todas las clasificaciones, también las obstétricas y MUERTO.

## Observaciones
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
