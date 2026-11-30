---
tablero: TABLERO ENCUESTAS
pagina: TRIAGE
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [Encuestas]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection
---

# TRIAGE

## Propósito
Muestra los visuales Tabla DESCRIPCIÓN, Tarjeta ENCUESTAS CONTESTADAS, Medidor RECIBE ATENCIÓN INDICADA, Medidor SALUD EMPEORA, Medidor PRESENTA SÍNTOMAS, Medidor REQUIERE NUEVA VALORACIÓN POR URGENCIAS, Tarjeta SI RECIBE ATENCIÓN INDICADA, Tarjeta SALUD NO EMPEORA y 6 visuales más. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde ENCUESTA ANTIGUA.

## Fuentes de datos
- **Encuestas**: Origen: consulta SQL sobre planillausuario.dbo.Ec_Urgencias, planillausuario.dbo.Preguntas, planillausuario.dbo.Parametros, planillausuario.dbo.Ws_DetalleEnvioSMS, dgempres10.dbo.genareser en la base DWSES (Import). Condiciones SQL: A.fechaRegistro is not null.

## Indicadores
- **CANTIDAD ENCUESTAS**: Calcula el conteo de valores de la columna oidpreguntas de Encuestas. Unidad: cantidad (conteo). Cálculo: COUNT(Encuestas[oidpreguntas]).
- **ENCUESTAS CONTESTADAS**: Muestra la medida [MAXIMA_9]. Suma, para cada una de las 4 preguntas de la encuesta 9, las respuestas de un sentido y del otro (PREG_n_9 más NO_PREG_1_9 o SI_PREG_n_9) y devuelve la mayor de esas 4 sumas. Unidad: número entero. Cálculo: Encuestas[MAXIMA_9]; medida: VAR Suma1 = SUM(Encuestas[PREG_1_9]) + SUM(Encuestas[NO_PREG_1_9]) VAR Suma2 = SUM(Encuestas[PREG_2_9]) + SUM(Encuestas[SI_PREG_2_9]) VAR Suma3 = SUM(Encuestas[PREG_3_9]) + SUM(Encuestas[SI_PREG_3_9]….
- **RECIBE ATENCIÓN INDICADA**: Muestra la medida [%CUMPLIMIENTO_1_9]. Calcula la división de la suma de la columna PREG_1_9 de Encuestas entre la suma de la columna CANTIDAD_1_9 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_1_9]; medida: SUM(Encuestas[PREG_1_9])/SUM(Encuestas[CANTIDAD_1_9]).
- **SALUD EMPEORA**: Muestra la medida [%CUMPLIMIENTO_2_9]. Calcula 1 menos la división de la suma de la columna PREG_2_9 de Encuestas entre la suma de la columna CANTIDAD_2_9 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_2_9]; medida: 1-(SUM(Encuestas[PREG_2_9])/SUM(Encuestas[CANTIDAD_2_9])).
- **PRESENTA SÍNTOMAS**: Muestra la medida [%CUMPLIMIENTO_3_9]. Calcula 1 menos la división de la suma de la columna PREG_3_9 de Encuestas entre la suma de la columna CANTIDAD_3_9 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_3_9]; medida: 1-(SUM(Encuestas[PREG_3_9])/SUM(Encuestas[CANTIDAD_3_9])).
- **REQUIERE NUEVA VALORACIÓN POR URGENCIAS**: Muestra la medida [%CUMPLIMIENTO_4_9]. Calcula 1 menos la división de la suma de la columna PREG_4_9 de Encuestas entre la suma de la columna CANTIDAD_4_9 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_4_9]; medida: 1-(SUM(Encuestas[PREG_4_9])/SUM(Encuestas[CANTIDAD_4_9])).
- **SI RECIBE ATENCIÓN INDICADA**: Calcula la suma de la columna PREG_1_9 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_1_9]).
- **SALUD NO EMPEORA**: Calcula la suma de la columna PREG_2_9 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_2_9]).
- **NO PRESENTA SÍNTOMAS**: Calcula la suma de la columna PREG_3_9 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_3_9]).
- **NO REQUIERE VALORACIÓN**: Calcula la suma de la columna PREG_4_9 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_4_9]).
- **NO RECIBE ATENCIÓN INDICADA**: Calcula la suma de la columna NO_PREG_1_9 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[NO_PREG_1_9]).
- **SALUD EMPEORA (2)**: Calcula la suma de la columna SI_PREG_2_9 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[SI_PREG_2_9]).
- **PRESENTA SÍNTOMAS (2)**: Calcula la suma de la columna SI_PREG_3_9 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[SI_PREG_3_9]).
- **REQUIERE VALORACIÓN**: Calcula la suma de la columna SI_PREG_4_9 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[SI_PREG_4_9]).

## Visuales
- **Tabla DESCRIPCIÓN**: Campos: DESCRIPCIÓN (Encuestas[DESCRIPCION]), CANTIDAD ENCUESTAS (COUNT(Encuestas[oidpreguntas])). Filtros: Encuestas[oidtipoencuesta] = 9; Encuestas[DESCRIPCION] en ('1.¿Recibió por parte de su asegurador la atención médica ambulatoria indicada en nuestro servicio de Urgencias?', '2.¿Siente que su condición de salud se ha deteriorado?', '3.Ha presentado alguno de estos signos: fiebre, dolor torácico, dificultad para respirar, intolerancia a la vía oral.', '4.¿Considera usted que requiere una nueva valoración en urgencias del hospital?.'); Encuestas[RESPUESTA] no está vacío.
- **Tarjeta ENCUESTAS CONTESTADAS**: Campos: ENCUESTAS CONTESTADAS (Encuestas[MAXIMA_9])
- **Medidor RECIBE ATENCIÓN INDICADA**: Campos: RECIBE ATENCIÓN INDICADA (Encuestas[%CUMPLIMIENTO_1_9])
- **Medidor SALUD EMPEORA**: Campos: SALUD EMPEORA (Encuestas[%CUMPLIMIENTO_2_9])
- **Medidor PRESENTA SÍNTOMAS**: Campos: PRESENTA SÍNTOMAS (Encuestas[%CUMPLIMIENTO_3_9])
- **Medidor REQUIERE NUEVA VALORACIÓN POR URGENCIAS**: Campos: REQUIERE NUEVA VALORACIÓN POR URGENCIAS (Encuestas[%CUMPLIMIENTO_4_9])
- **Tarjeta SI RECIBE ATENCIÓN INDICADA**: Campos: SI RECIBE ATENCIÓN INDICADA (SUM(Encuestas[PREG_1_9]))
- **Tarjeta SALUD NO EMPEORA**: Campos: SALUD NO EMPEORA (SUM(Encuestas[PREG_2_9]))
- **Tarjeta NO PRESENTA SÍNTOMAS**: Campos: NO PRESENTA SÍNTOMAS (SUM(Encuestas[PREG_3_9]))
- **Tarjeta NO REQUIERE VALORACIÓN**: Campos: NO REQUIERE VALORACIÓN (SUM(Encuestas[PREG_4_9]))
- **Tarjeta NO RECIBE ATENCIÓN INDICADA**: Campos: NO RECIBE ATENCIÓN INDICADA (SUM(Encuestas[NO_PREG_1_9]))
- **Tarjeta SALUD EMPEORA**: Campos: SALUD EMPEORA (SUM(Encuestas[SI_PREG_2_9]))
- **Tarjeta PRESENTA SÍNTOMAS**: Campos: PRESENTA SÍNTOMAS (SUM(Encuestas[SI_PREG_3_9]))
- **Tarjeta REQUIERE VALORACIÓN**: Campos: REQUIERE VALORACIÓN (SUM(Encuestas[SI_PREG_4_9]))
- **Segmentaciones**: Filtran la página por Encuestas[fechaRegistro].
- **Botones de navegación**: Un botón lleva a ENCUESTA ANTIGUA.

## Reglas de negocio
- **Filtro de página**: Encuestas[oidtipoencuesta] = 9.
- **Filtro de página (2)**: Encuestas[DESCRIPCION] en ('1.¿Recibió por parte de su asegurador la atención médica ambulatoria indicada en nuestro servicio de Urgencias?', '2.¿Siente que su condición de salud se ha deteriorado?', '4.¿Considera usted que requiere una nueva valoración en urgencias del hospital?.', '3.Ha presentado alguno de estos signos: fiebre, dolor torácico, dificultad para respirar, intolerancia a la vía oral.')
- **Filtro de página (3)**: Encuestas[estado] = 4.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
