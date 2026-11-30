---
tablero: TABLERO ENCUESTAS
pagina: CANTIDADES GLOBAL
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [Encuestas]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectione53e155053003b15904a
---

# CANTIDADES GLOBAL

## Propósito
Muestra los visuales Tabla DESCRIPCIÓN, Tarjeta ENCUESTAS CONTESTADAS, Tarjeta SATISFACCION: BUENA, Tarjeta INFORMADOS PQRS, Tarjeta INFORMADOS DERECHOS Y DEBERES, Tarjeta SI TRATO DIGNO, Tarjeta SATISFACCION: REGULAR, Tarjeta NO INFORMADOS DERECHOS Y DEBERES y 11 visuales más. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde ENCUESTA ANTIGUA y GLOBAL.

## Fuentes de datos
- **Encuestas**: Origen: consulta SQL sobre planillausuario.dbo.Ec_Urgencias, planillausuario.dbo.Preguntas, planillausuario.dbo.Parametros, planillausuario.dbo.Ws_DetalleEnvioSMS, dgempres10.dbo.genareser en la base DWSES (Import). Condiciones SQL: A.fechaRegistro is not null.

## Indicadores
- **CANTIDAD ENCUESTAS**: Calcula el conteo de valores de la columna oidpreguntas de Encuestas. Unidad: cantidad (conteo). Cálculo: COUNT(Encuestas[oidpreguntas]).
- **ENCUESTAS CONTESTADAS**: Muestra la medida [MAXIMA_11]. Suma, para cada una de las 8 preguntas de la encuesta 11, las respuestas de un sentido y del otro (PREG_… más NO_…/DIFICULTADES_11 de la misma pregunta) y devuelve la mayor de esas 8 sumas. Unidad: número entero. Cálculo: Encuestas[MAXIMA_11]; medida: VAR Suma1 = SUM(Encuestas[PREG_SATIS_11]) + SUM(Encuestas[NO_SATIS_11]) VAR Suma2 = SUM(Encuestas[PREG_2_11]) + SUM(Encuestas[NO_INF_PQR_11]) VAR Suma3 = SUM(Encuestas[PREG_3_11]) + SUM(Encuestas[NO_….
- **SATISFACCION: BUENA**: Calcula la suma de la columna PREG_SATIS_11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_SATIS_11]).
- **INFORMADOS PQRS**: Calcula la suma de la columna PREG_2_11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_2_11]).
- **INFORMADOS DERECHOS Y DEBERES**: Calcula la suma de la columna PREG_3_11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_3_11]).
- **SI TRATO DIGNO**: Calcula la suma de la columna PREG_4_11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_4_11]).
- **SATISFACCION: REGULAR**: Calcula la suma de la columna REGULAR_SATIS_11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[REGULAR_SATIS_11]).
- **NO INFORMADOS DERECHOS Y DEBERES**: Calcula la suma de la columna NO_INF_DYD_11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[NO_INF_DYD_11]).
- **NO TRATO DIGNO**: Calcula la suma de la columna NO_TRDIG_11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[NO_TRDIG_11]).
- **NO INFORMADOS PQRS**: Calcula la suma de la columna NO_INF_PQR_11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[NO_INF_PQR_11]).
- **SATISFACCION: MALA**: Calcula la suma de la columna MALA_SATIS_11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[MALA_SATIS_11]).
- **SIN DIFICULTADES EN LA PRESTACIÓN DEL SERVICIO**: Calcula la suma de la columna PREG_5_11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_5_11]).
- **SI ATENCIÓN OPORTUNA**: Calcula la suma de la columna PREG_ATENCION_OPORTUNA11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_ATENCION_OPORTUNA11]).
- **RESUELVE NECESIDAD**: Calcula la suma de la columna PREG_RESOLUCION11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_RESOLUCION11]).
- **SI RECOMIENDA**: Calcula la suma de la columna PREG_RECOM_11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[PREG_RECOM_11]).
- **DIFICULTADES EN PRESTACIÓN DEL SERVICIO**: Calcula la suma de la columna DIFICULTADES_11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[DIFICULTADES_11]).
- **NO ATENCIÓN OPORTUNA**: Calcula la suma de la columna NO_ATENCION_OPORTUNA11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[NO_ATENCION_OPORTUNA11]).
- **NO RESUELVE NECESIDAD**: Calcula la suma de la columna NO_RESOLUCION11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[NO_RESOLUCION11]).
- **NO RECOMIENDA**: Calcula la suma de la columna NO_RECOM_11 de Encuestas. Unidad: por confirmar. Cálculo: SUM(Encuestas[NO_RECOM_11]).

## Visuales
- **Tabla DESCRIPCIÓN**: Campos: DESCRIPCIÓN (Encuestas[DESCRIPCION]), CANTIDAD ENCUESTAS (COUNT(Encuestas[oidpreguntas])). Filtros: Encuestas[RESPUESTA] no está vacío.
- **Tarjeta ENCUESTAS CONTESTADAS**: Campos: ENCUESTAS CONTESTADAS (Encuestas[MAXIMA_11])
- **Tarjeta SATISFACCION: BUENA**: Campos: SATISFACCION: BUENA (SUM(Encuestas[PREG_SATIS_11]))
- **Tarjeta INFORMADOS PQRS**: Campos: INFORMADOS PQRS (SUM(Encuestas[PREG_2_11]))
- **Tarjeta INFORMADOS DERECHOS Y DEBERES**: Campos: INFORMADOS DERECHOS Y DEBERES (SUM(Encuestas[PREG_3_11]))
- **Tarjeta SI TRATO DIGNO**: Campos: SI TRATO DIGNO (SUM(Encuestas[PREG_4_11]))
- **Tarjeta SATISFACCION: REGULAR**: Campos: SATISFACCION: REGULAR (SUM(Encuestas[REGULAR_SATIS_11]))
- **Tarjeta NO INFORMADOS DERECHOS Y DEBERES**: Campos: NO INFORMADOS DERECHOS Y DEBERES (SUM(Encuestas[NO_INF_DYD_11]))
- **Tarjeta NO TRATO DIGNO**: Campos: NO TRATO DIGNO (SUM(Encuestas[NO_TRDIG_11]))
- **Tarjeta NO INFORMADOS PQRS**: Campos: NO INFORMADOS PQRS (SUM(Encuestas[NO_INF_PQR_11]))
- **Tarjeta SATISFACCION: MALA**: Campos: SATISFACCION: MALA (SUM(Encuestas[MALA_SATIS_11]))
- **Tarjeta SIN DIFICULTADES EN LA PRESTACIÓN DEL SERVICIO**: Campos: SIN DIFICULTADES EN LA PRESTACIÓN DEL SERVICIO (SUM(Encuestas[PREG_5_11]))
- **Tarjeta SI ATENCIÓN OPORTUNA**: Campos: SI ATENCIÓN OPORTUNA (SUM(Encuestas[PREG_ATENCION_OPORTUNA11]))
- **Tarjeta RESUELVE NECESIDAD**: Campos: RESUELVE NECESIDAD (SUM(Encuestas[PREG_RESOLUCION11]))
- **Tarjeta SI RECOMIENDA**: Campos: SI RECOMIENDA (SUM(Encuestas[PREG_RECOM_11]))
- **Tarjeta DIFICULTADES EN PRESTACIÓN DEL SERVICIO**: Campos: DIFICULTADES EN PRESTACIÓN DEL SERVICIO (SUM(Encuestas[DIFICULTADES_11]))
- **Tarjeta NO ATENCIÓN OPORTUNA**: Campos: NO ATENCIÓN OPORTUNA (SUM(Encuestas[NO_ATENCION_OPORTUNA11]))
- **Tarjeta NO RESUELVE NECESIDAD**: Campos: NO RESUELVE NECESIDAD (SUM(Encuestas[NO_RESOLUCION11]))
- **Tarjeta NO RECOMIENDA**: Campos: NO RECOMIENDA (SUM(Encuestas[NO_RECOM_11]))
- **Segmentaciones**: Filtran la página por Encuestas[fechaAtencion], Encuestas[SERVICIO_HOMOLOGADO] y Encuestas[SERVICIO].
- **Botones de navegación**: Un botón lleva a ENCUESTA ANTIGUA y «PORCENTAJES» lleva a GLOBAL.

## Reglas de negocio
- **Filtro de página**: Encuestas[oidtipoencuesta] = 11.
- **Filtro de página (2)**: Enviadas[Estado] = 4.
- **Filtro de página (3)**: Encuestas[SERVICIO_HOMOLOGADO] no en ('CONSULTA HOSPITALIZADO ENTIDAD', 'RECUPERACIÓN CIRUGIA GENERAL')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
