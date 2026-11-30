---
tablero: DASHBOARD GESTION
pagina: HISTORICO AUTORIZACIONES
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [CALENDARIO, CENTRAL_AUTORIZACIONES]
actualizado: 2026-11-30
version: 2
id_pagina: fcbc65709c7c0b3959ac
---

# HISTORICO AUTORIZACIONES

## Propósito
Muestra los visuales Tarjeta TOTAL SOLICITUDES, Tarjeta MES ACTUAL, Tabla SOLICITUD, Gráfico combinado de líneas y columnas CATEGORIA. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde CENTRAL AUTORIZACIONES y INICIO TRÁMITE.

## Fuentes de datos
- **CALENDARIO**: Origen: tabla calculada con DAX `CALENDAR("2023-01-01",TODAY())` (Import). Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **CENTRAL_AUTORIZACIONES**: Origen: consulta SQL sobre DN_CENTRAL_AUTORIZACIONES_DW, DN_CATEGORIAS_DW, HISTORIAL_DETECCION_NECESIDADES, DIM_USUARIOS, DIM_INGRESO en la base DWSES (Import). Condiciones SQL: AA.SSOID=A.Oid; AA.ESTADOOID IN (3,4); B.Oid IN (171,174,172,177,289,179,181,178,182,183,180,229,375,367,377,384,404); ….

## Indicadores
- **TOTAL SOLICITUDES**: Calcula el conteo de valores distintos de la columna OID_SOLICITUD de CENTRAL_AUTORIZACIONES. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(CENTRAL_AUTORIZACIONES[OID_SOLICITUD]).
- **TIEMPO EN TRÁMITE**: Calcula la suma de la columna TIEMPO_TRAMITE de CENTRAL_AUTORIZACIONES. Unidad: horas (la columna se calcula en la consulta SQL con DATEDIFF). Cálculo: SUM(CENTRAL_AUTORIZACIONES[TIEMPO_TRAMITE]).
- **TIEMPO EN TRÁMITE (2)**: Calcula el promedio de la columna TIEMPO_TRAMITE de CENTRAL_AUTORIZACIONES. Unidad: horas (la columna se calcula en la consulta SQL con DATEDIFF). Cálculo: AVERAGE(CENTRAL_AUTORIZACIONES[TIEMPO_TRAMITE]).

## Visuales
- **Tarjeta TOTAL SOLICITUDES**: Campos: TOTAL SOLICITUDES (DISTINCTCOUNT(CENTRAL_AUTORIZACIONES[OID_SOLICITUD]))
- **Tarjeta MES ACTUAL**: Campos: MES ACTUAL (DISTINCTCOUNT(CENTRAL_AUTORIZACIONES[OID_SOLICITUD])). Filtros: CENTRAL_AUTORIZACIONES[SsFechaC] es el mes actual.
- **Tabla SOLICITUD**: Campos: SOLICITUD (CENTRAL_AUTORIZACIONES[OID_SOLICITUD]), CATEGORIA (CENTRAL_AUTORIZACIONES[CATEGORIA_SOLICITUD]), FECHA CREACION (CENTRAL_AUTORIZACIONES[SsFechaC]), FECHA SEGUIMIENTO (CENTRAL_AUTORIZACIONES[HSSFECHA]), DOCUMENTO PACIENTE (CENTRAL_AUTORIZACIONES[DOCUMENTO_PACIENTE]), NOMBRE (CENTRAL_AUTORIZACIONES[GPANOMCOM]), INGRESO (CENTRAL_AUTORIZACIONES[INGRESO]), DESCRIPCION (CENTRAL_AUTORIZACIONES[SsDescripcion]), USUARIO (CENTRAL_AUTORIZACIONES[USUARIO_ASIGNACION]), TIEMPO EN TRÁMITE (SUM(CENTRAL_AUTORIZACIONES[TIEMPO_TRAMITE]))
- **Gráfico combinado de líneas y columnas CATEGORIA**: Campos: CATEGORIA (CENTRAL_AUTORIZACIONES[CATEGORIA_SOLICITUD]), CANTIDAD SOLICITUDES (DISTINCTCOUNT(CENTRAL_AUTORIZACIONES[OID_SOLICITUD])), TIEMPO EN TRÁMITE (AVERAGE(CENTRAL_AUTORIZACIONES[TIEMPO_TRAMITE]))
- **Segmentaciones**: Filtran la página por CENTRAL_AUTORIZACIONES[SsFechaC] (Año), CENTRAL_AUTORIZACIONES[SsFechaC] (Mes), CENTRAL_AUTORIZACIONES[USUARIO_ASIGNACION], CENTRAL_AUTORIZACIONES[CATEGORIA_SOLICITUD] y CENTRAL_AUTORIZACIONES[ESTADO].
- **Botones de navegación**: Un botón lleva a INICIO TRÁMITE.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
