---
tablero: TABLERO ENCUESTAS
pagina: CANTIDADES URGENCIAS
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [Encuestas]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectioncc0292c6ac65b607aba3
---

# CANTIDADES URGENCIAS

## Propósito
Muestra los visuales Tabla DESCRIPCIÓN, Tarjeta ENCUESTAS CONTESTADAS, Tarjeta MEDICAMENTOS ENTREGADOS, Tarjeta SALUD MEJORA, Tarjeta SATISFACCION: BUENA, Tarjeta INFORMADO SOBRE PQRS, Tarjeta SATISFACCION: REGULAR, Tarjeta MEDICAMENTOS NO ENTREGADOS y 11 visuales más. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde ENCUESTA ANTIGUA y URGENCIAS.

## Fuentes de datos
- **Encuestas**: Origen: consulta SQL sobre planillausuario.dbo.Ec_Urgencias, planillausuario.dbo.Preguntas, planillausuario.dbo.Parametros, planillausuario.dbo.Ws_DetalleEnvioSMS, dgempres10.dbo.genareser en la base DWSES (Import). Condiciones SQL: A.fechaRegistro is not null.

## Indicadores
- **CANTIDAD ENCUESTAS**: Calcula el conteo de valores de la columna oidpreguntas de Encuestas. Unidad: cantidad (conteo). Cálculo: COUNT(Encuestas[oidpreguntas]).
- **ENCUESTAS CONTESTADAS**: Muestra la medida [MAXIMA_10]. Suma, para cada una de las 8 preguntas de la encuesta 10, las respuestas de un sentido y del otro (PREG_… más NO_…/SI_… de la misma pregunta) y devuelve la mayor de esas 8 sumas. Unidad: número entero. Cálculo: Encuestas[MAXIMA_10]; medida: VAR Suma1 = SUM(Encuestas[PREG_1_10]) + SUM(Encuestas[NO_PREG_1_10]) VAR Suma2 = SUM(Encuestas[PREG_2_10]) + SUM(Encuestas[NO_PREG_2_10]) VAR Suma3 = SUM(Encuestas[PREG_SATIS_10]) + SUM(Encuestas[NO_….
- **MEDICAMENTOS ENTREGADOS**: Calcula la suma de la columna PREG_1_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_1_10]).
- **SALUD MEJORA**: Calcula la suma de la columna PREG_2_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_2_10]).
- **SATISFACCION: BUENA**: Calcula la suma de la columna PREG_SATIS_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_SATIS_10]).
- **INFORMADO SOBRE PQRS**: Calcula la suma de la columna PREG_4_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_4_10]).
- **SATISFACCION: REGULAR**: Calcula la suma de la columna REGULAR_SATIS_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[REGULAR_SATIS_10]).
- **MEDICAMENTOS NO ENTREGADOS**: Calcula la suma de la columna NO_PREG_1_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[NO_PREG_1_10]).
- **SALUD NO MEJORA**: Calcula la suma de la columna NO_PREG_2_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[NO_PREG_2_10]).
- **NO INFORMADO SOBRE PQRS**: Calcula la suma de la columna NO_PREG_4_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[NO_PREG_4_10]).
- **SATISFACCION: MALA**: Calcula la suma de la columna MALA_SATIS_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[MALA_SATIS_10]).
- **SI TRATO DIGNO**: Calcula la suma de la columna PREG_5_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_5_10]).
- **SI ATENCIÓN OPORTUNA**: Calcula la suma de la columna PREG_ATENCION_OPORTUNA10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_ATENCION_OPORTUNA10]).
- **SI RECOMIENDA**: Calcula la suma de la columna PREG_RECOM_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_RECOM_10]).
- **NO TRATO DIGNO**: Calcula la suma de la columna NO_PREG_5_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[NO_PREG_5_10]).
- **DIFICULTADES CON EL SERVICIO**: Calcula la suma de la columna SI_PREG_6_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[SI_PREG_6_10]).
- **NO ATENCIÓN OPORTUNA**: Calcula la suma de la columna NO_ATENCION_OPORTUNA10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[NO_ATENCION_OPORTUNA10]).
- **NO RECOMIENDA**: Calcula la suma de la columna NO_RECOM_10 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[NO_RECOM_10]).

## Visuales
- **Tabla DESCRIPCIÓN**: Campos: DESCRIPCIÓN (Encuestas[DESCRIPCION]), CANTIDAD ENCUESTAS (COUNT(Encuestas[oidpreguntas])). Filtros: Encuestas[RESPUESTA] no está vacío; Encuestas[OID_PREGUNTA] en (223, 224, 225, 226, 227, 228, 229, 230)
- **Tarjeta ENCUESTAS CONTESTADAS**: Campos: ENCUESTAS CONTESTADAS (Encuestas[MAXIMA_10])
- **Tarjeta MEDICAMENTOS ENTREGADOS**: Campos: MEDICAMENTOS ENTREGADOS (SUM(Encuestas[PREG_1_10]))
- **Tarjeta SALUD MEJORA**: Campos: SALUD MEJORA (SUM(Encuestas[PREG_2_10]))
- **Tarjeta SATISFACCION: BUENA**: Campos: SATISFACCION: BUENA (SUM(Encuestas[PREG_SATIS_10]))
- **Tarjeta INFORMADO SOBRE PQRS**: Campos: INFORMADO SOBRE PQRS (SUM(Encuestas[PREG_4_10]))
- **Tarjeta SATISFACCION: REGULAR**: Campos: SATISFACCION: REGULAR (SUM(Encuestas[REGULAR_SATIS_10]))
- **Tarjeta MEDICAMENTOS NO ENTREGADOS**: Campos: MEDICAMENTOS NO ENTREGADOS (SUM(Encuestas[NO_PREG_1_10]))
- **Tarjeta SALUD NO MEJORA**: Campos: SALUD NO MEJORA (SUM(Encuestas[NO_PREG_2_10]))
- **Tarjeta NO INFORMADO SOBRE PQRS**: Campos: NO INFORMADO SOBRE PQRS (SUM(Encuestas[NO_PREG_4_10]))
- **Tarjeta SATISFACCION: MALA**: Campos: SATISFACCION: MALA (SUM(Encuestas[MALA_SATIS_10]))
- **Tarjeta SI TRATO DIGNO**: Campos: SI TRATO DIGNO (SUM(Encuestas[PREG_5_10]))
- **Tarjeta NO DIFICULTADES CON EL SERVICIO**: Campos: NO DIFICULTADES CON EL SERVICIO (SUM(Encuestas[PREG_5_10]))
- **Tarjeta SI ATENCIÓN OPORTUNA**: Campos: SI ATENCIÓN OPORTUNA (SUM(Encuestas[PREG_ATENCION_OPORTUNA10]))
- **Tarjeta SI RECOMIENDA**: Campos: SI RECOMIENDA (SUM(Encuestas[PREG_RECOM_10]))
- **Tarjeta NO TRATO DIGNO**: Campos: NO TRATO DIGNO (SUM(Encuestas[NO_PREG_5_10]))
- **Tarjeta DIFICULTADES CON EL SERVICIO**: Campos: DIFICULTADES CON EL SERVICIO (SUM(Encuestas[SI_PREG_6_10]))
- **Tarjeta NO ATENCIÓN OPORTUNA**: Campos: NO ATENCIÓN OPORTUNA (SUM(Encuestas[NO_ATENCION_OPORTUNA10]))
- **Tarjeta NO RECOMIENDA**: Campos: NO RECOMIENDA (SUM(Encuestas[NO_RECOM_10]))
- **Segmentaciones**: Filtran la página por Encuestas[fechaRegistro].
- **Botones de navegación**: «PORCENTAJES» lleva a URGENCIAS y un botón lleva a ENCUESTA ANTIGUA.

## Reglas de negocio
- **Filtro de página**: Encuestas[oidtipoencuesta] = 10.
- **Filtro de página (2)**: Encuestas[estado] = 4.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
