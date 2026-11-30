---
tablero: DASHBOARD GESTION
pagina: OXIGENO EN CASA
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [CALENDARIO, CENTRAL_AUTORIZACIONES]
actualizado: 2026-11-30
version: 2
id_pagina: b3445988c77d70baae0e
---

# OXIGENO EN CASA

## Propósito
Muestra los visuales Tarjeta TIEMPO EXCEDIDO, Tarjeta MES ACTUAL, Tabla SOLICITUD, Gráfico de líneas SsFechaC Año. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde CENTRAL AUTORIZACIONES y INICIO TRÁMITE.

## Fuentes de datos
- **CALENDARIO**: Origen: tabla calculada con DAX `CALENDAR("2023-01-01",TODAY())` (Import). Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **CENTRAL_AUTORIZACIONES**: Origen: consulta SQL sobre DN_CENTRAL_AUTORIZACIONES_DW, DN_CATEGORIAS_DW, HISTORIAL_DETECCION_NECESIDADES, DIM_USUARIOS, DIM_INGRESO en la base DWSES (Import). Condiciones SQL: AA.SSOID=A.Oid; AA.ESTADOOID IN (3,4); B.Oid IN (171,174,172,177,289,179,181,178,182,183,180,229,375,367,377,384,404); ….

## Indicadores
- **TIEMPO EXCEDIDO**: Calcula el conteo de valores distintos de la columna OID_SOLICITUD de CENTRAL_AUTORIZACIONES. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(CENTRAL_AUTORIZACIONES[OID_SOLICITUD]).
- **INGRESO**: Calcula la suma de la columna INGRESO de CENTRAL_AUTORIZACIONES. Unidad: por confirmar. Cálculo: SUM(CENTRAL_AUTORIZACIONES[INGRESO]).
- **TIEMPO EN TRÁMITE**: Calcula la suma de la columna TIEMPO_TRAMITE de CENTRAL_AUTORIZACIONES. Unidad: horas (la columna se calcula en la consulta SQL con DATEDIFF). Cálculo: SUM(CENTRAL_AUTORIZACIONES[TIEMPO_TRAMITE]).
- **TIEMPO PARA PRIMER SEGUIMIENTO**: Calcula el promedio de la columna TIEMPO_PARA_PRIMER_SEGUIMIENTO de CENTRAL_AUTORIZACIONES. Unidad: horas (la columna se calcula en la consulta SQL con DATEDIFF). Cálculo: AVERAGE(CENTRAL_AUTORIZACIONES[TIEMPO_PARA_PRIMER_SEGUIMIENTO]).
- **TIEMPO EN TRAMITE (2)**: Calcula el promedio de la columna TIEMPO_TRAMITE de CENTRAL_AUTORIZACIONES. Unidad: horas (la columna se calcula en la consulta SQL con DATEDIFF). Cálculo: AVERAGE(CENTRAL_AUTORIZACIONES[TIEMPO_TRAMITE]).

## Visuales
- **Tarjeta TIEMPO EXCEDIDO**: Campos: TIEMPO EXCEDIDO (DISTINCTCOUNT(CENTRAL_AUTORIZACIONES[OID_SOLICITUD])). Filtros: CENTRAL_AUTORIZACIONES[SsFechaC] >= el segundo de '2024-11-01'; CENTRAL_AUTORIZACIONES[FUERA_DE_TIEMPO] = 1.
- **Tarjeta MES ACTUAL**: Campos: MES ACTUAL (DISTINCTCOUNT(CENTRAL_AUTORIZACIONES[OID_SOLICITUD])). Filtros: CENTRAL_AUTORIZACIONES[SsFechaC] es el mes actual.
- **Tabla SOLICITUD**: Campos: SOLICITUD (CENTRAL_AUTORIZACIONES[OID_SOLICITUD]), FECHA CREACION (CENTRAL_AUTORIZACIONES[SsFechaC]), FECHA SEGUIMIENTO (CENTRAL_AUTORIZACIONES[HSSFECHA]), DOCUMENTO PACIENTE (CENTRAL_AUTORIZACIONES[DOCUMENTO_PACIENTE]), NOMBRE COMPLETO (CENTRAL_AUTORIZACIONES[GPANOMCOM]), INGRESO (SUM(CENTRAL_AUTORIZACIONES[INGRESO])), EPS (CENTRAL_AUTORIZACIONES[EPS]), DESCRIPCION (CENTRAL_AUTORIZACIONES[SsDescripcion]), USUARIO (CENTRAL_AUTORIZACIONES[USUARIO_ASIGNACION]), TIEMPO EN TRÁMITE (SUM(CENTRAL_AUTORIZACIONES[TIEMPO_TRAMITE])). Filtros: CENTRAL_AUTORIZACIONES[EstadoOid] ≠ 4; SUM(CENTRAL_AUTORIZACIONES[TIEMPO_TRAMITE]) > 16; CENTRAL_AUTORIZACIONES[SsFechaC] >= el segundo de '2024-11-01'.
- **Gráfico de líneas SsFechaC Año**: Campos: SsFechaC Año (CENTRAL_AUTORIZACIONES[SsFechaC] (Año)), SsFechaC Mes (CENTRAL_AUTORIZACIONES[SsFechaC] (Mes)), TIEMPO PARA PRIMER SEGUIMIENTO (AVERAGE(CENTRAL_AUTORIZACIONES[TIEMPO_PARA_PRIMER_SEGUIMIENTO])), TIEMPO EN TRAMITE (AVERAGE(CENTRAL_AUTORIZACIONES[TIEMPO_TRAMITE]))
- **Segmentaciones**: Filtran la página por CENTRAL_AUTORIZACIONES[SsFechaC] (Año), CENTRAL_AUTORIZACIONES[SsFechaC] (Mes), CENTRAL_AUTORIZACIONES[USUARIO_ASIGNACION] y CENTRAL_AUTORIZACIONES[EPS].
- **Botones de navegación**: Un botón lleva a INICIO TRÁMITE.

## Reglas de negocio
- **Filtro de página**: CENTRAL_AUTORIZACIONES[CATEGORIA_SOLICITUD] = 'OXIGENO EN CASA'.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
