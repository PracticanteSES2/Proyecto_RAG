---
tablero: TABLERO ENCUESTAS
pagina: URGENCIAS
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [Encuestas]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection34ed210a358b341d675b
---

# URGENCIAS

## Propósito
Muestra los visuales Tabla DESCRIPCIÓN, Tarjeta ENCUESTAS CONTESTADAS, Medidor MEDICAMENTOS ENTREGADOS, Medidor SALUD MEJORA, Medidor %SATISFACCION, Medidor SE LE INFORMA DE MECANISMOS PARA INSTAURAR PQRS, Medidor TRATO DIGNO Y RESPETUOSO, Medidor DIFICULTADES EN LA PRESTACIÓN DEL SERVICIO y 2 visuales más. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde ENCUESTA ANTIGUA y CANTIDADES URGENCIAS.

## Fuentes de datos
- **Encuestas**: Origen: consulta SQL sobre planillausuario.dbo.Ec_Urgencias, planillausuario.dbo.Preguntas, planillausuario.dbo.Parametros, planillausuario.dbo.Ws_DetalleEnvioSMS, dgempres10.dbo.genareser en la base DWSES (Import). Condiciones SQL: A.fechaRegistro is not null.

## Indicadores
- **CANTIDAD ENCUESTAS**: Calcula el conteo de valores de la columna oidpreguntas de Encuestas. Unidad: cantidad (conteo). Cálculo: COUNT(Encuestas[oidpreguntas]).
- **ENCUESTAS CONTESTADAS**: Muestra la medida [MAXIMA_10]. Suma, para cada una de las 8 preguntas de la encuesta 10, las respuestas de un sentido y del otro (PREG_… más NO_…/SI_… de la misma pregunta) y devuelve la mayor de esas 8 sumas. Unidad: número entero. Cálculo: Encuestas[MAXIMA_10]; medida: VAR Suma1 = SUM(Encuestas[PREG_1_10]) + SUM(Encuestas[NO_PREG_1_10]) VAR Suma2 = SUM(Encuestas[PREG_2_10]) + SUM(Encuestas[NO_PREG_2_10]) VAR Suma3 = SUM(Encuestas[PREG_SATIS_10]) + SUM(Encuestas[NO_….
- **MEDICAMENTOS ENTREGADOS**: Muestra la medida [%CUMPLIMIENTO_1_10]. Calcula la división de la suma de la columna PREG_1_10 de Encuestas entre la suma de la columna CANTIDAD_1_10 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_1_10]; medida: SUM(Encuestas[PREG_1_10])/SUM(Encuestas[CANTIDAD_1_10]).
- **SALUD MEJORA**: Muestra la medida [%CUMPLIMIENTO_2_10]. Calcula la división de la suma de la columna PREG_2_10 de Encuestas entre la suma de la columna CANTIDAD_2_10 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_2_10]; medida: SUM(Encuestas[PREG_2_10])/SUM(Encuestas[CANTIDAD_2_10]).
- **%SATISFACCION**: Muestra la medida [%SATISFACCION10]. Calcula la división de la suma de la columna PREG_SATIS_10 de Encuestas entre la suma de la columna CANTIDAD_3_10 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%SATISFACCION10]; medida: SUM(Encuestas[PREG_SATIS_10])/SUM(Encuestas[CANTIDAD_3_10]).
- **SE LE INFORMA DE MECANISMOS PARA INSTAURAR PQRS**: Muestra la medida [%CUMPLIMIENTO_4_10]. Calcula la división de la suma de la columna PREG_4_10 de Encuestas entre la suma de la columna CANTIDAD_4_10 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_4_10]; medida: SUM(Encuestas[PREG_4_10])/SUM(Encuestas[CANTIDAD_4_10]).
- **TRATO DIGNO Y RESPETUOSO**: Muestra la medida [%CUMPLIMIENTO_5_10]. Calcula la división de la suma de la columna PREG_5_10 de Encuestas entre la suma de la columna CANTIDAD_5_10 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_5_10]; medida: SUM(Encuestas[PREG_5_10])/SUM(Encuestas[CANTIDAD_5_10]).
- **DIFICULTADES EN LA PRESTACIÓN DEL SERVICIO**: Muestra la medida [%CUMPLIMIENTO_6_10]. Calcula 1 menos la división de la suma de la columna PREG_6_10 de Encuestas entre la suma de la columna CANTIDAD_6_10 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_6_10]; medida: 1-(SUM(Encuestas[PREG_6_10])/SUM(Encuestas[CANTIDAD_6_10])).
- **ATENCIÓN OPORTUNA**: Muestra la medida [%CUMPLIMIENTO_7_10]. Calcula la división de la suma de la columna PREG_ATENCION_OPORTUNA10 de Encuestas entre la suma de la columna CANTIDAD_7_10 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%CUMPLIMIENTO_7_10]; medida: (SUM(Encuestas[PREG_ATENCION_OPORTUNA10])/SUM(Encuestas[CANTIDAD_7_10])).
- **RECOMENDARÍA NUESTROS SERVICIOS**: Muestra la medida [%RECOMENDACION10]. Calcula la división de la suma de la columna PREG_RECOM_10 de Encuestas entre la suma de la columna CANTIDAD_8_10 de Encuestas. Unidad: porcentaje (formato 0.00 %). Cálculo: Encuestas[%RECOMENDACION10]; medida: (SUM(Encuestas[PREG_RECOM_10])/SUM(Encuestas[CANTIDAD_8_10])).

## Visuales
- **Tabla DESCRIPCIÓN**: Campos: DESCRIPCIÓN (Encuestas[DESCRIPCION]), CANTIDAD ENCUESTAS (COUNT(Encuestas[oidpreguntas])). Filtros: Encuestas[RESPUESTA] no está vacío; Encuestas[OID_PREGUNTA] en (223, 224, 225, 226, 227, 228, 229, 230)
- **Tarjeta ENCUESTAS CONTESTADAS**: Campos: ENCUESTAS CONTESTADAS (Encuestas[MAXIMA_10])
- **Medidor MEDICAMENTOS ENTREGADOS**: Campos: MEDICAMENTOS ENTREGADOS (Encuestas[%CUMPLIMIENTO_1_10])
- **Medidor SALUD MEJORA**: Campos: SALUD MEJORA (Encuestas[%CUMPLIMIENTO_2_10])
- **Medidor %SATISFACCION**: Campos: %SATISFACCION (Encuestas[%SATISFACCION10])
- **Medidor SE LE INFORMA DE MECANISMOS PARA INSTAURAR PQRS**: Campos: SE LE INFORMA DE MECANISMOS PARA INSTAURAR PQRS (Encuestas[%CUMPLIMIENTO_4_10])
- **Medidor TRATO DIGNO Y RESPETUOSO**: Campos: TRATO DIGNO Y RESPETUOSO (Encuestas[%CUMPLIMIENTO_5_10])
- **Medidor DIFICULTADES EN LA PRESTACIÓN DEL SERVICIO**: Campos: DIFICULTADES EN LA PRESTACIÓN DEL SERVICIO (Encuestas[%CUMPLIMIENTO_6_10])
- **Medidor ATENCIÓN OPORTUNA**: Campos: ATENCIÓN OPORTUNA (Encuestas[%CUMPLIMIENTO_7_10])
- **Medidor RECOMENDARÍA NUESTROS SERVICIOS**: Campos: RECOMENDARÍA NUESTROS SERVICIOS (Encuestas[%RECOMENDACION10])
- **Segmentaciones**: Filtran la página por Encuestas[fechaRegistro].
- **Botones de navegación**: Un botón lleva a ENCUESTA ANTIGUA y «CANTIDADES» lleva a CANTIDADES URGENCIAS.

## Reglas de negocio
- **Filtro de página**: Encuestas[oidtipoencuesta] = 10.
- **Filtro de página (2)**: Enviadas[Estado] = 4.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
