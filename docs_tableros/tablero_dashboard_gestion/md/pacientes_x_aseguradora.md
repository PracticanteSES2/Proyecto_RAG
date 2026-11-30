---
tablero: DASHBOARD GESTION
pagina: PACIENTES X ASEGURADORA
nombre_funcional: Por confirmar
bloque: Día
tablas: [DIM_CAMAS, DIM_CAMAS_DIRECT, PACIENTES X ASEGURADORA]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionfb9521c424f8330c5a35
---

# PACIENTES X ASEGURADORA

## Propósito
Muestra los visuales Tabla CÉDULA. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_CAMAS_DIRECT**: Origen: consulta SQL sobre [DGempres10].[dbo].HPNDEFCAM, [DGempres10].[dbo].HPNSUBGRU en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **PACIENTES X ASEGURADORA**: Origen: consulta SQL sobre DGEMPRES10.DBO.HPNDEFCAM, DGEMPRES10.DBO.ADNINGRESO, DGEMPRES10.DBO.GENPACIEN, DGEMPRES10.DBO.GENDETCON, DGEMPRES10.DBO.HPNSUBGRU en la base DWSES (DirectQuery). Condiciones SQL: A.HCAESTADO IN (2)

## Visuales
- **Tabla CÉDULA**: Campos: CÉDULA (PACIENTES X ASEGURADORA[PACNUMDOC]), PACIENTE (PACIENTES X ASEGURADORA[GPANOMCOM]), CAMA (PACIENTES X ASEGURADORA[HCACODIGO]), SERVICIO (PACIENTES X ASEGURADORA[HSUNOMBRE]), ASEGURADORA (PACIENTES X ASEGURADORA[GDENOMBRE])
- **Segmentaciones**: Filtran la página por PACIENTES X ASEGURADORA[HSUNOMBRE] y PACIENTES X ASEGURADORA[GDENOMBRE].
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Filtro de página**: PACIENTES X ASEGURADORA[HSUNOMBRE] no en ('ATENCION DOMICILIARIA', 'HOSPITALIZACION PARCIAL')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día según el modo de las tablas de la página (DirectQuery, Import). Antes figuraba como Histórico.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
