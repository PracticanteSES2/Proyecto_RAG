---
tablero: TABLERO MEDIDAS DE CONCILIACION
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [Calendario, DATOS_EFRI, GESTIONES_EFR]
actualizado: 2026-11-30
version: 3
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO MEDIDAS DE CONCILIACION: qué es cada tabla, medida y columna clave del modelo «TABLERO MEDIDAS DE CONCILIACION», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **Calendario**: Tabla calculada con DAX en modo Import, con 1 columnas visibles: Date. Qué representa cada fila: un día. Origen: tabla calculada con DAX `CALENDAR(DATE(2025,1,1), TODAY())` (Import). Granularidad: diaria, del 2025-01-01 a hoy (CALENDAR). Columnas principales: Date.
- **DATOS_EFRI**: Tabla del modelo en modo Import, con 12 columnas visibles: Oid, descripcion, respuestaEfectiva, respuestaInefectiva, fechaEjecucion, userId, tematica, chatId, calificacion, FECHA, caroid, GDPNOMBRE. Guarda las medidas %efectividad. Qué representa cada fila: un registro de PLANILLAUSUARIO.dbo.BotEfri con la fecha de ejecución, el cargo del usuario y su dependencia (Gendepend.GDPNOMBRE). Origen: consulta SQL sobre PLANILLAUSUARIO.dbo.BotEfri, PLANILLAUSUARIO.dbo.usuario, DGEMPRES10.dbo.gendepend en la base DWSES (Import). Granularidad: una fila por registro de BotEfri (Oid). Columnas principales: calificacion, caroid, chatId, descripcion, FECHA, fechaEjecucion, GDPNOMBRE, Oid y 4 más.
- **GESTIONES_EFR**: Tabla del modelo en modo Import, con 20 columnas visibles: TipNecesidadOid, UsuRegOid, NecesidadOid, CsNombre, FECHA_FIN, ESTADO_RESPUESTA, ESTADO_TRAMITE, Oid, DESCRIPCION_ESTADO, ESTADO, FECHA_INICIO, FECHA_TRAMITE, DESCRIPCION_TRAMITE, OBSERVACION_TRAMITE, TIPO_NECESIDAD_LIMPIO, NOMBRE_REGISTRA, UsuSoliOid, NOMBRE_SOLICITA, UsuAsigOid, NOMBRE_SEGUIMIENTO. Columnas calculadas: ESTADO_RESPUESTA, TIPO_NECESIDAD_LIMPIO. Guarda las medidas CASOS_SIN_RESPUESTA, CASOS_RESPONDIDOS, TIEMPO_MAX_SIN_RESPUESTA, PROMEDIO_TIEMPO_RESPUESTA, SIN_RESPUESTA_EFRI, SIN_RESPUESTA_COLABORADOR, TOTAL_EFRI, TOTAL_COLABORADOR, %_CASOS_RESPONDIDOS, USUARIO_COMPLETO. Qué representa cada fila: una solicitud de PLANILLAUSUARIO.dbo.DnSoliServicio_new cuya categoría (DnCatServicio_new.CsNombre) empieza por «efr», creada desde el 1 de enero del año en curso, con su último trámite y su última observación (DnHistorialSs_new). Origen: consulta SQL sobre PLANILLAUSUARIO.dbo.DnSoliServicio_new, PLANILLAUSUARIO.dbo.DnCatServicio_new, PLANILLAUSUARIO.dbo.Usuario, PLANILLAUSUARIO.dbo.DnHistorialSs_new, PLANILLAUSUARIO.dbo.GRLESTADO_NEW en la base DWSES (Import). Granularidad: una fila por solicitud (Oid). Columnas principales: CsNombre, DESCRIPCION_ESTADO, DESCRIPCION_TRAMITE, ESTADO, ESTADO_RESPUESTA, ESTADO_TRAMITE, FECHA_FIN, FECHA_INICIO y 12 más.

## Medidas
- **[%efectividad]**: Medida %efectividad. Suma de DATOS_EFRI[respuestaEfectiva] dividida entre el conteo de DATOS_EFRI[Oid] (división directa, sin DIVIDE). Significado de negocio por confirmar. Unidad: porcentaje. Tabla: DATOS_EFRI. Cálculo: `SUM(DATOS_EFRI[respuestaEfectiva])/ COUNT(DATOS_EFRI[Oid])`. Se usa en: INICIO › Visual personalizado (advanceCard) «EFECTIVIDAD».
- **[%_CASOS_RESPONDIDOS]**: Medida %_CASOS_RESPONDIDOS. Calcula la división de la medida CASOS_RESPONDIDOS entre el número de filas de GESTIONES_EFR (0 si el divisor es cero o vacío). Significado de negocio por confirmar. Unidad: porcentaje. Tabla: GESTIONES_EFR. Cálculo: `DIVIDE( [CASOS_RESPONDIDOS], COUNTROWS('GESTIONES_EFR'), 0 )`. Se usa en: GESTIONES › Tarjeta «% RESPUESTA».
- **[CASOS_RESPONDIDOS]**: Medida CASOS_RESPONDIDOS. Calcula el número de filas de GESTIONES_EFR menos la medida CASOS_SIN_RESPUESTA. Significado de negocio por confirmar. Unidad: conteo de solicitudes. Tabla: GESTIONES_EFR. Clase: auxiliar. Cálculo: `COUNTROWS('GESTIONES_EFR') - [CASOS_SIN_RESPUESTA]`. Se usa en: las medidas [%_CASOS_RESPONDIDOS].
- **[CASOS_SIN_RESPUESTA]**: Medida CASOS_SIN_RESPUESTA. Número de filas de GESTIONES_EFR con FECHA_FIN vacía. Significado de negocio por confirmar. Unidad: conteo de solicitudes. Tabla: GESTIONES_EFR. Clase: auxiliar. Cálculo: `CALCULATE( COUNTROWS('GESTIONES_EFR'), ISBLANK('GESTIONES_EFR'[FECHA_FIN]) )`. Se usa en: las medidas [CASOS_RESPONDIDOS].
- **[PROMEDIO_TIEMPO_RESPUESTA]**: Medida PROMEDIO_TIEMPO_RESPUESTA. Promedio de los días entre FECHA_INICIO y FECHA_FIN de las solicitudes con FECHA_FIN. Significado de negocio por confirmar. Unidad: días. Tabla: GESTIONES_EFR. Cálculo: `AVERAGEX( FILTER( 'GESTIONES_EFR', NOT ISBLANK('GESTIONES_EFR'[FECHA_FIN]) ), DATEDIFF( 'GESTIONES_EFR'[FECHA_INICIO], 'GESTIONES_EFR'[FECHA_FIN], DAY ) )`. Se usa en: GESTIONES › Tarjeta «PROMEDIO DIAS RESPUESTA».
- **[SIN_RESPUESTA_COLABORADOR]**: Medida SIN_RESPUESTA_COLABORADOR. Número de solicitudes sin FECHA_FIN registradas por un usuario distinto de UsuRegOid = 4477. Significado de negocio por confirmar. Unidad: conteo de solicitudes. Tabla: GESTIONES_EFR. Cálculo: `CALCULATE( COUNTROWS('GESTIONES_EFR'), ISBLANK('GESTIONES_EFR'[FECHA_FIN]), 'GESTIONES_EFR'[UsuRegOid] <> 4477 )`. Se usa en: GESTIONES › Gráfico de anillos «CASOS SIN RESPUESTA».
- **[SIN_RESPUESTA_EFRI]**: Medida SIN_RESPUESTA_EFRI. Número de solicitudes sin FECHA_FIN registradas por el usuario UsuRegOid = 4477. Significado de negocio por confirmar. Unidad: conteo de solicitudes. Tabla: GESTIONES_EFR. Cálculo: `CALCULATE( COUNTROWS('GESTIONES_EFR'), ISBLANK('GESTIONES_EFR'[FECHA_FIN]), 'GESTIONES_EFR'[UsuRegOid] = 4477 )`. Se usa en: GESTIONES › Gráfico de anillos «CASOS SIN RESPUESTA».
- **[TIEMPO_MAX_SIN_RESPUESTA]**: Medida TIEMPO_MAX_SIN_RESPUESTA. Máximo de días entre FECHA_INICIO y hoy entre las solicitudes sin FECHA_FIN. Significado de negocio por confirmar. Unidad: días. Tabla: GESTIONES_EFR. Cálculo: `MAXX( FILTER( 'GESTIONES_EFR', ISBLANK('GESTIONES_EFR'[FECHA_FIN]) ), DATEDIFF( 'GESTIONES_EFR'[FECHA_INICIO], TODAY(), DAY ) )`. Se usa en: GESTIONES › Tabla «OID».
- **[TOTAL_COLABORADOR]**: Medida TOTAL_COLABORADOR. Número total de solicitudes menos las de UsuRegOid = 4477 con NecesidadOid = 121. Significado de negocio por confirmar. Unidad: conteo de solicitudes. Tabla: GESTIONES_EFR. Cálculo: `COUNTROWS('GESTIONES_EFR') - CALCULATE( COUNTROWS('GESTIONES_EFR'), 'GESTIONES_EFR'[UsuRegOid] = 4477, 'GESTIONES_EFR'[NecesidadOid] = 121 )`. Se usa en: GESTIONES › Gráfico de anillos «TOTAL CASOS».
- **[TOTAL_EFRI]**: Medida TOTAL_EFRI. Número de solicitudes registradas por el usuario UsuRegOid = 4477 con NecesidadOid = 121. Significado de negocio por confirmar. Unidad: conteo de solicitudes. Tabla: GESTIONES_EFR. Cálculo: `CALCULATE( COUNTROWS('GESTIONES_EFR'), 'GESTIONES_EFR'[UsuRegOid] = 4477, 'GESTIONES_EFR'[NecesidadOid] = 121 )`. Se usa en: GESTIONES › Gráfico de anillos «TOTAL CASOS».
- **[USUARIO_COMPLETO]**: Medida USUARIO_COMPLETO. Texto con el nombre de quien registra y el de quien solicita separados por « / » cuando ambos existen y son distintos; si no, el que exista. Significado de negocio por confirmar. Unidad: texto (no numérica). Tabla: GESTIONES_EFR. Cálculo: `VAR reg = SELECTEDVALUE('GESTIONES_EFR'[NOMBRE_REGISTRA]) VAR soli = SELECTEDVALUE('GESTIONES_EFR'[NOMBRE_SOLICITA]) VAR resultado = SWITCH( TRUE(), NOT ISBLANK(reg) && NOT ISBLANK(soli) && reg <> soli, reg & " / " & soli, NOT ISBLANK(reg), reg, NOT ISBLANK(soli), soli, BLANK() ) RETURN resultado`. Se usa en: GESTIONES › Tabla «OID».

## Columnas calculadas
- **GESTIONES_EFR[ESTADO_RESPUESTA]**: «SIN RESPUESTA» si GESTIONES_EFR[FECHA_FIN] está vacía; «RESPONDIDO» en otro caso. Tipo: texto. Cálculo: `IF( ISBLANK('GESTIONES_EFR'[FECHA_FIN]), "SIN RESPUESTA", "RESPONDIDO" )`. Se usa en: GESTIONES › Tabla «OID».
- **GESTIONES_EFR[TIPO_NECESIDAD_LIMPIO]**: Nombre de la categoría (CsNombre) sin el prefijo «efr - »; en GESTIONES se rotula «TIPO DE NECESIDAD» y es segmentador. Tipo: texto. Cálculo: `SUBSTITUTE( 'GESTIONES_EFR'[CsNombre], "efr - ", "" )`. Se usa en: GESTIONES › Segmentación de GESTIONES_EFR[TIPO_NECESIDAD_LIMPIO]; GESTIONES › Tabla «OID».

## Columnas clave
- **Calendario[Date]**: Fecha de cada día del calendario (desde 2025-01-01 hasta hoy); alimenta los segmentadores de año y mes y el eje del gráfico de interacciones. Tipo: fecha. Se usa en: INICIO › Segmentación de Calendario[Date] (Año); INICIO › Segmentación de Calendario[Date] (Mes); INICIO › Gráfico de líneas «INTERACCIONES CON EFRI»; GESTIONES › Segmentación de GESTIONES_EFR[TIPO_NECESIDAD_LIMPIO]; GESTIONES › Segmentación de Calendario[Date] (Año); GESTIONES › Segmentación de Calendario[Date] (Mes).
- **DATOS_EFRI[GDPNOMBRE]**: Dependencia del usuario (Gendepend.GDPNOMBRE); eje del gráfico INTERACCIONES POR ÁREA. Tipo: texto. Valores: Por confirmar. Se usa en: INICIO › Gráfico de barras agrupadas «INTERACCIONES POR ÁREA».
- **DATOS_EFRI[Oid]**: Identificador del registro de BotEfri; COUNT de esta columna es «INTERACCIONES» y el denominador de [%efectividad]. Tipo: entero. Se usa en: INICIO › Gráfico de líneas «INTERACCIONES CON EFRI»; INICIO › Gráfico de barras agrupadas «INTERACCIONES POR ÁREA»; las medidas [%efectividad].
- **GESTIONES_EFR[FECHA_INICIO]**: Fecha de creación de la solicitud (SsFechaC sin hora); inicio de [PROMEDIO_TIEMPO_RESPUESTA] y [TIEMPO_MAX_SIN_RESPUESTA]. Tipo: fecha. Se usa en: GESTIONES › Tabla «OID»; las medidas [PROMEDIO_TIEMPO_RESPUESTA], [TIEMPO_MAX_SIN_RESPUESTA].
- **GESTIONES_EFR[FECHA_TRAMITE]**: Fecha (sin hora) del trámite más reciente de la solicitud en DnHistorialSs_new; en GESTIONES se rotula «ULTIMA FECHA TRAMITE». Tipo: fecha. Se usa en: GESTIONES › Tabla «OID».
- **GESTIONES_EFR[NOMBRE_SEGUIMIENTO]**: Nombre y apellido del usuario asignado (UsuAsigOid); en GESTIONES se rotula «USUARIO QUIEN RECIBE». Tipo: texto. Valores: Por confirmar. Se usa en: GESTIONES › Tabla «OID».
- **GESTIONES_EFR[OBSERVACION_TRAMITE]**: Última observación no vacía registrada en el historial de la solicitud (DnHistorialSs_new.HssObservaciones); texto libre. Tipo: texto. Valores: Por confirmar. Se usa en: GESTIONES › Tabla «OID».
- **GESTIONES_EFR[Oid]**: Identificador de la solicitud (DnSoliServicio_new.Oid); COUNT de esta columna es «TOTAL CASOS» y la tabla de GESTIONES lo muestra como «OID». Tipo: entero. Se usa en: GESTIONES › Tarjeta «TOTAL CASOS»; GESTIONES › Tabla «OID».

## Relaciones
- **DATOS_EFRI[FECHA] → Calendario[Date]**: Muchos a uno, Calendario filtra a DATOS_EFRI, activa.
- **GESTIONES_EFR[FECHA_INICIO] → Calendario[Date]**: Muchos a uno, Calendario filtra a GESTIONES_EFR, activa.

## Observaciones
- **EFRI en los totales y en los pendientes**: [TOTAL_EFRI] exige UsuRegOid = 4477 y NecesidadOid = 121, pero [SIN_RESPUESTA_EFRI] solo UsuRegOid = 4477; por eso los dos anillos de GESTIONES no reparten los casos con el mismo criterio. Por confirmar con el propietario a quién corresponde el usuario 4477 y si el criterio debe ser el mismo.
- **Periodo de GESTIONES_EFR**: La consulta solo trae solicitudes creadas desde el 1 de enero del año en curso, mientras que Calendario empieza en 2025-01-01.

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_medidas_de_conciliacion.
- **2026-11-30 · v2**: Esqueleto actualizado con el modelo: 8 entradas nuevas y 0 obsoletas.
- **2026-11-30 · v3**: Se completaron desde el PBIP 27 entradas: dónde se usa cada medida y columna, unidades con evidencia (formato o DATEDIFF), origen SQL de las tablas y lo que calculan las columnas derivadas; el significado de negocio sigue por confirmar (fuente: PBIP «TABLERO MEDIDAS DE CONCILIACION»).
