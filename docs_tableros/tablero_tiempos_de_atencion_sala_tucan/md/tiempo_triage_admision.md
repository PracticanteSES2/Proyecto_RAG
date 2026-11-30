---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: TIEMPO TRIAGE-ADMISION
nombre_funcional: Tiempo entre triage y admisión, histórico (Sala Tucán)
bloque: Histórico
tablas: [CONSULTA_URGENCIAS, Calendario]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection43b26b335bb67a3d3a73
---

# TIEMPO TRIAGE-ADMISION

## Propósito
Muestra por año y mes la cantidad de admisiones y el tiempo promedio entre el triage y la admisión, y la distribución de admisiones por tipo de triage. Se llega desde RESUMEN y desde MAPA DE CALOR ADMISIONES.

## Fuentes de datos
- **CONSULTA_URGENCIAS**: Triages desde el 01/01/2023 con admisión no anulada y su primer folio; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())

## Indicadores
- **Admisiones**: Número de admisiones. DISTINCTCOUNT(CONSULTA_URGENCIAS[OID_ADMISION]).
- **Tiempo promedio para admisión**: Minutos entre el registro del triage y la admisión. AVERAGE(CONSULTA_URGENCIAS[MINUTOS_ADMISION]).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha de admisión.
- **Segmentador clasificación triage**: Filtra por CONSULTA_URGENCIAS[TIPO_TRIAGE].
- **Gráfico de admisiones y tiempo por mes**: Columnas ADMISIONES y línea TIEMPO PROMEDIO PARA ADMISION en minutos, por año y mes.
- **Gráfico circular admisiones por tipo triage**: Admisiones por TIPO_TRIAGE.
- **Botones de navegación**: Llevan a RESUMEN (regreso) y a MAPA DE CALOR ADMISIONES.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Año», «Date Día».

## Reglas de negocio
- **Clasificaciones excluidas**: El segmentador y los dos gráficos excluyen EMERGENCIA OBSTETRICA - I-G, MUERTO, NO URGENTE OBSTETRICA - IV-G, URGENCIA MEDICA OBSTETRICA - II-G y URGENCIA OBSTETRICA - III-G.
- **V-G incluida**: La exclusión no incluye CONSULTA EXTERNA OBSTETRICA - V-G, que sí puede aparecer.

## Observaciones
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
