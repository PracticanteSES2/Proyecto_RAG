---
tablero: TABLERO ENCUESTAS
pagina: NPS GENERAL
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [Calendario, ENCUESTAS_2026, ENCUESTA_SATISFACCIÓN]
actualizado: 2026-11-30
version: 2
id_pagina: 4972de209280105c2212
---

# NPS GENERAL

## Propósito
Muestra los visuales Tarjeta Primera fecha: PREGUNTAS, Tarjeta % SATISFACCION, Tarjeta %NPS, Tarjeta % RECOMENDABILIDAD, Gráfico combinado de líneas y columnas CANNTIDAD DE ENCUESTA Y NPS POR SERVICIO, Gráfico de columnas agrupadas ENCUESTAS POR CALIFICACION, Gráfico de columnas SATISFACCIÓN POR ENCUESTAS REALIZADAS, Gráfico de columnas agrupadas NPS POR ENCUESTAS REALIZADAS. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO, ENCUESTAS, DETALLE RESPUESTAS y ENCUESTA ANTIGUA.

## Fuentes de datos
- **Calendario**: Origen: tabla calculada con DAX `CALENDAR("2025-01-01",DATE(YEAR(TODAY()),12,31))` (Import). Tabla calculada con DAX: CALENDAR("2025-01-01",DATE(YEAR(TODAY()),12,31))
- **ENCUESTAS_2026**: Origen: consulta SQL sobre PlanillaUsuario.dbo.Ec_Urgencias, encuestas, planillaUsuario.dbo.Preguntas, planillaUsuario.dbo.Parametros, planillaUsuario.dbo.TipoEncuesta en la base DWSES (Import). Condiciones SQL: OidIngreso <> 0; tel.GENPACIEN = i.Oid; a.OidTipoEncuesta IN (0,11,12,13,14,15); ….
- **ENCUESTA_SATISFACCIÓN**: Origen: consulta SQL sobre planillausuario.dbo.Ec_Urgencias, planillausuario.dbo.Preguntas, planillausuario.dbo.Parametros, planillausuario.dbo.Ws_DetalleEnvioSMS, dgempres10.dbo.genareser en la base DWSES (Import). Condiciones SQL: J.OID=K.GENPACIEN; B.Activo IN (1); A.OidTipoEncuesta IN (11); ….

## Indicadores
- **Primera fecha: PREGUNTAS**: Muestra el valor de la columna ENCUESTAS_2026[PREGUNTAS] (agregado con MIN, un valor por fila del visual). Unidad: la de la columna. Cálculo: MIN(ENCUESTAS_2026[PREGUNTAS]).
- **% SATISFACCION**: Muestra la medida [% Usuarios Satisfechos]. Divide las filas de ENCUESTAS_2026 con SATIS_RES MUY BUENA o BUENA, o con RESPUESTA EXCELENTE, MUY BUENO, BUENO o SI, entre las filas con cualquier SATIS_RES (MUY BUENA a MUY MALA) o con esas mismas RESPUESTA. Unidad: porcentaje (formato 0.00 %). Cálculo: ENCUESTAS_2026[% Usuarios Satisfechos]; medida: VAR _satisfechos = CALCULATE ( COUNTROWS ( ENCUESTAS_2026 ), OR( ENCUESTAS_2026[SATIS_RES] IN { "MUY BUENA", "BUENA" }, ENCUESTAS_2026[RESPUESTA] IN { "EXCELENTE", "MUY BUENO", "BUENO" ,"SI"} ) ) VAR….
- **%NPS**: Muestra la medida [NPS2026]. Proporción de promotores: si el mes más alto de FECHA en el contexto es mayo, filas con OidTipoEncuesta = 0 y Codigo 9 o 10 entre filas con OidTipoEncuesta = 0 y Codigo no vacío; en otro mes, filas de la pregunta 241 (PreguntaRelacion) con Codigo 9 o 10 entre todas las filas de la pregunta 241; 0 si no hay datos. Unidad: porcentaje (formato 0.00 %). Cálculo: ENCUESTAS_2026[NPS2026]; medida: VAR MesActual = MAXX(VALUES('ENCUESTAS_2026'[FECHA]), MONTH('ENCUESTAS_2026'[FECHA])) VAR EsMayo = MesActual = 5 VAR Promotores = IF(EsMayo, CALCULATE(COUNTROWS('ENCUESTAS_2026'), 'ENCUESTAS_2026'[Oi….
- **% RECOMENDABILIDAD**: Muestra la medida [% Recomendabilidad]. Para la pregunta 241 (preguntarelacion), divide las respuestas con Codigo de 6 a 10 entre las respuestas con Codigo de 0 a 10 (conteo de Oid); 0 si no hay respuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: ENCUESTAS_2026[% Recomendabilidad]; medida: VAR DefinitivamenteSi = CALCULATE(COUNTA(Encuestas_2026[Oid]), Encuestas_2026[preguntarelacion]=241, Encuestas_2026[Codigo] IN {"9","10"}) VAR ProbablementeSi = CALCULATE(COUNTA(Encuestas_2026[Oid]),….
- **TOTAL ENCUESTAS**: Calcula el conteo de valores de la columna OidIngreso de ENCUESTAS_2026. Unidad: cantidad (conteo). Cálculo: COUNT(ENCUESTAS_2026[OidIngreso]).
- **ENCUESTAS**: Calcula el conteo de valores distintos de la columna OidIngreso de ENCUESTAS_2026. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(ENCUESTAS_2026[OidIngreso]).
- **PROMOTOR**: Calcula la suma de la columna PROMOTOR2026 de ENCUESTAS_2026. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(ENCUESTAS_2026[PROMOTOR2026]); ENCUESTAS_2026[PROMOTOR2026] es una columna calculada: IF( 'ENCUESTAS_2026'[PreguntaRelacion] = 241 && 'ENCUESTAS_2026'[Codigo] IN {"9","10"}, 1, 0 ).
- **NEUTRO**: Calcula la suma de la columna NEUTRA2026 de ENCUESTAS_2026. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(ENCUESTAS_2026[NEUTRA2026]); ENCUESTAS_2026[NEUTRA2026] es una columna calculada: IF( 'ENCUESTAS_2026'[PreguntaRelacion] IN {241} && 'ENCUESTAS_2026'[Codigo] IN {"6","7","8"}, 1, 0 ).
- **DETRACTOR**: Calcula la suma de la columna NO_RECOMIENDA de ENCUESTAS_2026. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(ENCUESTAS_2026[NO_RECOMIENDA]); ENCUESTAS_2026[NO_RECOMIENDA] es una columna calculada: IF( 'ENCUESTAS_2026'[PreguntaRelacion] IN {241} && 'ENCUESTAS_2026'[Codigo] IN {"0","1","2","3","4","5"}, 1, 0 ).

## Visuales
- **Tarjeta Primera fecha: PREGUNTAS**: Campos: Primera fecha: PREGUNTAS (MIN(ENCUESTAS_2026[PREGUNTAS])). Filtros: ENCUESTAS_2026[preguntarelacion] = 241.
- **Tarjeta % SATISFACCION**: Campos: % SATISFACCION (ENCUESTAS_2026[% Usuarios Satisfechos])
- **Tarjeta %NPS**: Campos: %NPS (ENCUESTAS_2026[NPS2026])
- **Tarjeta % RECOMENDABILIDAD**: Campos: % RECOMENDABILIDAD (ENCUESTAS_2026[% Recomendabilidad])
- **Gráfico combinado de líneas y columnas CANNTIDAD DE ENCUESTA Y NPS POR SERVICIO**: Campos: AREA SERVICIO (ENCUESTAS_2026[AREA_SERVICIO]), TOTAL ENCUESTAS (COUNT(ENCUESTAS_2026[OidIngreso])), NPS (ENCUESTAS_2026[NPS2026]). Filtros: ENCUESTAS_2026[AREA_SERVICIO] no está vacío.
- **Gráfico de columnas agrupadas ENCUESTAS POR CALIFICACION**: Campos: Calificacion_Limpia (ENCUESTAS_2026[Calificacion_Limpia]), ENCUESTAS (DISTINCTCOUNT(ENCUESTAS_2026[OidIngreso]))
- **Gráfico de columnas SATISFACCIÓN POR ENCUESTAS REALIZADAS**: Campos: SATISFACCION (ENCUESTAS_2026[SATIS_RES]), ENCUESTADOS (COUNT(ENCUESTAS_2026[OidIngreso])). Filtros: ENCUESTAS_2026[SATIS_RES] no está vacío.
- **Gráfico de columnas agrupadas NPS POR ENCUESTAS REALIZADAS**: Campos: PROMOTOR (SUM(ENCUESTAS_2026[PROMOTOR2026])), NEUTRO (SUM(ENCUESTAS_2026[NEUTRA2026])), DETRACTOR (SUM(ENCUESTAS_2026[NO_RECOMIENDA]))
- **Segmentaciones**: Filtran la página por Calendario[Date] (Año), Calendario[Date] (Mes), ENCUESTAS_2026[AREA_SERVICIO] y ENCUESTAS_2026[TERNOMCOM].
- **Botones de navegación**: Un botón lleva a INICIO, «DETALLE NPS» lleva a DETALLE RESPUESTAS y «DETALLE ENCUESTAS» lleva a ENCUESTAS.

## Reglas de negocio
- **Filtro de página**: ENCUESTAS_2026[AREA_SERVICIO] no en (vacío, 'BLOQUEADO')
- **Filtro de página (2)**: ENCUESTAS_2026[PREGUNTAS] en ('En una escala de 0 a 10, donde 0 es "No lo recomendaría" y 10 "Lo recomendaría activamente". ¿Qué tanto recomendaría S.E.S. Hospital Universitario de Caldas en caso que un familiar, un colega o un amigo necesitara atención en salud?', 'En una escala de 0 a 10, donde cero es "no lo recomendaría" y diez "lo recomendaría activamente", ¿qué tanto recomendaría al SES-Hospital Universitario de Caldas en caso que un familiar, un colega o un amigo necesitara atención en salud?')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
