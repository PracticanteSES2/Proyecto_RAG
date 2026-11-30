---
tablero: DASHBOARD GESTION
pagina: CONSOLIDADO
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [CALENDARIO, CENTRAL_AUTORIZACIONES]
actualizado: 2026-11-30
version: 2
id_pagina: 3a17a1badebe276f701b
---

# CONSOLIDADO

## Propósito
Muestra los visuales Tarjeta TOTAL SOLICITUDES, Tarjeta MES ACTUAL, Matriz SsFechaC Año, Matriz SsFechaC Año (2). Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO TRÁMITE.

## Fuentes de datos
- **CALENDARIO**: Origen: tabla calculada con DAX `CALENDAR("2023-01-01",TODAY())` (Import). Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **CENTRAL_AUTORIZACIONES**: Origen: consulta SQL sobre DN_CENTRAL_AUTORIZACIONES_DW, DN_CATEGORIAS_DW, HISTORIAL_DETECCION_NECESIDADES, DIM_USUARIOS, DIM_INGRESO en la base DWSES (Import). Condiciones SQL: AA.SSOID=A.Oid; AA.ESTADOOID IN (3,4); B.Oid IN (171,174,172,177,289,179,181,178,182,183,180,229,375,367,377,384,404); ….

## Indicadores
- **TOTAL SOLICITUDES**: Calcula el conteo de valores distintos de la columna OID_SOLICITUD de CENTRAL_AUTORIZACIONES. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(CENTRAL_AUTORIZACIONES[OID_SOLICITUD]).

## Visuales
- **Tarjeta TOTAL SOLICITUDES**: Campos: TOTAL SOLICITUDES (DISTINCTCOUNT(CENTRAL_AUTORIZACIONES[OID_SOLICITUD]))
- **Tarjeta MES ACTUAL**: Campos: MES ACTUAL (DISTINCTCOUNT(CENTRAL_AUTORIZACIONES[OID_SOLICITUD])). Filtros: CENTRAL_AUTORIZACIONES[SsFechaC] es el mes actual.
- **Matriz SsFechaC Año**: Campos: SsFechaC Año (CENTRAL_AUTORIZACIONES[SsFechaC] (Año)), SsFechaC Mes (CENTRAL_AUTORIZACIONES[SsFechaC] (Mes)), USUARIO (CENTRAL_AUTORIZACIONES[USUARIO_ASIGNACION]), SOLICITUD (DISTINCTCOUNT(CENTRAL_AUTORIZACIONES[OID_SOLICITUD]))
- **Matriz SsFechaC Año (2)**: Campos: SsFechaC Año (CENTRAL_AUTORIZACIONES[SsFechaC] (Año)), SsFechaC Mes (CENTRAL_AUTORIZACIONES[SsFechaC] (Mes)), CATEGORIA (CENTRAL_AUTORIZACIONES[CATEGORIA_SOLICITUD]), SOLICITUD (DISTINCTCOUNT(CENTRAL_AUTORIZACIONES[OID_SOLICITUD]))
- **Segmentaciones**: Filtran la página por CENTRAL_AUTORIZACIONES[SsFechaC] (Año), CENTRAL_AUTORIZACIONES[SsFechaC] (Mes), CENTRAL_AUTORIZACIONES[USUARIO_ASIGNACION], CENTRAL_AUTORIZACIONES[CATEGORIA_SOLICITUD] y CENTRAL_AUTORIZACIONES[ESTADO].
- **Botones de navegación**: Un botón lleva a INICIO TRÁMITE.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
