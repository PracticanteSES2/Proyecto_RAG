---
tablero: TABLERO ENCUESTAS
pagina: ENCUESTA ANTIGUA
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [Encuestas, Enviadas]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection610a6d7ce384e03ad477
---

# ENCUESTA ANTIGUA

## Propósito
Muestra los visuales Cuadro de texto Encuesta De Satisfacción, Tarjeta Enviadas, Tarjeta Contestadas, Medidor %Contestadas, Cuadro de texto Triage y Urgencias, Tarjeta Enviadas (2), Tarjeta Contestadas (2), Medidor %Contestadas (2). Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde TRIAGE, URGENCIAS, CANTIDADES URGENCIAS, GLOBAL y CANTIDADES GLOBAL.

## Fuentes de datos
- **Encuestas**: Origen: consulta SQL sobre planillausuario.dbo.Ec_Urgencias, planillausuario.dbo.Preguntas, planillausuario.dbo.Parametros, planillausuario.dbo.Ws_DetalleEnvioSMS, dgempres10.dbo.genareser en la base DWSES (Import). Condiciones SQL: A.fechaRegistro is not null.
- **Enviadas**: Origen: consulta SQL sobre planillausuario.dbo.Ws_EnvioSMS, planillausuario.dbo.Ws_DetalleEnvioSMS en la base DWSES (Import).

## Indicadores
- **Enviadas**: Calcula el conteo de valores de la columna Oid de Enviadas. Unidad: cantidad (conteo). Cálculo: COUNT(Enviadas[Oid]).
- **%Contestadas**: Muestra la medida [%respuestaglobal]. Calcula la división de la suma de la columna Respondidas_Global de Enviadas entre el conteo de valores de la columna Oid de Enviadas. Unidad: porcentaje (formato 0.00 %). Cálculo: Enviadas[%respuestaglobal]; medida: SUM(Enviadas[Respondidas_Global])/COUNT(Enviadas[Oid]).

## Visuales
- **Cuadro de texto Encuesta De Satisfacción**: Texto: «Encuesta De Satisfacción»
- **Tarjeta Enviadas**: Campos: Enviadas (COUNT(Enviadas[Oid])). Filtros: Enviadas[oidwstipoplantilla] = 9.
- **Tarjeta Contestadas**: Campos: Contestadas (COUNT(Enviadas[Oid])). Filtros: Enviadas[Estado] = 4; Enviadas[oidwstipoplantilla] = 9; Encuestas[SERVICIO_HOMOLOGADO] no en ('CONSULTA HOSPITALIZADO ENTIDAD', 'RECUPERACIÓN CIRUGIA GENERAL')
- **Medidor %Contestadas**: Campos: %Contestadas (Enviadas[%respuestaglobal]). Filtros: Enviadas[oidwstipoplantilla] = 9.
- **Cuadro de texto Triage y Urgencias**: Texto: «Triage y Urgencias»
- **Tarjeta Enviadas (2)**: Campos: Enviadas (COUNT(Enviadas[Oid])). Filtros: Enviadas[oidwstipoplantilla] = 7.
- **Tarjeta Contestadas (2)**: Campos: Contestadas (COUNT(Enviadas[Oid])). Filtros: Enviadas[Estado] = 4; Enviadas[oidwstipoplantilla] = 7.
- **Medidor %Contestadas (2)**: Campos: %Contestadas (Enviadas[%respuestaglobal]). Filtros: Enviadas[oidwstipoplantilla] = 7.
- **Segmentaciones**: Filtran la página por Enviadas[FechaAtencion] y Enviadas[FechaRegistro].
- **Botones de navegación**: Un botón lleva a NPS GENERAL , «PORCENTAJES» lleva a GLOBAL, «CANTIDADES» lleva a CANTIDADES GLOBAL, «TRIAGE» lleva a TRIAGE, «PORCENTAJES URGENCIAS» lleva a URGENCIAS y «CANTIDADES URGENCIAS» lleva a CANTIDADES URGENCIAS.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
