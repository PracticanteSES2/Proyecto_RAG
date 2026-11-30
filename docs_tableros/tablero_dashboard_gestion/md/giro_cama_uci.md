---
tablero: DASHBOARD GESTION
pagina: GIRO CAMA UCI
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, DIM_UNIDAD, Egresos UCI, FACT_ESTANCIA, Promedio_Estancia, prom_estancia]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection0d64f15486b5f174e004
---

# GIRO CAMA UCI

## Propósito
Muestra los visuales Tarjeta CAMAS, Tarjeta EGRESOS UCI, Tarjeta GIRO CAMA, Gráfico combinado de líneas y columnas SERVICIO. Página oculta en el informe; se llega desde COMPARATIVO GIRO CAMA UCI.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_UNIDAD**: Origen: consulta SQL sobre DIM_UNIDAD en la base DWSES (Import).
- **Egresos UCI**: Origen: consulta SQL sobre FACT_CAMBIOS_SERVICIO, DIM_INGRESO, DIM_EGRESO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: cast(FACT_CAMBIOS_SERVICIO.HESFECSAL as date) BETWEEN cast(getdate()-31 as date) AND cast(getdate()as date); ((DIM_UNIDAD.HSUNOMBRE LIKE '%UCI NORTE%') or (DIM_UNIDAD.HSUNOMBRE LIKE '%CRITI%'))
- **FACT_ESTANCIA**: Por confirmar. La tabla no está en el modelo semántico.
- **Promedio_Estancia**: Por confirmar. La tabla no está en el modelo semántico.
- **prom_estancia**: Origen: consulta SQL sobre DIM_EPICRI, DIM_INGRESO, DIM_EGRESO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: cast(FACT_CAMBIOS_SERVICIO.HESFECSAL as date) BETWEEN cast(getdate()-31 as date) AND cast(getdate() as date); DIM_UNIDAD2.HSUCODIGO=DIM_UNIDAD.HSUCODIGO; DIM_INGRESO.AINESTADO <> '2'; ….

## Indicadores
- **CAMAS**: Calcula el conteo de valores distintos de la columna HCACODIGO de DIM_CAMAS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(DIM_CAMAS[HCACODIGO]).
- **EGRESOS UCI**: Muestra la medida [Egresos UCI]. Calcula el conteo de valores distintos de la columna INGRESO de Egresos UCI más la suma de la columna Egresos de prom_estancia. Unidad: número entero. Cálculo: Egresos UCI[Egresos UCI]; medida: DISTINCTCOUNT('Egresos UCI'[INGRESO])+sum(prom_estancia[Egresos]).
- **GIRO CAMA**: Muestra la medida [GIRO UCI]. Calcula la división de la medida Egresos UCI entre el conteo de valores distintos de la columna HCACODIGO de DIM_CAMAS. Unidad: por confirmar. Cálculo: Egresos UCI[GIRO UCI]; medida: 'Egresos UCI'[Egresos UCI]/DISTINCTCOUNT(DIM_CAMAS[HCACODIGO]).

## Visuales
- **Tarjeta CAMAS**: Campos: CAMAS (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO]))
- **Tarjeta EGRESOS UCI**: Campos: EGRESOS UCI (Egresos UCI[Egresos UCI])
- **Tarjeta GIRO CAMA**: Campos: GIRO CAMA (Egresos UCI[GIRO UCI])
- **Gráfico combinado de líneas y columnas SERVICIO**: Campos: SERVICIO (DIM_UNIDAD[HSUNOMBRE]), CAMAS (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO])), GIRO UCI (Egresos UCI[GIRO UCI]). Filtros: no (Promedio_Estancia[HCACODIGO] contiene 'EXP'); DIM_UNIDAD[HSUNOMBRE] en ('UCI NORTE', 'UNIDAD DE CUIDADO CRITICO')
- **Botones de navegación**: Un botón lleva a INICIO, «COMPARATIVO» lleva a COMPARATIVO GIRO CAMA UCI, «GENERAL» lleva a el marcador «GIRO_GEN» (GIRO CAMA ), «HOSPITALIZACIÓN» lleva a el marcador «GIRO_HOS» (GIRO CAMA ), «SEXTO PISO» lleva a el marcador «GIRO_URG» (GIRO CAMA ), «OBSTETRICIA» lleva a el marcador «GIRO_OBS» (GIRO CAMA ) y «CUIDADO INTENSIVO» lleva a el marcador «GIRO_UCI» (GIRO CAMA )

## Reglas de negocio
- **Filtro de página**: DIM_UNIDAD[HSUNOMBRE] en ('UNIDAD DE CUIDADO CRITICO', 'UCI NORTE')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (?, Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
