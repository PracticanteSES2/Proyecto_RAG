---
tablero: TABLERO ENCUESTAS
pagina: NPS MES
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [ENCUESTAS_2026, ENCUESTA_SATISFACCIÓN]
actualizado: 2026-11-30
version: 2
id_pagina: f304dc7a8ca48c17eadf
---

# NPS MES

## Propósito
Muestra los visuales Tarjeta Primera fecha: PREGUNTAS, Tarjeta SATISFECHOS, Tarjeta %NPS, Gráfico combinado de líneas y columnas CANNTIDAD DE ENCUESTA Y NPS POR SERVICIO, Gráfico de columnas agrupadas ENCUESTAS POR CALIFICACION, Gráfico de columnas SATISFACCIÓN POR ENCUESTAS REALIZADAS, Gráfico de columnas agrupadas NPS POR ENCUESTAS REALIZADAS. Tiene segmentaciones para filtrar la página. Página oculta en el informe.

## Fuentes de datos
- **ENCUESTAS_2026**: Origen: consulta SQL sobre PlanillaUsuario.dbo.Ec_Urgencias, encuestas, planillaUsuario.dbo.Preguntas, planillaUsuario.dbo.Parametros, planillaUsuario.dbo.TipoEncuesta en la base DWSES (Import). Condiciones SQL: OidIngreso <> 0; tel.GENPACIEN = i.Oid; a.OidTipoEncuesta IN (0,11,12,13,14,15); ….
- **ENCUESTA_SATISFACCIÓN**: Origen: consulta SQL sobre planillausuario.dbo.Ec_Urgencias, planillausuario.dbo.Preguntas, planillausuario.dbo.Parametros, planillausuario.dbo.Ws_DetalleEnvioSMS, dgempres10.dbo.genareser en la base DWSES (Import). Condiciones SQL: J.OID=K.GENPACIEN; B.Activo IN (1); A.OidTipoEncuesta IN (11); ….

## Indicadores
- **Primera fecha: PREGUNTAS**: Muestra el valor de la columna ENCUESTAS_2026[PREGUNTAS] (agregado con MIN, un valor por fila del visual). Unidad: la de la columna. Cálculo: MIN(ENCUESTAS_2026[PREGUNTAS]).
- **SATISFECHOS**: Calcula el conteo de valores de la columna OidIngreso de ENCUESTAS_2026. Unidad: cantidad (conteo). Cálculo: COUNT(ENCUESTAS_2026[OidIngreso]).
- **%NPS**: Muestra la medida [NPS2026]. Proporción de promotores: si el mes más alto de FECHA en el contexto es mayo, filas con OidTipoEncuesta = 0 y Codigo 9 o 10 entre filas con OidTipoEncuesta = 0 y Codigo no vacío; en otro mes, filas de la pregunta 241 (PreguntaRelacion) con Codigo 9 o 10 entre todas las filas de la pregunta 241; 0 si no hay datos. Unidad: porcentaje (formato 0.00 %). Cálculo: ENCUESTAS_2026[NPS2026]; medida: VAR MesActual = MAXX(VALUES('ENCUESTAS_2026'[FECHA]), MONTH('ENCUESTAS_2026'[FECHA])) VAR EsMayo = MesActual = 5 VAR Promotores = IF(EsMayo, CALCULATE(COUNTROWS('ENCUESTAS_2026'), 'ENCUESTAS_2026'[Oi….
- **PROMOTOR**: Calcula la suma de la columna PROMOTOR2026 de ENCUESTAS_2026. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(ENCUESTAS_2026[PROMOTOR2026]); ENCUESTAS_2026[PROMOTOR2026] es una columna calculada: IF( 'ENCUESTAS_2026'[PreguntaRelacion] = 241 && 'ENCUESTAS_2026'[Codigo] IN {"9","10"}, 1, 0 ).
- **NEUTRO**: Calcula la suma de la columna NEUTRA2026 de ENCUESTAS_2026. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(ENCUESTAS_2026[NEUTRA2026]); ENCUESTAS_2026[NEUTRA2026] es una columna calculada: IF( 'ENCUESTAS_2026'[PreguntaRelacion] IN {241} && 'ENCUESTAS_2026'[Codigo] IN {"6","7","8"}, 1, 0 ).
- **DETRACTOR**: Calcula la suma de la columna NO_RECOMIENDA de ENCUESTAS_2026. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(ENCUESTAS_2026[NO_RECOMIENDA]); ENCUESTAS_2026[NO_RECOMIENDA] es una columna calculada: IF( 'ENCUESTAS_2026'[PreguntaRelacion] IN {241} && 'ENCUESTAS_2026'[Codigo] IN {"0","1","2","3","4","5"}, 1, 0 ).

## Visuales
- **Tarjeta Primera fecha: PREGUNTAS**: Campos: Primera fecha: PREGUNTAS (MIN(ENCUESTAS_2026[PREGUNTAS])). Filtros: ENCUESTAS_2026[preguntarelacion] = 241.
- **Tarjeta SATISFECHOS**: Campos: SATISFECHOS (COUNT(ENCUESTAS_2026[OidIngreso])). Filtros: ENCUESTAS_2026[SATIS_RES] en ('BUENA', 'MUY BUENA')
- **Tarjeta %NPS**: Campos: %NPS (ENCUESTAS_2026[NPS2026]). Filtros: ENCUESTAS_2026[preguntarelacion] = 241.
- **Gráfico combinado de líneas y columnas CANNTIDAD DE ENCUESTA Y NPS POR SERVICIO**: Campos: AREA SERVICIO (ENCUESTAS_2026[AREA_SERVICIO]), TOTAL ENCUESTAS (COUNT(ENCUESTAS_2026[OidIngreso])), NPS (ENCUESTAS_2026[NPS2026]). Filtros: ENCUESTAS_2026[AREA_SERVICIO] no está vacío.
- **Gráfico de columnas agrupadas ENCUESTAS POR CALIFICACION**: Campos: Calificacion_Limpia (ENCUESTAS_2026[Calificacion_Limpia]), ENCUESTAS (COUNT(ENCUESTAS_2026[OidIngreso]))
- **Gráfico de columnas SATISFACCIÓN POR ENCUESTAS REALIZADAS**: Campos: SATISFACCION (ENCUESTAS_2026[SATIS_RES]), ENCUESTADOS (COUNT(ENCUESTAS_2026[OidIngreso])). Filtros: ENCUESTAS_2026[SATIS_RES] no está vacío.
- **Gráfico de columnas agrupadas NPS POR ENCUESTAS REALIZADAS**: Campos: PROMOTOR (SUM(ENCUESTAS_2026[PROMOTOR2026])), NEUTRO (SUM(ENCUESTAS_2026[NEUTRA2026])), DETRACTOR (SUM(ENCUESTAS_2026[NO_RECOMIENDA]))
- **Segmentaciones**: Filtran la página por ENCUESTAS_2026[AREA_SERVICIO].
- **Botones de navegación**: «DETALLE NPS» lleva a DETALLE RESPUESTAS.

## Reglas de negocio
- **Filtro de página**: ENCUESTAS_2026[AREA_SERVICIO] no en ('BLOQUEADO', vacío)
- **Filtro de página (2)**: ENCUESTAS_2026[preguntarelacion] = 241.
- **Filtro de página (3)**: ENCUESTAS_2026[FECHA] es el mes actual.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
