---
tablero: TABLERO ENCUESTAS
pagina: DETALLE RESPUESTAS
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [Calendario, ENCUESTAS_2026, ENCUESTA_SATISFACCIÓN, Encuestas_Pivote]
actualizado: 2026-11-30
version: 2
id_pagina: 8b4d00ed757731b08c42
---

# DETALLE RESPUESTAS

## Propósito
Muestra los visuales Tarjeta RESPUESTAS, Matriz PACNUMDOC. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde NPS MES y NPS GENERAL .

## Fuentes de datos
- **Calendario**: Origen: tabla calculada con DAX `CALENDAR("2025-01-01",DATE(YEAR(TODAY()),12,31))` (Import). Tabla calculada con DAX: CALENDAR("2025-01-01",DATE(YEAR(TODAY()),12,31))
- **ENCUESTAS_2026**: Origen: consulta SQL sobre PlanillaUsuario.dbo.Ec_Urgencias, encuestas, planillaUsuario.dbo.Preguntas, planillaUsuario.dbo.Parametros, planillaUsuario.dbo.TipoEncuesta en la base DWSES (Import). Condiciones SQL: OidIngreso <> 0; tel.GENPACIEN = i.Oid; a.OidTipoEncuesta IN (0,11,12,13,14,15); ….
- **ENCUESTA_SATISFACCIÓN**: Origen: consulta SQL sobre planillausuario.dbo.Ec_Urgencias, planillausuario.dbo.Preguntas, planillausuario.dbo.Parametros, planillausuario.dbo.Ws_DetalleEnvioSMS, dgempres10.dbo.genareser en la base DWSES (Import). Condiciones SQL: J.OID=K.GENPACIEN; B.Activo IN (1); A.OidTipoEncuesta IN (11); ….
- **Encuestas_Pivote**: Origen: tabla calculada con DAX `SUMMARIZE( 'ENCUESTAS_2026', 'ENCUESTAS_2026'[OidIngreso], "Calificacion", MAXX( FILTER( 'ENCUESTAS_2026', 'ENCUESTAS_2026'[OidIngreso] = E…` (Import). Tabla calculada con DAX: SUMMARIZE( 'ENCUESTAS_2026', 'ENCUESTAS_2026'[OidIngreso], "Calificacion", MAXX( FILTER( 'ENCUESTAS_2026', 'ENCUESTAS_2026'[OidIngreso] = EARLIER('ENCUESTAS_20….

## Indicadores
- **RESPUESTAS**: Calcula el conteo de valores de la columna OidIngreso de ENCUESTAS_2026. Unidad: cantidad (conteo). Cálculo: COUNT(ENCUESTAS_2026[OidIngreso]).
- **PACIENTE**: Muestra el valor de la columna ENCUESTAS_2026[GPANOMCOM] (agregado con MIN, un valor por fila del visual). Unidad: la de la columna. Cálculo: MIN(ENCUESTAS_2026[GPANOMCOM]).
- **FECHA**: Muestra el valor de la columna ENCUESTAS_2026[FECHA] (agregado con MAX, un valor por fila del visual). Unidad: la de la columna. Cálculo: MAX(ENCUESTAS_2026[FECHA]).
- **CALIFICACION**: Muestra el valor de la columna Encuestas_Pivote[Calificacion] (agregado con MAX, un valor por fila del visual). Unidad: la de la columna. Cálculo: MAX(Encuestas_Pivote[Calificacion]).
- **OBSERVACION**: Muestra el valor de la columna ENCUESTAS_2026[Observacion] (agregado con MIN, un valor por fila del visual). Unidad: la de la columna. Cálculo: MIN(ENCUESTAS_2026[Observacion]).
- **TELEFONO**: Muestra el valor de la columna ENCUESTAS_2026[PACTELEFONO] (agregado con MIN, un valor por fila del visual). Unidad: la de la columna. Cálculo: MIN(ENCUESTAS_2026[PACTELEFONO]).

## Visuales
- **Tarjeta RESPUESTAS**: Campos: RESPUESTAS (COUNT(ENCUESTAS_2026[OidIngreso]))
- **Matriz PACNUMDOC**: Campos: PACNUMDOC (ENCUESTAS_2026[PACNUMDOC]), PACIENTE (MIN(ENCUESTAS_2026[GPANOMCOM])), FECHA (MAX(ENCUESTAS_2026[FECHA])), CALIFICACION (MAX(Encuestas_Pivote[Calificacion])), OBSERVACION (MIN(ENCUESTAS_2026[Observacion])), TELEFONO (MIN(ENCUESTAS_2026[PACTELEFONO]))
- **Segmentaciones**: Filtran la página por Calendario[Date] (Día), ENCUESTAS_2026[AREA_SERVICIO] y Encuestas_Pivote[Calificacion].
- **Botones de navegación**: Un botón lleva a NPS GENERAL.

## Reglas de negocio
- **Filtro de página**: ENCUESTAS_2026[preguntarelacion] = 242.
- **Filtro de página (2)**: ENCUESTAS_2026[AREA_SERVICIO] no en (vacío, 'BLOQUEADO')
- **Filtro de página (3)**: ENCUESTAS_2026[FECHA] es el mes actual.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
