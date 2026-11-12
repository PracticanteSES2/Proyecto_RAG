---
tablero: TABLERO MEDIDAS DE CONCILIACION
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [Calendario, DATOS_EFRI, GESTIONES_EFR]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO MEDIDAS DE CONCILIACION: qué es cada tabla, medida y columna clave del modelo «TABLERO MEDIDAS DE CONCILIACION», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **Calendario**: Tabla calculada con DAX en modo Import, con 1 columnas visibles: Date. Qué representa cada fila: por confirmar. Origen: tabla calculada con DAX `CALENDAR(DATE(2025,1,1), TODAY())` (Import). Granularidad: Por confirmar. Columnas principales: Date.
- **DATOS_EFRI**: Tabla del modelo en modo Import, con 12 columnas visibles: Oid, descripcion, respuestaEfectiva, respuestaInefectiva, fechaEjecucion, userId, tematica, chatId, calificacion, FECHA, caroid, GDPNOMBRE. Guarda las medidas %efectividad. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: calificacion, caroid, chatId, descripcion, FECHA, fechaEjecucion, GDPNOMBRE, Oid y 4 más.
- **GESTIONES_EFR**: Tabla del modelo en modo Import, con 20 columnas visibles: TipNecesidadOid, UsuRegOid, NecesidadOid, CsNombre, FECHA_FIN, ESTADO_RESPUESTA, ESTADO_TRAMITE, Oid, DESCRIPCION_ESTADO, ESTADO, FECHA_INICIO, FECHA_TRAMITE, DESCRIPCION_TRAMITE, OBSERVACION_TRAMITE, TIPO_NECESIDAD_LIMPIO, NOMBRE_REGISTRA, UsuSoliOid, NOMBRE_SOLICITA, UsuAsigOid, NOMBRE_SEGUIMIENTO. Columnas calculadas: ESTADO_RESPUESTA, TIPO_NECESIDAD_LIMPIO. Guarda las medidas CASOS_SIN_RESPUESTA, CASOS_RESPONDIDOS, TIEMPO_MAX_SIN_RESPUESTA, PROMEDIO_TIEMPO_RESPUESTA, SIN_RESPUESTA_EFRI, SIN_RESPUESTA_COLABORADOR, TOTAL_EFRI, TOTAL_COLABORADOR, %_CASOS_RESPONDIDOS, USUARIO_COMPLETO. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: CsNombre, DESCRIPCION_ESTADO, DESCRIPCION_TRAMITE, ESTADO, ESTADO_RESPUESTA, ESTADO_TRAMITE, FECHA_FIN, FECHA_INICIO y 12 más.

## Medidas
- **[%efectividad]**: Medida %efectividad. Calcula la división de la suma de la columna respuestaEfectiva de DATOS_EFRI entre el conteo de valores de la columna Oid de DATOS_EFRI. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: DATOS_EFRI. Cálculo: `SUM(DATOS_EFRI[respuestaEfectiva])/ COUNT(DATOS_EFRI[Oid])`. Se usa en: Por confirmar.
- **[%_CASOS_RESPONDIDOS]**: Medida %_CASOS_RESPONDIDOS. Calcula la división de la medida CASOS_RESPONDIDOS entre el número de filas de GESTIONES_EFR. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: GESTIONES_EFR. Cálculo: `DIVIDE( [CASOS_RESPONDIDOS], COUNTROWS('GESTIONES_EFR'), 0 )`. Se usa en: Por confirmar.
- **[CASOS_RESPONDIDOS]**: Medida CASOS_RESPONDIDOS. Calcula el número de filas de GESTIONES_EFR menos la medida CASOS_SIN_RESPUESTA. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: GESTIONES_EFR. Clase: auxiliar. Cálculo: `COUNTROWS('GESTIONES_EFR') - [CASOS_SIN_RESPUESTA]`. Se usa en: las medidas [%_CASOS_RESPONDIDOS].
- **[CASOS_SIN_RESPUESTA]**: Medida CASOS_SIN_RESPUESTA. Calcula el número de filas de GESTIONES_EFR, con los filtros de la fórmula. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: GESTIONES_EFR. Clase: auxiliar. Cálculo: `CALCULATE( COUNTROWS('GESTIONES_EFR'), ISBLANK('GESTIONES_EFR'[FECHA_FIN]) )`. Se usa en: las medidas [CASOS_RESPONDIDOS].
- **[PROMEDIO_TIEMPO_RESPUESTA]**: Medida PROMEDIO_TIEMPO_RESPUESTA. Cálculo compuesto con las funciones AVERAGEX, FILTER, ISBLANK y DATEDIFF sobre la tabla GESTIONES_EFR. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: GESTIONES_EFR. Cálculo: `AVERAGEX( FILTER( 'GESTIONES_EFR', NOT ISBLANK('GESTIONES_EFR'[FECHA_FIN]) ), DATEDIFF( 'GESTIONES_EFR'[FECHA_INICIO], 'GESTIONES_EFR'[FECHA_FIN], DAY ) )`. Se usa en: Por confirmar.
- **[SIN_RESPUESTA_COLABORADOR]**: Medida SIN_RESPUESTA_COLABORADOR. Calcula el número de filas de GESTIONES_EFR, con los filtros de la fórmula. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: GESTIONES_EFR. Cálculo: `CALCULATE( COUNTROWS('GESTIONES_EFR'), ISBLANK('GESTIONES_EFR'[FECHA_FIN]), 'GESTIONES_EFR'[UsuRegOid] <> 4477 )`. Se usa en: Por confirmar.
- **[SIN_RESPUESTA_EFRI]**: Medida SIN_RESPUESTA_EFRI. Calcula el número de filas de GESTIONES_EFR, con los filtros de la fórmula. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: GESTIONES_EFR. Cálculo: `CALCULATE( COUNTROWS('GESTIONES_EFR'), ISBLANK('GESTIONES_EFR'[FECHA_FIN]), 'GESTIONES_EFR'[UsuRegOid] = 4477 )`. Se usa en: Por confirmar.
- **[TIEMPO_MAX_SIN_RESPUESTA]**: Medida TIEMPO_MAX_SIN_RESPUESTA. Cálculo compuesto con las funciones MAXX, FILTER, ISBLANK, DATEDIFF y TODAY sobre la tabla GESTIONES_EFR. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: GESTIONES_EFR. Cálculo: `MAXX( FILTER( 'GESTIONES_EFR', ISBLANK('GESTIONES_EFR'[FECHA_FIN]) ), DATEDIFF( 'GESTIONES_EFR'[FECHA_INICIO], TODAY(), DAY ) )`. Se usa en: Por confirmar.
- **[TOTAL_COLABORADOR]**: Medida TOTAL_COLABORADOR. Calcula el número de filas de GESTIONES_EFR menos el número de filas de GESTIONES_EFR, con los filtros de la fórmula. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: GESTIONES_EFR. Cálculo: `COUNTROWS('GESTIONES_EFR') - CALCULATE( COUNTROWS('GESTIONES_EFR'), 'GESTIONES_EFR'[UsuRegOid] = 4477, 'GESTIONES_EFR'[NecesidadOid] = 121 )`. Se usa en: Por confirmar.
- **[TOTAL_EFRI]**: Medida TOTAL_EFRI. Calcula el número de filas de GESTIONES_EFR, con los filtros de la fórmula. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: GESTIONES_EFR. Cálculo: `CALCULATE( COUNTROWS('GESTIONES_EFR'), 'GESTIONES_EFR'[UsuRegOid] = 4477, 'GESTIONES_EFR'[NecesidadOid] = 121 )`. Se usa en: Por confirmar.
- **[USUARIO_COMPLETO]**: Medida USUARIO_COMPLETO. Cálculo compuesto con las funciones SELECTEDVALUE, SWITCH, TRUE, ISBLANK y BLANK sobre la tabla GESTIONES_EFR. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: GESTIONES_EFR. Cálculo: `VAR reg = SELECTEDVALUE('GESTIONES_EFR'[NOMBRE_REGISTRA]) VAR soli = SELECTEDVALUE('GESTIONES_EFR'[NOMBRE_SOLICITA]) VAR resultado = SWITCH( TRUE(), NOT ISBLANK(reg) && NOT ISBLANK(soli) && reg <> soli, reg & " / " & soli, NOT ISBLANK(reg), reg, NOT ISBLANK(soli), soli, BLANK() ) RETURN resultado`. Se usa en: Por confirmar.

## Columnas calculadas
- **GESTIONES_EFR[ESTADO_RESPUESTA]**: Por confirmar. Tipo: texto. Cálculo: `IF( ISBLANK('GESTIONES_EFR'[FECHA_FIN]), "SIN RESPUESTA", "RESPONDIDO" )`. Se usa en: Por confirmar.
- **GESTIONES_EFR[TIPO_NECESIDAD_LIMPIO]**: Por confirmar. Tipo: texto. Cálculo: `SUBSTITUTE( 'GESTIONES_EFR'[CsNombre], "efr - ", "" )`. Se usa en: Por confirmar.

## Relaciones
- **DATOS_EFRI[FECHA] → Calendario[Date]**: Muchos a uno, Calendario filtra a DATOS_EFRI, activa.
- **GESTIONES_EFR[FECHA_INICIO] → Calendario[Date]**: Muchos a uno, Calendario filtra a GESTIONES_EFR, activa.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_medidas_de_conciliacion.
