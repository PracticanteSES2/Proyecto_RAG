---
tablero: TABLERO MEDIDAS DE CONCILIACION
pagina: GESTIONES
nombre_funcional: Gestiones EFR: casos, respuesta, días de respuesta y pendientes
bloque: Histórico
tablas: [Calendario, GESTIONES_EFR]
actualizado: 2026-11-30
version: 2
id_pagina: ab5d5c1c0c45cb6745d8
---

# GESTIONES

## Propósito
Muestra el total de solicitudes EFR del año, las respondidas y sin respuesta, el porcentaje de respuesta, el promedio de días de respuesta, el reparto EFRI/colaborador del total y de los pendientes, y la tabla de casos con solicitante, quien recibe, tipo de necesidad, fechas y días sin respuesta. Se filtra por tipo de necesidad, año y mes. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **Calendario**: Tabla calculada con DAX: CALENDAR(DATE(2025,1,1), TODAY()).
- **GESTIONES_EFR**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: h.SsOid = a.Oid; h2.SsOid = a.Oid; NULLIF(LTRIM(RTRIM(h2.HssObservaciones)), '') IS NOT NULL; ….

## Indicadores
- **TOTAL CASOS**: Conteo de GESTIONES_EFR[Oid]. Unidad: conteo. Cálculo: COUNT(GESTIONES_EFR[Oid]).
- **SIN RESPUESTA**: Medida [CASOS_SIN_RESPUESTA]: número de filas de GESTIONES_EFR con FECHA_FIN vacía. Unidad: conteo de solicitudes. Cálculo: GESTIONES_EFR[CASOS_SIN_RESPUESTA]; medida: CALCULATE( COUNTROWS('GESTIONES_EFR'), ISBLANK('GESTIONES_EFR'[FECHA_FIN]) ).
- **CASOS RESPONDIDOS**: Medida [CASOS_RESPONDIDOS]: calcula el número de filas de GESTIONES_EFR menos la medida CASOS_SIN_RESPUESTA. Unidad: conteo de solicitudes. Cálculo: GESTIONES_EFR[CASOS_RESPONDIDOS]; medida: COUNTROWS('GESTIONES_EFR') - [CASOS_SIN_RESPUESTA].
- **PROMEDIO DIAS RESPUESTA**: Medida [PROMEDIO_TIEMPO_RESPUESTA]: promedio de los días entre FECHA_INICIO y FECHA_FIN de las solicitudes con FECHA_FIN. Unidad: días. Cálculo: GESTIONES_EFR[PROMEDIO_TIEMPO_RESPUESTA]; medida: AVERAGEX( FILTER( 'GESTIONES_EFR', NOT ISBLANK('GESTIONES_EFR'[FECHA_FIN]) ), DATEDIFF( 'GESTIONES_EFR'[FECHA_INICIO], 'GESTIONES_EFR'[FECHA_FIN], DAY ) ).
- **% RESPUESTA**: Medida [%_CASOS_RESPONDIDOS]: calcula la división de la medida CASOS_RESPONDIDOS entre el número de filas de GESTIONES_EFR (0 si el divisor es cero o vacío). Unidad: porcentaje. Cálculo: GESTIONES_EFR[%_CASOS_RESPONDIDOS]; medida: DIVIDE( [CASOS_RESPONDIDOS], COUNTROWS('GESTIONES_EFR'), 0 ).
- **EFRI**: Medida [SIN_RESPUESTA_EFRI]: número de solicitudes sin FECHA_FIN registradas por el usuario UsuRegOid = 4477. Unidad: conteo de solicitudes. Cálculo: GESTIONES_EFR[SIN_RESPUESTA_EFRI]; medida: CALCULATE( COUNTROWS('GESTIONES_EFR'), ISBLANK('GESTIONES_EFR'[FECHA_FIN]), 'GESTIONES_EFR'[UsuRegOid] = 4477 ).
- **COLABORADOR**: Medida [SIN_RESPUESTA_COLABORADOR]: número de solicitudes sin FECHA_FIN registradas por un usuario distinto de UsuRegOid = 4477. Unidad: conteo de solicitudes. Cálculo: GESTIONES_EFR[SIN_RESPUESTA_COLABORADOR]; medida: CALCULATE( COUNTROWS('GESTIONES_EFR'), ISBLANK('GESTIONES_EFR'[FECHA_FIN]), 'GESTIONES_EFR'[UsuRegOid] <> 4477 ).
- **EFRI (2)**: Medida [TOTAL_EFRI]: número de solicitudes registradas por el usuario UsuRegOid = 4477 con NecesidadOid = 121. Unidad: conteo de solicitudes. Cálculo: GESTIONES_EFR[TOTAL_EFRI]; medida: CALCULATE( COUNTROWS('GESTIONES_EFR'), 'GESTIONES_EFR'[UsuRegOid] = 4477, 'GESTIONES_EFR'[NecesidadOid] = 121 ).
- **COLABORADOR (2)**: Medida [TOTAL_COLABORADOR]: número total de solicitudes menos las de UsuRegOid = 4477 con NecesidadOid = 121. Unidad: conteo de solicitudes. Cálculo: GESTIONES_EFR[TOTAL_COLABORADOR]; medida: COUNTROWS('GESTIONES_EFR') - CALCULATE( COUNTROWS('GESTIONES_EFR'), 'GESTIONES_EFR'[UsuRegOid] = 4477, 'GESTIONES_EFR'[NecesidadOid] = 121 ).
- **OID**: Suma de GESTIONES_EFR[Oid]; en la tabla, una fila por solicitud, equivale al identificador de la solicitud. Unidad: identificador (no es una cantidad). Cálculo: SUM(GESTIONES_EFR[Oid]).
- **USUARIO SOLICITANTE**: Medida [USUARIO_COMPLETO]: texto con el nombre de quien registra y el de quien solicita separados por « / » cuando ambos existen y son distintos; si no, el que exista. Unidad: texto (no numérica). Cálculo: GESTIONES_EFR[USUARIO_COMPLETO]; medida: VAR reg = SELECTEDVALUE('GESTIONES_EFR'[NOMBRE_REGISTRA]) VAR soli = SELECTEDVALUE('GESTIONES_EFR'[NOMBRE_SOLICITA]) VAR resultado = SWITCH( TRUE(), NOT ISBLANK(reg) && NOT ISBLANK(soli) && reg <> so….
- **DIAS SIN RESPUESTA**: Medida [TIEMPO_MAX_SIN_RESPUESTA]: máximo de días entre FECHA_INICIO y hoy entre las solicitudes sin FECHA_FIN. Unidad: días. Cálculo: GESTIONES_EFR[TIEMPO_MAX_SIN_RESPUESTA]; medida: MAXX( FILTER( 'GESTIONES_EFR', ISBLANK('GESTIONES_EFR'[FECHA_FIN]) ), DATEDIFF( 'GESTIONES_EFR'[FECHA_INICIO], TODAY(), DAY ) ).

## Visuales
- **Tarjeta TOTAL CASOS**: Campos: TOTAL CASOS (COUNT(GESTIONES_EFR[Oid]))
- **Tarjeta SIN RESPUESTA**: Campos: SIN RESPUESTA (GESTIONES_EFR[CASOS_SIN_RESPUESTA])
- **Tarjeta CASOS RESPONDIDOS**: Campos: CASOS RESPONDIDOS (GESTIONES_EFR[CASOS_RESPONDIDOS])
- **Tarjeta PROMEDIO DIAS RESPUESTA**: Campos: PROMEDIO DIAS RESPUESTA (GESTIONES_EFR[PROMEDIO_TIEMPO_RESPUESTA])
- **Tarjeta % RESPUESTA**: Campos: % RESPUESTA (GESTIONES_EFR[%_CASOS_RESPONDIDOS])
- **Gráfico de anillos CASOS SIN RESPUESTA**: Campos: EFRI (GESTIONES_EFR[SIN_RESPUESTA_EFRI]), COLABORADOR (GESTIONES_EFR[SIN_RESPUESTA_COLABORADOR])
- **Gráfico de anillos TOTAL CASOS**: Campos: EFRI (GESTIONES_EFR[TOTAL_EFRI]), COLABORADOR (GESTIONES_EFR[TOTAL_COLABORADOR])
- **Tabla OID**: Campos: OID (SUM(GESTIONES_EFR[Oid])), USUARIO SOLICITANTE (GESTIONES_EFR[USUARIO_COMPLETO]), USUARIO QUIEN RECIBE (GESTIONES_EFR[NOMBRE_SEGUIMIENTO]), TIPO DE NECESIDAD (GESTIONES_EFR[TIPO_NECESIDAD_LIMPIO]), FECHA INICIO (GESTIONES_EFR[FECHA_INICIO]), ULTIMA FECHA TRAMITE (GESTIONES_EFR[FECHA_TRAMITE]), DIAS SIN RESPUESTA (GESTIONES_EFR[TIEMPO_MAX_SIN_RESPUESTA]), OBSERVACIÓN TRAMITE (GESTIONES_EFR[OBSERVACION_TRAMITE]). Filtros: GESTIONES_EFR[ESTADO_RESPUESTA] = 'SIN RESPUESTA'.
- **Segmentaciones**: Filtran la página por GESTIONES_EFR[TIPO_NECESIDAD_LIMPIO], Calendario[Date] (Año) y Calendario[Date] (Mes)
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO MEDIDAS DE CONCILIACION»).
