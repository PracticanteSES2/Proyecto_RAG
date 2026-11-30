---
tablero: DASHBOARD GESTION
pagina: COMPARATIVO ESTANCIA
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, FACT_ESTANCIA, Promedio_Estancia, prom_estancia]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection59b73d3c5d4e9c88a2c5
---

# COMPARATIVO ESTANCIA

## Propósito
Muestra los visuales Tarjeta CAMAS, Tarjeta PROMEDIO ESTANCIA, Tarjeta EGRESOS, Embudo SERVICIO. Página oculta en el informe.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **FACT_ESTANCIA**: Por confirmar. La tabla no está en el modelo semántico.
- **Promedio_Estancia**: Por confirmar. La tabla no está en el modelo semántico.
- **prom_estancia**: Origen: consulta SQL sobre DIM_EPICRI, DIM_INGRESO, DIM_EGRESO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: cast(FACT_CAMBIOS_SERVICIO.HESFECSAL as date) BETWEEN cast(getdate()-31 as date) AND cast(getdate() as date); DIM_UNIDAD2.HSUCODIGO=DIM_UNIDAD.HSUCODIGO; DIM_INGRESO.AINESTADO <> '2'; ….

## Indicadores
- **CAMAS**: Calcula el conteo de valores distintos de la columna HCACODIGO de DIM_CAMAS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(DIM_CAMAS[HCACODIGO]).
- **PROMEDIO ESTANCIA**: Muestra la medida [PROMEDIO]. Calcula la división de la suma de la columna DIAS de prom_estancia entre la suma de la columna EGRESOS de prom_estancia. Unidad: por confirmar. Cálculo: prom_estancia[PROMEDIO]; medida: SUM(prom_estancia[DIAS])/SUM(prom_estancia[EGRESOS]).
- **EGRESOS**: Calcula la suma de la columna EGRESOS de prom_estancia. Unidad: por confirmar. Cálculo: SUM(prom_estancia[EGRESOS]).

## Visuales
- **Tarjeta CAMAS**: Campos: CAMAS (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO])). Filtros: (no (DIM_CAMAS[HCACODIGO] contiene 'EXP') o DIM_CAMAS[HCACODIGO] contiene '6')
- **Tarjeta PROMEDIO ESTANCIA**: Campos: PROMEDIO ESTANCIA (prom_estancia[PROMEDIO])
- **Tarjeta EGRESOS**: Campos: EGRESOS (SUM(prom_estancia[EGRESOS]))
- **Embudo SERVICIO**: Campos: SERVICIO (prom_estancia[HSUNOMBRE]), PROMEDIO ESTANCIA (prom_estancia[PROMEDIO])
- **Botones de navegación**: Un botón lleva a PROMEDIO ESTANC, «GENERAL» lleva a el marcador «COM_PROM_GEN» (COMPARATIVO ESTANCIA), «HOSPITALIZACIÓN» lleva a el marcador «COM_PROM_HOS» (COMPARATIVO ESTANCIA), «SEXTO PISO» lleva a el marcador «COM_PROM_URG» (COMPARATIVO ESTANCIA), «OBSTETRICIA» lleva a el marcador «COM_PROM_OBS» (COMPARATIVO ESTANCIA) y «CUIDADO INTENSIVO» lleva a el marcador «COM_PROM_UCI» (COMPARATIVO ESTANCIA)

## Reglas de negocio
- **Filtro de página**: prom_estancia[HSUNOMBRE] en ('CUARTO PISO NORTE', 'CUARTO PISO SUR', 'CUIDADO ESPECIAL', 'HOSPITALIZACION NEONATOS', 'OBSTETRICIA', 'QUINTO PISO NORTE', 'QUINTO PISO SUR', 'SEGUNDO PISO SUR', 'SEXTO PISO', 'UCI NORTE', 'UNIDAD DE CUIDADO CRITICO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (?, Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
