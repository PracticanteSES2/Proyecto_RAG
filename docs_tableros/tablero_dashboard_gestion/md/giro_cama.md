---
tablero: DASHBOARD GESTION
pagina: GIRO CAMA
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [CALENDARIO, DIM_CAMAS, DIM_UNIDAD, EGRESOS_TRASLADO, TABLA_GRD, prom_estancia]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionaa1985f64cb50c2ae47a
---

# GIRO CAMA

## Propósito
Muestra los visuales Tarjeta CAMAS, Tarjeta EGRESOS, Tarjeta GIRO CAMA, Gráfico combinado de líneas y columnas SERVICIO. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO y COMPARATIVO GIRO CAMA.

## Fuentes de datos
- **CALENDARIO**: Origen: tabla calculada con DAX `CALENDAR("2023-01-01",TODAY())` (Import). Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_UNIDAD**: Origen: consulta SQL sobre DIM_UNIDAD en la base DWSES (Import).
- **EGRESOS_TRASLADO**: Origen: consulta SQL sobre [EGRESOS_TRASLADO] en la base DWSES (Import).
- **TABLA_GRD**: Origen: consulta SQL sobre TABLERO_GRD, DIM_INGRESO, DIM_CAMAS, DIM_UNIDAD, DIM_EPICRI en la base DWSES (Import). Condiciones SQL: D.HSUNOMBRE IN ( 'QUINTO PISO SUR' ,'QUINTO PISO NORTE ' ,'SEXTO PISO' ,'CUARTO PISO NORTE ' ,'UNIDAD DE CUIDADO CRITIC…; CAST(CASE WHEN CAST(hesfecsal AS DATE)= CAST(E.FECHA_EGRESO AS DATE) THEN E.FECHA_EGRESO ELSE hesfecsal END AS DATE) BE….
- **prom_estancia**: Origen: consulta SQL sobre DIM_EPICRI, DIM_INGRESO, DIM_EGRESO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: cast(FACT_CAMBIOS_SERVICIO.HESFECSAL as date) BETWEEN cast(getdate()-31 as date) AND cast(getdate() as date); DIM_UNIDAD2.HSUCODIGO=DIM_UNIDAD.HSUCODIGO; DIM_INGRESO.AINESTADO <> '2'; ….

## Indicadores
- **CAMAS**: Calcula el conteo de valores distintos de la columna HCACODIGO de DIM_CAMAS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(DIM_CAMAS[HCACODIGO]).
- **EGRESOS**: Calcula el conteo de valores de la columna INGRESO de EGRESOS_TRASLADO. Unidad: cantidad (conteo). Cálculo: COUNT(EGRESOS_TRASLADO[INGRESO]).
- **GIRO CAMA**: Muestra la medida [GIRO_CAMA_IND]. Calcula la división de el conteo de valores de la columna INGRESO de EGRESOS_TRASLADO entre el conteo de valores distintos de la columna HCACODIGO de DIM_CAMAS. Unidad: por confirmar. Cálculo: CALENDARIO[GIRO_CAMA_IND]; medida: COUNT(EGRESOS_TRASLADO[INGRESO])/DISTINCTCOUNT(DIM_CAMAS[HCACODIGO]).

## Visuales
- **Tarjeta CAMAS**: Campos: CAMAS (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO])). Filtros: (no (DIM_CAMAS[HCACODIGO] contiene 'EXP') o DIM_CAMAS[HCACODIGO] contiene '6')
- **Tarjeta EGRESOS**: Campos: EGRESOS (COUNT(EGRESOS_TRASLADO[INGRESO])). Filtros: TABLA_GRD[TIPO_SALIDA] = 'EGRESO'.
- **Tarjeta GIRO CAMA**: Campos: GIRO CAMA (CALENDARIO[GIRO_CAMA_IND])
- **Gráfico combinado de líneas y columnas SERVICIO**: Campos: SERVICIO (DIM_UNIDAD[HSUNOMBRE]), CAMAS (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO])), GIRO CAMA (CALENDARIO[GIRO_CAMA_IND])
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año) y CALENDARIO[Date] (Mes)
- **Botones de navegación**: Un botón lleva a INICIO, «GENERAL» lleva a el marcador «GIRO_GEN» (GIRO CAMA ), «HOSPITALIZACIÓN» lleva a el marcador «GIRO_HOS» (GIRO CAMA ), «SEXTO PISO» lleva a el marcador «GIRO_URG» (GIRO CAMA ), «OBSTETRICIA» lleva a el marcador «GIRO_OBS» (GIRO CAMA ) y «CUIDADO INTENSIVO» lleva a el marcador «GIRO_UCI» (GIRO CAMA )

## Reglas de negocio
- **Filtro de página**: no (DIM_CAMAS[HCACODIGO] contiene 'EXP')
- **Filtro de página (2)**: DIM_UNIDAD[HSUNOMBRE] no en (vacío, 'ATENCION DOMICILIARIA', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'QUIROFANO', 'UNIDAD NEUROCARDIOVASCULAR')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
