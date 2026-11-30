---
tablero: TABLERO ENCUESTAS
pagina: GLOBAL
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [Encuestas]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection8c0c34c77e7bc9ed018d
---

# GLOBAL

## Propósito
Muestra los visuales Tabla DESCRIPCIÓN, Tarjeta ENCUESTAS CONTESTADAS, Medidor %SATISFACCION, Medidor SE LE INFORMA DE MECANISMOS PARA INSTAURAR PQRS, Medidor SE LE INFORMA SOBRE DERECHOS Y DEBERES COMO USUARIO, Medidor TRATO DIGNO Y RESPETUOSO, Medidor DIFICULTADES EN LA PRESTACIÓN DEL SERVICIO, Medidor ATENCIÓN OPORTUNA y 2 visuales más. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO, ENCUESTAS, ENCUESTA ANTIGUA y CANTIDADES GLOBAL.

## Fuentes de datos
- **Encuestas**: Origen: consulta SQL sobre planillausuario.dbo.Ec_Urgencias, planillausuario.dbo.Preguntas, planillausuario.dbo.Parametros, planillausuario.dbo.Ws_DetalleEnvioSMS, dgempres10.dbo.genareser en la base DWSES (Import). Condiciones SQL: A.fechaRegistro is not null.

## Indicadores
- **CANTIDAD ENCUESTAS**: Calcula el conteo de valores de la columna oidpreguntas de Encuestas. Unidad: cantidad (conteo). Cálculo: COUNT(Encuestas[oidpreguntas]).
- **ENCUESTAS CONTESTADAS**: Muestra la medida [MAXIMA_11]. Suma, para cada una de las 8 preguntas de la encuesta 11, las respuestas de un sentido y del otro (PREG_… más NO_…/DIFICULTADES_11 de la misma pregunta) y devuelve la mayor de esas 8 sumas. Unidad: número entero. Cálculo: Encuestas[MAXIMA_11]; medida: VAR Suma1 = SUM(Encuestas[PREG_SATIS_11]) + SUM(Encuestas[NO_SATIS_11]) VAR Suma2 = SUM(Encuestas[PREG_2_11]) + SUM(Encuestas[NO_INF_PQR_11]) VAR Suma3 = SUM(Encuestas[PREG_3_11]) + SUM(Encuestas[NO_….
- **%SATISFACCION**: Muestra la medida [%SATISFACCION11]. Calcula la división de la suma de la columna PREG_SATIS_11 de Encuestas entre la suma de la columna CANTIDAD_1_11 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%SATISFACCION11]; medida: SUM(Encuestas[PREG_SATIS_11])/SUM(Encuestas[CANTIDAD_1_11]).
- **SE LE INFORMA DE MECANISMOS PARA INSTAURAR PQRS**: Muestra la medida [%CUMPLIMIENTO_2_11]. Calcula la división de la suma de la columna PREG_2_11 de Encuestas entre la suma de la columna CANTIDAD_2_11 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_2_11]; medida: SUM(Encuestas[PREG_2_11])/SUM(Encuestas[CANTIDAD_2_11]).
- **SE LE INFORMA SOBRE DERECHOS Y DEBERES COMO USUARIO**: Muestra la medida [%CUMPLIMIENTO_3_11]. Calcula la división de la suma de la columna PREG_3_11 de Encuestas entre la suma de la columna CANTIDAD_3_11 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_3_11]; medida: (SUM(Encuestas[PREG_3_11])/SUM(Encuestas[CANTIDAD_3_11])).
- **TRATO DIGNO Y RESPETUOSO**: Muestra la medida [%CUMPLIMIENTO_4_11]. Calcula la división de la suma de la columna PREG_4_11 de Encuestas entre la suma de la columna CANTIDAD_4_11 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_4_11]; medida: SUM(Encuestas[PREG_4_11])/SUM(Encuestas[CANTIDAD_4_11]).
- **DIFICULTADES EN LA PRESTACIÓN DEL SERVICIO**: Muestra la medida [%CUMPLIMIENTO_5_11]. Calcula 1 menos la división de la suma de la columna PREG_5_11 de Encuestas entre la suma de la columna CANTIDAD_5_11 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_5_11]; medida: 1-(SUM(Encuestas[PREG_5_11])/SUM(Encuestas[CANTIDAD_5_11])).
- **ATENCIÓN OPORTUNA**: Muestra la medida [%CUMPLIMIENTO_6_11]. Calcula la división de la suma de la columna PREG_ATENCION_OPORTUNA11 de Encuestas entre la suma de la columna CANTIDAD_6_11 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_6_11]; medida: (SUM(Encuestas[PREG_ATENCION_OPORTUNA11])/SUM(Encuestas[CANTIDAD_6_11])).
- **NECESIDAD MÉDICA RESUELTA**: Muestra la medida [%CUMPLIMIENTO_7_11]. Calcula la división de la suma de la columna PREG_RESOLUCION11 de Encuestas entre la suma de la columna CANTIDAD_7_11 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_7_11]; medida: (SUM(Encuestas[PREG_RESOLUCION11])/SUM(Encuestas[CANTIDAD_7_11])).
- **RECOMENDARÍA NUESTROS SERVICIOS**: Muestra la medida [%CUMPLIMIENTO_8_11]. Calcula la división de la suma de la columna PREG_RECOM_11 de Encuestas entre la suma de la columna CANTIDAD_8_11 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_8_11]; medida: (SUM(Encuestas[PREG_RECOM_11])/SUM(Encuestas[CANTIDAD_8_11])).

## Visuales
- **Tabla DESCRIPCIÓN**: Campos: DESCRIPCIÓN (Encuestas[DESCRIPCION]), CANTIDAD ENCUESTAS (COUNT(Encuestas[oidpreguntas])). Filtros: Encuestas[RESPUESTA] no está vacío.
- **Tarjeta ENCUESTAS CONTESTADAS**: Campos: ENCUESTAS CONTESTADAS (Encuestas[MAXIMA_11])
- **Medidor %SATISFACCION**: Campos: %SATISFACCION (Encuestas[%SATISFACCION11])
- **Medidor SE LE INFORMA DE MECANISMOS PARA INSTAURAR PQRS**: Campos: SE LE INFORMA DE MECANISMOS PARA INSTAURAR PQRS (Encuestas[%CUMPLIMIENTO_2_11])
- **Medidor SE LE INFORMA SOBRE DERECHOS Y DEBERES COMO USUARIO**: Campos: SE LE INFORMA SOBRE DERECHOS Y DEBERES COMO USUARIO (Encuestas[%CUMPLIMIENTO_3_11])
- **Medidor TRATO DIGNO Y RESPETUOSO**: Campos: TRATO DIGNO Y RESPETUOSO (Encuestas[%CUMPLIMIENTO_4_11])
- **Medidor DIFICULTADES EN LA PRESTACIÓN DEL SERVICIO**: Campos: DIFICULTADES EN LA PRESTACIÓN DEL SERVICIO (Encuestas[%CUMPLIMIENTO_5_11])
- **Medidor ATENCIÓN OPORTUNA**: Campos: ATENCIÓN OPORTUNA (Encuestas[%CUMPLIMIENTO_6_11])
- **Medidor NECESIDAD MÉDICA RESUELTA**: Campos: NECESIDAD MÉDICA RESUELTA (Encuestas[%CUMPLIMIENTO_7_11])
- **Medidor RECOMENDARÍA NUESTROS SERVICIOS**: Campos: RECOMENDARÍA NUESTROS SERVICIOS (Encuestas[%CUMPLIMIENTO_8_11])
- **Segmentaciones**: Filtran la página por Encuestas[fechaAtencion], Encuestas[SERVICIO_HOMOLOGADO] y Encuestas[SERVICIO].
- **Botones de navegación**: Un botón lleva a ENCUESTA ANTIGUA y «CANTIDADES» lleva a CANTIDADES GLOBAL.

## Reglas de negocio
- **Filtro de página**: Encuestas[oidtipoencuesta] = 11.
- **Filtro de página (2)**: Enviadas[Estado] = 4.
- **Filtro de página (3)**: Encuestas[SERVICIO_HOMOLOGADO] no en ('CONSULTA HOSPITALIZADO ENTIDAD', 'RECUPERACIÓN CIRUGIA GENERAL')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
