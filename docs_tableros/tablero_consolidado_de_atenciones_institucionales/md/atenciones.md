---
tablero: CONSOLIDADO DE ATENCIONES INSTITUCIONALES
pagina: ATENCIONES
nombre_funcional: Totales y promedio mensual de atenciones por servicio
bloque: Histórico
tablas: [ASEGURADORES, BD PARTOS, CALENDARIO, CIRUGIAS, CONSULTAS_AMBULATORIAS, CONSULTAS_GINECO, CONSULTA_URGENCIAS, EGRESOS_HOSPI, EGRESOS_NEONATOS, EGRESOS_UCI, IMAGENES, TRIAGES]
actualizado: 2026-11-30
version: 2
id_pagina: 39a5ed6f04e201d5389d
---

# ATENCIONES

## Propósito
Muestra, para triages, consultas de urgencias, consultas gineco-obstétricas, partos, egresos de neonatos, hospitalización y UCI (solo egresos por puerta), cirugías, consultas ambulatorias e imágenes, el total del periodo y el promedio mensual de los meses cerrados del año en curso. Se filtra por asegurador, año y mes. Página visible del informe.

## Fuentes de datos
- **ASEGURADORES**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: B.OID IS NOT NULL.
- **BD PARTOS**: Tabla en Import con origen Excel.Workbook.
- **CALENDARIO**: Tabla calculada con DAX: VAR _FechaInicio = DATE(2026, 1, 1) VAR _FechaFin = TODAY() RETURN ADDCOLUMNS( CALENDAR(_FechaInicio, _FechaFin), "DateKey", INT(FORMAT([Date], "YYYYMMDD")), -….
- **CIRUGIAS**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: FECHA_CIRUGIA BETWEEN '2026-01-01' AND CAST(GETDATE() AS DATE).
- **CONSULTAS_AMBULATORIAS**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CAST(CMNCITMED.CCMFECCIT AS DATE) BETWEEN '2026-01-01' AND EOMONTH(GETDATE() ,-1); GENESPECI.OID NOT IN ('1','2','3','4','8','51','65','88','90','129'); HCNFOLIO.HCFECFOLI IS NOT NULL; ….
- **CONSULTAS_GINECO**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2026-01-01' AND EOMONTH(GETDATE(),-1); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **CONSULTA_URGENCIAS**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2026-01-01' AND EOMONTH(GETDATE(),-1); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **EGRESOS_HOSPI**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: FECHA_EGRESO_CAMA BETWEEN '2026-01-01' AND CAST(GETDATE()AS DATE); EGRESO <> '1'; servicio LIKE '%OBST%'; ….
- **EGRESOS_NEONATOS**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: FECHA_EGRESO_CAMA BETWEEN '2026-01-01' AND CAST(GETDATE()AS DATE); EGRESO <> '1'; servicio LIKE '%OBST%'; ….
- **EGRESOS_UCI**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: FECHA_EGRESO_CAMA BETWEEN '2026-01-01' AND CAST(GETDATE()AS DATE); EGRESO <> '1'; servicio LIKE '%OBST%'; ….
- **IMAGENES**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: GENARESER.OID = '11'; GENUSUARIO.USUNOMBRE IN ('021', '3685'); SLNSERPRO.SERFECSER BETWEEN'2026-01-01' AND EOMONTH(GETDATE(),-1); ….
- **TRIAGES**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2026-01-01' AND EOMONTH(GETDATE(), -1).

## Indicadores
- **Promedio Mensual**: Medida [Promedio_triages]: promedio, sobre los meses del año en curso anteriores al mes actual, del conteo mensual de TRIAGES[OID_TRIAGE] (jerarquía de fecha de CALENDARIO[Date]). Unidad: triages por mes. Cálculo: TRIAGES[Promedio_triages]; medida: VAR _MesActual = MONTH(TODAY()) VAR _AnioActual = YEAR(TODAY()) RETURN AVERAGEX( FILTER( SUMMARIZE( 'CALENDARIO', 'CALENDARIO'[Date].[Año], 'CALENDARIO'[Date].[NroMes] ), 'CALENDARIO'[Date].[Año] = _….
- **TOTAL_TRIAGES**: Medida [TOTAL_TRIAGES]: calcula el conteo de valores de la columna OID_TRIAGE de TRIAGES. Unidad: conteo de triages. Cálculo: TRIAGES[TOTAL_TRIAGES]; medida: COUNT(TRIAGES[OID_TRIAGE]).
- **Promedio Mensual (2)**: Medida [Promedio_Consultas]: promedio, sobre los meses del año en curso anteriores al mes actual, del conteo mensual de CONSULTA_URGENCIAS[OID_TRIAGE] con TIPO_TRIAGE en I, II, III, IV o V. Unidad: consultas por mes. Cálculo: CONSULTA_URGENCIAS[Promedio_Consultas]; medida: VAR _MesActual = MONTH(TODAY()) VAR _AnioActual = YEAR(TODAY()) RETURN AVERAGEX( FILTER( SUMMARIZE( 'CALENDARIO', 'CALENDARIO'[Date].[Año], 'CALENDARIO'[Date].[NroMes] ), 'CALENDARIO'[Date].[Año] = _….
- **TOTAL_URG**: Medida [TOTAL_URG]: calcula el conteo de valores de la columna OID_TRIAGE de CONSULTA_URGENCIAS. Unidad: conteo de consultas. Cálculo: CONSULTA_URGENCIAS[TOTAL_URG]; medida: COUNT(CONSULTA_URGENCIAS[OID_TRIAGE]).
- **Promedio Mensual (3)**: Medida [Promedio_Consultas_gineco]: promedio, sobre los meses del año en curso anteriores al mes actual, del conteo mensual de CONSULTAS_GINECO[OID_TRIAGE]. Unidad: consultas por mes. Cálculo: CONSULTAS_GINECO[Promedio_Consultas_gineco]; medida: VAR _MesActual = MONTH(TODAY()) VAR _AnioActual = YEAR(TODAY()) RETURN AVERAGEX( FILTER( SUMMARIZE( 'CALENDARIO', 'CALENDARIO'[Date].[Año], 'CALENDARIO'[Date].[NroMes] ), 'CALENDARIO'[Date].[Año] = _….
- **TOTAL_GIN**: Medida [TOTAL_GIN]: calcula el conteo de valores de la columna OID_TRIAGE de CONSULTAS_GINECO. Unidad: conteo de consultas. Cálculo: CONSULTAS_GINECO[TOTAL_GIN]; medida: COUNT(CONSULTAS_GINECO[OID_TRIAGE]).
- **Promedio Mensual (4)**: Medida [Promedio_Partos]: promedio, sobre los meses del año en curso anteriores al mes actual, del conteo mensual de 'BD PARTOS'[Documento]. Unidad: partos por mes. Cálculo: BD PARTOS[Promedio_Partos]; medida: VAR _MesActual = MONTH(TODAY()) VAR _AnioActual = YEAR(TODAY()) RETURN AVERAGEX( FILTER( SUMMARIZE( 'CALENDARIO', 'CALENDARIO'[Date].[Año], 'CALENDARIO'[Date].[NroMes] ), 'CALENDARIO'[Date].[Año] = _….
- **TOTAL_PARTOS**: Medida [TOTAL_PARTOS]: calcula el conteo de valores de la columna Documento de BD PARTOS. Unidad: conteo de partos (filas con documento). Cálculo: BD PARTOS[TOTAL_PARTOS]; medida: COUNT('BD PARTOS'[Documento]).
- **Promedio Mensual (5)**: Medida [EGRESOS_NEO]: promedio, sobre los meses del año en curso anteriores al mes actual, del conteo mensual de EGRESOS_NEONATOS[INGRESO]; usa ALL(CALENDARIO) y TREATAS, así que ignora el filtro de año y mes de la página. Unidad: egresos por mes. Cálculo: EGRESOS_NEONATOS[EGRESOS_NEO]; medida: VAR _MesActual = MONTH(TODAY()) VAR _AnioActual = YEAR(TODAY()) RETURN AVERAGEX( FILTER( SUMMARIZE( ALL('CALENDARIO'), 'CALENDARIO'[Año], 'CALENDARIO'[Mes Nro] ), 'CALENDARIO'[Año] = _AnioActual && '….
- **TOTAL_NEO**: Medida [TOTAL_NEO]: calcula el conteo de valores de la columna INGRESO de EGRESOS_NEONATOS. Unidad: conteo de filas con ingreso. Cálculo: EGRESOS_NEONATOS[TOTAL_NEO]; medida: COUNT(EGRESOS_NEONATOS[INGRESO]).
- **Promedio Mensual (6)**: Medida [EGRESOS_HOSP]: promedio, sobre los meses del año en curso anteriores al mes actual, del conteo mensual de EGRESOS_HOSPI[INGRESO]; usa ALL(CALENDARIO) y TREATAS, así que ignora el filtro de año y mes de la página. Unidad: egresos por mes. Cálculo: EGRESOS_HOSPI[EGRESOS_HOSP]; medida: VAR _MesActual = MONTH(TODAY()) VAR _AnioActual = YEAR(TODAY()) RETURN AVERAGEX( FILTER( SUMMARIZE( ALL('CALENDARIO'), 'CALENDARIO'[Año], 'CALENDARIO'[Mes Nro] ), 'CALENDARIO'[Año] = _AnioActual && '….
- **TOTAL_HOSPI**: Medida [TOTAL_HOSPI]: calcula el conteo de valores de la columna INGRESO de EGRESOS_HOSPI. Unidad: conteo de filas con ingreso. Cálculo: EGRESOS_HOSPI[TOTAL_HOSPI]; medida: COUNT(EGRESOS_HOSPI[INGRESO]).
- **Promedio Mensual (7)**: Medida [PROM_UCI]: promedio, sobre los meses del año en curso anteriores al mes actual, del conteo mensual de EGRESOS_UCI[INGRESO]; usa ALL(CALENDARIO) y TREATAS, así que ignora el filtro de año y mes de la página. Unidad: egresos por mes. Cálculo: EGRESOS_UCI[PROM_UCI]; medida: VAR _MesActual = MONTH(TODAY()) VAR _AnioActual = YEAR(TODAY()) RETURN AVERAGEX( FILTER( SUMMARIZE( ALL('CALENDARIO'), 'CALENDARIO'[Año], 'CALENDARIO'[Mes Nro] ), 'CALENDARIO'[Año] = _AnioActual && '….
- **TOTAL_UCI**: Medida [TOTAL_UCI]: calcula el conteo de valores de la columna INGRESO de EGRESOS_UCI. Unidad: conteo de filas con ingreso. Cálculo: EGRESOS_UCI[TOTAL_UCI]; medida: COUNT(EGRESOS_UCI[INGRESO]).
- **Promedio Mensual (8)**: Medida [PROM_CX]: promedio, sobre los meses del año en curso anteriores al mes actual, del conteo mensual de CIRUGIAS[INGRESO]; usa ALL(CALENDARIO) y TREATAS, así que ignora el filtro de año y mes de la página. Unidad: cirugías por mes. Cálculo: CIRUGIAS[PROM_CX]; medida: VAR _MesActual = MONTH(TODAY()) VAR _AnioActual = YEAR(TODAY()) RETURN AVERAGEX( FILTER( SUMMARIZE( ALL('CALENDARIO'), 'CALENDARIO'[Año], 'CALENDARIO'[Mes Nro] ), 'CALENDARIO'[Año] = _AnioActual && '….
- **TOTAL_CIRUGIAS**: Medida [TOTAL_CIRUGIAS]: calcula el conteo de valores de la columna INGRESO de CIRUGIAS. Unidad: conteo de filas con ingreso. Cálculo: CIRUGIAS[TOTAL_CIRUGIAS]; medida: COUNT(CIRUGIAS[INGRESO]).
- **Promedio Mensual (9)**: Medida [Promedio_Consulta_AMB]: promedio, sobre los meses del año en curso anteriores al mes actual, del conteo mensual de CONSULTAS_AMBULATORIAS[IDENTIFICACION]; usa ALL(CALENDARIO) y TREATAS, así que ignora el filtro de año y mes de la página. Unidad: consultas por mes. Cálculo: CONSULTAS_AMBULATORIAS[Promedio_Consulta_AMB]; medida: VAR _MesActual = MONTH(TODAY()) VAR _AnioActual = YEAR(TODAY()) RETURN AVERAGEX( FILTER( SUMMARIZE( ALL('CALENDARIO'), 'CALENDARIO'[Año], 'CALENDARIO'[Mes Nro] ), 'CALENDARIO'[Año] = _AnioActual && '….
- **TOTAL_AMB**: Medida [TOTAL_AMB]: calcula el conteo de valores de la columna IDENTIFICACION de CONSULTAS_AMBULATORIAS. Unidad: conteo de filas con identificación. Cálculo: CONSULTAS_AMBULATORIAS[TOTAL_AMB]; medida: COUNT(CONSULTAS_AMBULATORIAS[IDENTIFICACION]).
- **Promedio Mensual (10)**: Medida [PROM_IMAGENES]: promedio, sobre los meses del año en curso anteriores al mes actual, del conteo mensual de IMAGENES[ID_INGRESO]; usa ALL(CALENDARIO) y TREATAS, así que ignora el filtro de año y mes de la página. Unidad: imágenes por mes. Cálculo: IMAGENES[PROM_IMAGENES]; medida: VAR _MesActual = MONTH(TODAY()) VAR _AnioActual = YEAR(TODAY()) RETURN AVERAGEX( FILTER( SUMMARIZE( ALL('CALENDARIO'), 'CALENDARIO'[Año], 'CALENDARIO'[Mes Nro] ), 'CALENDARIO'[Año] = _AnioActual && '….
- **TOTAL_IMG**: Medida [TOTAL_IMG]: calcula el conteo de valores de la columna ID_INGRESO de IMAGENES. Unidad: conteo de filas con ingreso. Cálculo: IMAGENES[TOTAL_IMG]; medida: COUNT(IMAGENES[ID_INGRESO]).

## Visuales
- **Tarjeta Promedio Mensual**: Campos: Promedio Mensual (TRIAGES[Promedio_triages])
- **Tarjeta TOTAL_TRIAGES**: Campos: TOTAL_TRIAGES (TRIAGES[TOTAL_TRIAGES])
- **Tarjeta Promedio Mensual (2)**: Campos: Promedio Mensual (CONSULTA_URGENCIAS[Promedio_Consultas])
- **Tarjeta TOTAL_URG**: Campos: TOTAL_URG (CONSULTA_URGENCIAS[TOTAL_URG]). Filtros: CONSULTA_URGENCIAS[TIPO_TRIAGE] en ('I', 'II', 'III', 'IV', 'V')
- **Tarjeta Promedio Mensual (3)**: Campos: Promedio Mensual (CONSULTAS_GINECO[Promedio_Consultas_gineco])
- **Tarjeta TOTAL_GIN**: Campos: TOTAL_GIN (CONSULTAS_GINECO[TOTAL_GIN])
- **Tarjeta Promedio Mensual (4)**: Campos: Promedio Mensual (BD PARTOS[Promedio_Partos]). Filtros: BD PARTOS[Tipo de parto] en ('CESÁREA', 'VAGINAL')
- **Tarjeta TOTAL_PARTOS**: Campos: TOTAL_PARTOS (BD PARTOS[TOTAL_PARTOS]). Filtros: BD PARTOS[FECHA_REAL] >= el segundo de '2026-01-01'; BD PARTOS[Tipo de parto] en ('VAGINAL', 'CESÁREA')
- **Tarjeta Promedio Mensual (5)**: Campos: Promedio Mensual (EGRESOS_NEONATOS[EGRESOS_NEO]). Filtros: EGRESOS_NEONATOS[EGRESO_PUERTA] = 'PUERTA'.
- **Tarjeta TOTAL_NEO**: Campos: TOTAL_NEO (EGRESOS_NEONATOS[TOTAL_NEO]). Filtros: EGRESOS_NEONATOS[EGRESO_PUERTA] = 'PUERTA'.
- **Tarjeta Promedio Mensual (6)**: Campos: Promedio Mensual (EGRESOS_HOSPI[EGRESOS_HOSP]). Filtros: EGRESOS_HOSPI[EGRESO_PUERTA] = 'PUERTA'.
- **Tarjeta TOTAL_HOSPI**: Campos: TOTAL_HOSPI (EGRESOS_HOSPI[TOTAL_HOSPI]). Filtros: EGRESOS_HOSPI[EGRESO_PUERTA] = 'PUERTA'.
- **Tarjeta Promedio Mensual (7)**: Campos: Promedio Mensual (EGRESOS_UCI[PROM_UCI]). Filtros: EGRESOS_UCI[EGRESO_PUERTA] = 'PUERTA'.
- **Tarjeta TOTAL_UCI**: Campos: TOTAL_UCI (EGRESOS_UCI[TOTAL_UCI]). Filtros: EGRESOS_UCI[EGRESO_PUERTA] = 'PUERTA'.
- **Tarjeta Promedio Mensual (8)**: Campos: Promedio Mensual (CIRUGIAS[PROM_CX])
- **Tarjeta TOTAL_CIRUGIAS**: Campos: TOTAL_CIRUGIAS (CIRUGIAS[TOTAL_CIRUGIAS])
- **Tarjeta Promedio Mensual (9)**: Campos: Promedio Mensual (CONSULTAS_AMBULATORIAS[Promedio_Consulta_AMB])
- **Tarjeta TOTAL_AMB**: Campos: TOTAL_AMB (CONSULTAS_AMBULATORIAS[TOTAL_AMB])
- **Tarjeta Promedio Mensual (10)**: Campos: Promedio Mensual (IMAGENES[PROM_IMAGENES])
- **Tarjeta TOTAL_IMG**: Campos: TOTAL_IMG (IMAGENES[TOTAL_IMG])
- **Segmentaciones**: Filtran la página por ASEGURADORES[TERNOMCOM], CALENDARIO[Date] (Año) y CALENDARIO[Date] (Mes)

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «CONSOLIDADO DE ATENCIONES INSTITUCIONALES»).
