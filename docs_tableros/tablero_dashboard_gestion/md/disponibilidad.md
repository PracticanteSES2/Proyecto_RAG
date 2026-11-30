---
tablero: DASHBOARD GESTION
pagina: DISPONIBILIDAD
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, DIM_CAMAS_DIRECT, DIM_ESPECIALIDAD, DIM_USUARIOS, DISPONIBILIDAD]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectiona2616ee409dc22ea3d8a
---

# DISPONIBILIDAD

## Propósito
Muestra los visuales Tabla FECHA. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_CAMAS_DIRECT**: Origen: consulta SQL sobre [DGempres10].[dbo].HPNDEFCAM, [DGempres10].[dbo].HPNSUBGRU en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_ESPECIALIDAD**: Origen: consulta SQL sobre DIM_ESPECIALIDAD en la base DWSES (Import).
- **DIM_USUARIOS**: Origen: consulta SQL sobre DIM_USUARIOS en la base DWSES (Import).
- **DISPONIBILIDAD**: Origen: consulta SQL sobre DIM_DISPONIBILIDAD en la base DWSES (Import).

## Visuales
- **Tabla FECHA**: Campos: FECHA (DISPONIBILIDAD[FechaTurno]), NOMBRE (DIM_USUARIOS[NOMBRE_COM]), NÚMERO DE CONTACTO (DISPONIBILIDAD[NumContacto]), ESPECIALIDAD (DIM_ESPECIALIDAD[GEEDESCRI])
- **Segmentaciones**: Filtran la página por DISPONIBILIDAD[FechaTurno] y DIM_ESPECIALIDAD[GEEDESCRI].
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
