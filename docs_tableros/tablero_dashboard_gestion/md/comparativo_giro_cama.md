---
tablero: DASHBOARD GESTION
pagina: COMPARATIVO GIRO CAMA
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, DIM_UNIDAD, FACT_ESTANCIA, Promedio_Estancia, prom_estancia]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection712643ead10dc1462ec4
---

# COMPARATIVO GIRO CAMA

## Propósito
Muestra los visuales Tarjeta CAMAS, Tarjeta EGRESOS, Tarjeta GIRO CAMA, Embudo SERVICIO. Página oculta en el informe.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_UNIDAD**: Origen: consulta SQL sobre DIM_UNIDAD en la base DWSES (Import).
- **FACT_ESTANCIA**: Por confirmar. La tabla no está en el modelo semántico.
- **Promedio_Estancia**: Por confirmar. La tabla no está en el modelo semántico.
- **prom_estancia**: Origen: consulta SQL sobre DIM_EPICRI, DIM_INGRESO, DIM_EGRESO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: cast(FACT_CAMBIOS_SERVICIO.HESFECSAL as date) BETWEEN cast(getdate()-31 as date) AND cast(getdate() as date); DIM_UNIDAD2.HSUCODIGO=DIM_UNIDAD.HSUCODIGO; DIM_INGRESO.AINESTADO <> '2'; ….

## Indicadores
- **CAMAS**: Calcula el conteo de valores distintos de la columna HCACODIGO de DIM_CAMAS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(DIM_CAMAS[HCACODIGO]).
- **EGRESOS**: Calcula la suma de la columna EGRESOS de prom_estancia. Unidad: por confirmar. Cálculo: SUM(prom_estancia[EGRESOS]).
- **GIRO CAMA**: Muestra la medida [GIRO]. Calcula la división de la suma de la columna Egresos de prom_estancia entre el conteo de valores distintos de la columna HCACODIGO de DIM_CAMAS. Unidad: por confirmar. Cálculo: prom_estancia[GIRO]; medida: SUM(prom_estancia[Egresos])/DISTINCTCOUNT(DIM_CAMAS[HCACODIGO]).

## Visuales
- **Tarjeta CAMAS**: Campos: CAMAS (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO])). Filtros: (no (DIM_CAMAS[HCACODIGO] contiene 'EXP') o DIM_CAMAS[HCACODIGO] contiene '6')
- **Tarjeta EGRESOS**: Campos: EGRESOS (SUM(prom_estancia[EGRESOS]))
- **Tarjeta GIRO CAMA**: Campos: GIRO CAMA (prom_estancia[GIRO])
- **Embudo SERVICIO**: Campos: SERVICIO (prom_estancia[HSUNOMBRE]), GIRO CAMA (prom_estancia[GIRO])
- **Botones de navegación**: Un botón lleva a GIRO CAMA , «GENERAL» lleva a el marcador «COM_GIRO_GEN» (COMPARATIVO GIRO CAMA), «HOSPITALIZACIÓN» lleva a el marcador «COM_GIRO_HOS» (COMPARATIVO GIRO CAMA), «SEXTO PISO» lleva a el marcador «COM_GIRO_URG» (COMPARATIVO GIRO CAMA), «OBSTETRICIA» lleva a el marcador «COM_GIRO_OBS» (COMPARATIVO GIRO CAMA) y «CUIDADO INTENSIVO» lleva a el marcador «COM_GIRO_UCI» (COMPARATIVO GIRO CAMA)

## Reglas de negocio
- **Filtro de página**: prom_estancia[HSUNOMBRE] en ('CUARTO PISO NORTE', 'CUARTO PISO SUR', 'CUIDADO ESPECIAL', 'HOSPITALIZACION NEONATOS', 'OBSTETRICIA', 'QUINTO PISO NORTE', 'QUINTO PISO SUR', 'SEGUNDO PISO SUR', 'SEXTO PISO', 'UCI NORTE', 'UNIDAD DE CUIDADO CRITICO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (?, Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
