---
tablero: DASHBOARD GESTION
pagina: PROMEDIO ESTANCIA UCI
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, DIM_UNIDAD, Egresos UCI, FACT_ESTANCIA, Promedio_Estancia, prom_estancia]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectiond0e9830b013d2098e757
---

# PROMEDIO ESTANCIA UCI

## Propósito
Muestra los visuales Tarjeta CAMAS, Tarjeta CAMAS OCUPADAS, Tarjeta CAMAS DISPONIBLES, Tarjeta PROMEDIO ESTANCIA, Tarjeta EGRESOS UCI, Gráfico combinado de líneas y columnas SERVICIO. Página oculta en el informe.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_UNIDAD**: Origen: consulta SQL sobre DIM_UNIDAD en la base DWSES (Import).
- **Egresos UCI**: Origen: consulta SQL sobre FACT_CAMBIOS_SERVICIO, DIM_INGRESO, DIM_EGRESO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: cast(FACT_CAMBIOS_SERVICIO.HESFECSAL as date) BETWEEN cast(getdate()-31 as date) AND cast(getdate()as date); ((DIM_UNIDAD.HSUNOMBRE LIKE '%UCI NORTE%') or (DIM_UNIDAD.HSUNOMBRE LIKE '%CRITI%'))
- **FACT_ESTANCIA**: Por confirmar. La tabla no está en el modelo semántico.
- **Promedio_Estancia**: Por confirmar. La tabla no está en el modelo semántico.
- **prom_estancia**: Origen: consulta SQL sobre DIM_EPICRI, DIM_INGRESO, DIM_EGRESO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: cast(FACT_CAMBIOS_SERVICIO.HESFECSAL as date) BETWEEN cast(getdate()-31 as date) AND cast(getdate() as date); DIM_UNIDAD2.HSUCODIGO=DIM_UNIDAD.HSUCODIGO; DIM_INGRESO.AINESTADO <> '2'; ….

## Indicadores
- **CAMAS**: Calcula el conteo de valores distintos de la columna HCACODIGO de DIM_CAMAS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(DIM_CAMAS[HCACODIGO]).
- **PROMEDIO ESTANCIA**: Muestra la medida [PROM UCI]. Calcula la división de la suma de la columna DIAS_HOS de Egresos UCI entre la medida Egresos UCI. Unidad: por confirmar. Cálculo: Egresos UCI[PROM UCI]; medida: SUM('Egresos UCI'[DIAS_HOS])/'Egresos UCI'[Egresos UCI].
- **EGRESOS UCI**: Muestra la medida [Egresos UCI]. Calcula el conteo de valores distintos de la columna INGRESO de Egresos UCI más la suma de la columna Egresos de prom_estancia. Unidad: número entero. Cálculo: Egresos UCI[Egresos UCI]; medida: DISTINCTCOUNT('Egresos UCI'[INGRESO])+sum(prom_estancia[Egresos]).
- **PROMEDIO ESTANCIA (2)**: Muestra la medida [PROMEDIO]. Calcula la división de la suma de la columna DIAS de prom_estancia entre la suma de la columna EGRESOS de prom_estancia. Unidad: por confirmar. Cálculo: prom_estancia[PROMEDIO]; medida: SUM(prom_estancia[DIAS])/SUM(prom_estancia[EGRESOS]).

## Visuales
- **Tarjeta CAMAS**: Campos: CAMAS (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO]))
- **Tarjeta CAMAS OCUPADAS**: Campos: CAMAS OCUPADAS (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO])). Filtros: DIM_CAMAS[HCAESTADO] = 2.
- **Tarjeta CAMAS DISPONIBLES**: Campos: CAMAS DISPONIBLES (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO])). Filtros: DIM_CAMAS[HCAESTADO] = 1.
- **Tarjeta PROMEDIO ESTANCIA**: Campos: PROMEDIO ESTANCIA (Egresos UCI[PROM UCI])
- **Tarjeta EGRESOS UCI**: Campos: EGRESOS UCI (Egresos UCI[Egresos UCI])
- **Gráfico combinado de líneas y columnas SERVICIO**: Campos: SERVICIO (DIM_UNIDAD[HSUNOMBRE]), CAMAS (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO])), PROMEDIO ESTANCIA (prom_estancia[PROMEDIO])
- **Botones de navegación**: Un botón lleva a INICIO, «COMPARATIVO» lleva a COMPARATIVO ESTANCIA UCI, «GENERAL» lleva a el marcador «PROM_GENERAL» (PROMEDIO ESTANC), «HOSPITALIZACIÓN» lleva a el marcador «PROM_HOS» (PROMEDIO ESTANC), «SEXTO PISO» lleva a el marcador «PROM_URG» (PROMEDIO ESTANC), «OBSTETRICIA» lleva a el marcador «PROM_OBS» (PROMEDIO ESTANC) y «CUIDADO INTENSIVO» lleva a el marcador «PROM_UCI» (PROMEDIO ESTANC)

## Reglas de negocio
- **Filtro de página**: prom_estancia[HSUNOMBRE] en ('UCI NORTE', 'UNIDAD DE CUIDADO CRITICO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (?, Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
