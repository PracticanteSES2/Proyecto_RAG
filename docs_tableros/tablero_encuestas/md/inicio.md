---
tablero: TABLERO ENCUESTAS
pagina: INICIO
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [Calendario, ENCUESTAS_2026, ENCUESTA_SATISFACCIÓN, Encuestas_Pivote]
actualizado: 2026-11-30
version: 2
id_pagina: c9f232e53629360c4a97
---

# INICIO

## Propósito
Muestra los visuales Tarjeta ENCUESTAS, Tarjeta PERCEPCIÓN, Tarjeta NPS, Tarjeta %USUARIOS SATISFECHOS, Tarjeta % Recomendabilidad, Tarjeta TOTAL RESPUESTAS, Tabla DOCUMENTO. Tiene segmentaciones para filtrar la página. Página visible del informe; se llega desde NPS GENERAL .

## Fuentes de datos
- **Calendario**: Origen: tabla calculada con DAX `CALENDAR("2025-01-01",DATE(YEAR(TODAY()),12,31))` (Import). Tabla calculada con DAX: CALENDAR("2025-01-01",DATE(YEAR(TODAY()),12,31))
- **ENCUESTAS_2026**: Origen: consulta SQL sobre PlanillaUsuario.dbo.Ec_Urgencias, encuestas, planillaUsuario.dbo.Preguntas, planillaUsuario.dbo.Parametros, planillaUsuario.dbo.TipoEncuesta en la base DWSES (Import). Condiciones SQL: OidIngreso <> 0; tel.GENPACIEN = i.Oid; a.OidTipoEncuesta IN (0,11,12,13,14,15); ….
- **ENCUESTA_SATISFACCIÓN**: Origen: consulta SQL sobre planillausuario.dbo.Ec_Urgencias, planillausuario.dbo.Preguntas, planillausuario.dbo.Parametros, planillausuario.dbo.Ws_DetalleEnvioSMS, dgempres10.dbo.genareser en la base DWSES (Import). Condiciones SQL: J.OID=K.GENPACIEN; B.Activo IN (1); A.OidTipoEncuesta IN (11); ….
- **Encuestas_Pivote**: Origen: tabla calculada con DAX `SUMMARIZE( 'ENCUESTAS_2026', 'ENCUESTAS_2026'[OidIngreso], "Calificacion", MAXX( FILTER( 'ENCUESTAS_2026', 'ENCUESTAS_2026'[OidIngreso] = E…` (Import). Tabla calculada con DAX: SUMMARIZE( 'ENCUESTAS_2026', 'ENCUESTAS_2026'[OidIngreso], "Calificacion", MAXX( FILTER( 'ENCUESTAS_2026', 'ENCUESTAS_2026'[OidIngreso] = EARLIER('ENCUESTAS_20….

## Indicadores
- **ENCUESTAS**: Calcula el conteo de valores distintos de la columna OidIngreso de ENCUESTAS_2026. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(ENCUESTAS_2026[OidIngreso]).
- **PERCEPCIÓN**: Muestra la medida [% Buenas]. Divide las filas de ENCUESTAS_2026 con RESPUESTA Excelente, Muy Bueno, Bueno o Si entre las filas con RESPUESTA Si, Excelente, No, Muy Malo, Regular, Malo, Bueno o Muy Bueno; ambos conteos se limitan a 36 preguntas de ENCUESTA_SATISFACCIÓN[OID_PREGUNTA] (245 a 250, 253 a 266, 268 a 278 y 282 a 286). Unidad: porcentaje (formato 0.00 %). Cálculo: ENCUESTAS_2026[% Buenas]; medida: VAR Buenas = CALCULATE( COUNTROWS('ENCUESTAS_2026'), 'ENCUESTAS_2026'[RESPUESTA] IN {"Excelente", "Muy Bueno", "Bueno", "Si"}, 'ENCUESTA_SATISFACCIÓN'[OID_PREGUNTA] in {271,269,268,272,273,274,270,24….
- **NPS**: Muestra la medida [NPS2026]. Proporción de promotores: si el mes más alto de FECHA en el contexto es mayo, filas con OidTipoEncuesta = 0 y Codigo 9 o 10 entre filas con OidTipoEncuesta = 0 y Codigo no vacío; en otro mes, filas de la pregunta 241 (PreguntaRelacion) con Codigo 9 o 10 entre todas las filas de la pregunta 241; 0 si no hay datos. Unidad: porcentaje (formato 0.00 %). Cálculo: ENCUESTAS_2026[NPS2026]; medida: VAR MesActual = MAXX(VALUES('ENCUESTAS_2026'[FECHA]), MONTH('ENCUESTAS_2026'[FECHA])) VAR EsMayo = MesActual = 5 VAR Promotores = IF(EsMayo, CALCULATE(COUNTROWS('ENCUESTAS_2026'), 'ENCUESTAS_2026'[Oi….
- **%USUARIOS SATISFECHOS**: Muestra la medida [% Usuarios Satisfechos]. Divide las filas de ENCUESTAS_2026 con SATIS_RES MUY BUENA o BUENA, o con RESPUESTA EXCELENTE, MUY BUENO, BUENO o SI, entre las filas con cualquier SATIS_RES (MUY BUENA a MUY MALA) o con esas mismas RESPUESTA. Unidad: porcentaje (formato 0.00 %). Cálculo: ENCUESTAS_2026[% Usuarios Satisfechos]; medida: VAR _satisfechos = CALCULATE ( COUNTROWS ( ENCUESTAS_2026 ), OR( ENCUESTAS_2026[SATIS_RES] IN { "MUY BUENA", "BUENA" }, ENCUESTAS_2026[RESPUESTA] IN { "EXCELENTE", "MUY BUENO", "BUENO" ,"SI"} ) ) VAR….
- **% Recomendabilidad**: Muestra la medida [% Recomendabilidad]. Para la pregunta 241 (preguntarelacion), divide las respuestas con Codigo de 6 a 10 entre las respuestas con Codigo de 0 a 10 (conteo de Oid); 0 si no hay respuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: ENCUESTAS_2026[% Recomendabilidad]; medida: VAR DefinitivamenteSi = CALCULATE(COUNTA(Encuestas_2026[Oid]), Encuestas_2026[preguntarelacion]=241, Encuestas_2026[Codigo] IN {"9","10"}) VAR ProbablementeSi = CALCULATE(COUNTA(Encuestas_2026[Oid]),….
- **TOTAL RESPUESTAS**: Calcula el conteo de valores de la columna RESPUESTA de ENCUESTAS_2026. Unidad: cantidad (conteo). Cálculo: COUNT(ENCUESTAS_2026[RESPUESTA]).
- **PACIENTE**: Muestra el valor de la columna ENCUESTAS_2026[GPANOMCOM] (agregado con MIN, un valor por fila del visual). Unidad: la de la columna. Cálculo: MIN(ENCUESTAS_2026[GPANOMCOM]).
- **TELEFONO**: Muestra el valor de la columna ENCUESTAS_2026[PACTELEFONO] (agregado con MIN, un valor por fila del visual). Unidad: la de la columna. Cálculo: MIN(ENCUESTAS_2026[PACTELEFONO]).
- **FECHA**: Muestra el valor de la columna ENCUESTAS_2026[FECHA] (agregado con MIN, un valor por fila del visual). Unidad: la de la columna. Cálculo: MIN(ENCUESTAS_2026[FECHA]).
- **CALIFICACION**: Muestra el valor de la columna ENCUESTAS_2026[RESPUESTA] (agregado con MIN, un valor por fila del visual). Unidad: la de la columna. Cálculo: MIN(ENCUESTAS_2026[RESPUESTA]).

## Visuales
- **Tarjeta ENCUESTAS**: Campos: ENCUESTAS (DISTINCTCOUNT(ENCUESTAS_2026[OidIngreso]))
- **Tarjeta PERCEPCIÓN**: Campos: PERCEPCIÓN (ENCUESTAS_2026[% Buenas])
- **Tarjeta NPS**: Campos: NPS (ENCUESTAS_2026[NPS2026])
- **Tarjeta %USUARIOS SATISFECHOS**: Campos: %USUARIOS SATISFECHOS (ENCUESTAS_2026[% Usuarios Satisfechos])
- **Tarjeta % Recomendabilidad**: Campos: % Recomendabilidad (ENCUESTAS_2026[% Recomendabilidad])
- **Tarjeta TOTAL RESPUESTAS**: Campos: TOTAL RESPUESTAS (COUNT(ENCUESTAS_2026[RESPUESTA]))
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (ENCUESTAS_2026[PACNUMDOC]), PACIENTE (MIN(ENCUESTAS_2026[GPANOMCOM])), TELEFONO (MIN(ENCUESTAS_2026[PACTELEFONO])), FECHA (MIN(ENCUESTAS_2026[FECHA])), CALIFICACION (MIN(ENCUESTAS_2026[RESPUESTA])), Observacion1 (Encuestas_Pivote[Observacion])
- **Segmentaciones**: Filtran la página por Calendario[Date] (Año), Calendario[Date] (Mes), ENCUESTAS_2026[AREA_SERVICIO], ENCUESTAS_2026[TIPO_ENCUESTA_CORTO], ENCUESTAS_2026[TERNOMCOM], ENCUESTAS_2026[PREGUNTAS] y ENCUESTAS_2026[RESPUESTA].
- **Botones de navegación**: «DETALLE NPS» lleva a NPS GENERAL , «UCI» lleva a GLOBAL, «URGENCIAS» lleva a GLOBAL, «GINECO» lleva a GLOBAL, «GENERAL» lleva a GLOBAL, «IMAGENES» lleva a GLOBAL, «HOSPITALIZACION» lleva a GLOBAL, «AMBULATORIO» lleva a GLOBAL, «QUIMIOTERAPIA» lleva a GLOBAL, «ATENCION PREFERENCIAL» lleva a GLOBAL, «HOSPITALIZACION PARCIAL» lleva a GLOBAL, «CARDIONEUROVASCULAR» lleva a GLOBAL, «MEDICINA NUCLAR» lleva a GLOBAL, «CIRUGIA GENERAL» lleva a GLOBAL, «ATENCION DOMICILIARIA» lleva a GLOBAL, «NEONATOS» lleva a GLOBAL, «RADIOTERAPIA» lleva a GLOBAL, «LABORATORIO» lleva a GLOBAL, «PATOLOGIA» lleva a GLOBAL, «FISIOTERAPIA» lleva a GLOBAL, «MADRE CANGURO» lleva a GLOBAL y «CONSULTA EXTERNA» lleva a GLOBAL.

## Reglas de negocio
- **Filtro de página**: ENCUESTAS_2026[AREA_SERVICIO] no está vacío.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
