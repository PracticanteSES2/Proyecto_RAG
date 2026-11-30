---
tablero: DASHBOARD GESTION
pagina: PROMEDIO ESTANC
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [CALENDARIO, DIM_CAMAS, DIM_UNIDAD, EGRESOS, EGRESOS_TRASLADO, TABLA_GRD, TRASLADOS, prom_estancia]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectiond20b6416f623e815a4a2
---

# PROMEDIO ESTANC

## Propósito
Muestra los visuales Tarjeta CAMAS, Tarjeta EGRESOS, Tarjeta PROMEDIO ESTANCIA, Gráfico combinado de líneas y columnas SERVICIO. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO, COMPARATIVO ESTANCIA y COMPARATIVO ESTANCIA UCI.

## Fuentes de datos
- **CALENDARIO**: Origen: tabla calculada con DAX `CALENDAR("2023-01-01",TODAY())` (Import). Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_UNIDAD**: Origen: consulta SQL sobre DIM_UNIDAD en la base DWSES (Import).
- **EGRESOS**: Origen: consulta SQL sobre DIM_EPICRI, DIM_PACIENTES, DIM_INGRESO, DIM_EGRESO, MUNICIPIO en la base DWSES (Import). Condiciones SQL: HCNEPICRI1.OID_INGRESO = DIM_EPICRI.OID_INGRESO; DIM_FOLIO.ADNINGRESO=DIM_EPICRI.OID_INGRESO; DIM_FOLIO.ADNINGRESO = DIM_EPICRI.OID_INGRESO; ….
- **EGRESOS_TRASLADO**: Origen: consulta SQL sobre [EGRESOS_TRASLADO] en la base DWSES (Import).
- **TABLA_GRD**: Origen: consulta SQL sobre TABLERO_GRD, DIM_INGRESO, DIM_CAMAS, DIM_UNIDAD, DIM_EPICRI en la base DWSES (Import). Condiciones SQL: D.HSUNOMBRE IN ( 'QUINTO PISO SUR' ,'QUINTO PISO NORTE ' ,'SEXTO PISO' ,'CUARTO PISO NORTE ' ,'UNIDAD DE CUIDADO CRITIC…; CAST(CASE WHEN CAST(hesfecsal AS DATE)= CAST(E.FECHA_EGRESO AS DATE) THEN E.FECHA_EGRESO ELSE hesfecsal END AS DATE) BE….
- **TRASLADOS**: Origen: consulta SQL sobre TRASLADOS_HOSP en la base DWSES (Import).
- **prom_estancia**: Origen: consulta SQL sobre DIM_EPICRI, DIM_INGRESO, DIM_EGRESO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: cast(FACT_CAMBIOS_SERVICIO.HESFECSAL as date) BETWEEN cast(getdate()-31 as date) AND cast(getdate() as date); DIM_UNIDAD2.HSUCODIGO=DIM_UNIDAD.HSUCODIGO; DIM_INGRESO.AINESTADO <> '2'; ….

## Indicadores
- **CAMAS**: Calcula el conteo de valores distintos de la columna HCACODIGO de DIM_CAMAS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(DIM_CAMAS[HCACODIGO]).
- **EGRESOS**: Calcula el conteo de valores de la columna INGRESO de EGRESOS_TRASLADO. Unidad: cantidad (conteo). Cálculo: COUNT(EGRESOS_TRASLADO[INGRESO]).
- **PROMEDIO ESTANCIA**: Muestra la medida [PROMEDIO_ESTANCIA_IND]. Calcula la división de la suma de la columna Dias_Estancia de ESTANCIAS entre el conteo de valores de la columna INGRESO de EGRESOS_TRASLADO (0 si hay error). Unidad: por confirmar. Cálculo: CALENDARIO[PROMEDIO_ESTANCIA_IND]; medida: IFERROR(SUM(ESTANCIAS[Dias_Estancia])/COUNT(EGRESOS_TRASLADO[INGRESO]),0).

## Visuales
- **Tarjeta CAMAS**: Campos: CAMAS (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO])). Filtros: (no (DIM_CAMAS[HCACODIGO] contiene 'EXP') o DIM_CAMAS[HCACODIGO] contiene '6')
- **Tarjeta EGRESOS**: Campos: EGRESOS (COUNT(EGRESOS_TRASLADO[INGRESO])). Filtros: TABLA_GRD[TIPO_SALIDA] ≠ 'EGRESO'.
- **Tarjeta PROMEDIO ESTANCIA**: Campos: PROMEDIO ESTANCIA (CALENDARIO[PROMEDIO_ESTANCIA_IND])
- **Gráfico combinado de líneas y columnas SERVICIO**: Campos: SERVICIO (DIM_UNIDAD[HSUNOMBRE]), CAMAS (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO])), PROMEDIO ESTANCIA (CALENDARIO[PROMEDIO_ESTANCIA_IND])
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año) y CALENDARIO[Date] (Mes)
- **Botones de navegación**: Un botón lleva a INICIO, «GENERAL» lleva a el marcador «PROM_GENERAL» (PROMEDIO ESTANC), «HOSPITALIZACIÓN» lleva a el marcador «PROM_HOS» (PROMEDIO ESTANC), «URGENCIAS» lleva a el marcador «PROM_URG» (PROMEDIO ESTANC), «OBSTETRICIA» lleva a el marcador «PROM_OBS» (PROMEDIO ESTANC) y «CUIDADO INTENSIVO» lleva a el marcador «PROM_UCI» (PROMEDIO ESTANC)

## Reglas de negocio
- **Filtro de página**: no (DIM_CAMAS[HCACODIGO] contiene 'EXP')
- **Filtro de página (2)**: DIM_UNIDAD[HSUNOMBRE] no en (vacío, 'ATENCION DOMICILIARIA', 'BLOQUEAR - AISLAMIENTO NEONATAL', 'BLOQUEAR - CUIDADO BASICO NEONATAL', 'BLOQUEAR - CUIDADO INTENSIVO NEONATAL', 'BLOQUEAR - CUIDADO INTERMEDIO NEONATAL', 'BLOQUEAR - MEDICINA PREPAGADA NORTE', 'BLOQUEAR - UNIDAD DE CUIDADOS INTENSIVOS', 'BLOQUEAR - URGENCIAS OBS SALA 2', 'BLOQUEAR - URGENCIAS OBS SALA 3', 'BLOQUEAR - URGENCIAS OBS SALA 4', 'CAMAS MAL CREADAS EN EL SISTEMA', 'CIN UNIDAD POLIVALENTE', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'QUIROFANO', 'UNIDAD NEUROCARDIOVASCULAR')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
