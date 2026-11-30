---
tablero: TABLERO MEDIDAS DE CONCILIACION
pagina: GENERAL
nombre_funcional: Medidas de conciliación: casos, respuestas y tiempos de respuesta (por confirmar)
bloque: General
tablas: [DATOS_EFRI, GESTIONES_EFR, Calendario]
actualizado: 2026-11-30
version: 3
---

# GENERAL

## Propósito
Por sus páginas (INICIO, GESTIONES) y medidas, sigue los casos y gestiones de medidas de conciliación: casos respondidos y sin respuesta, porcentaje de efectividad y tiempos de respuesta. El significado de la sigla EFRI de las tablas y medidas está por confirmar con el área dueña.

El informe TABLERO MEDIDAS DE CONCILIACION del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO MEDIDAS DE CONCILIACION» y tiene 2 páginas en Power BI: INICIO, GESTIONES. El modelo tiene 3 tablas, 11 medidas, 2 columnas calculadas y 2 relaciones. Páginas visibles: INICIO; las demás están ocultas y se recorren con botones.

## Fuentes de datos
- **DATOS_EFRI**: Tabla del modelo en modo Import, con 12 columnas visibles: Oid, descripcion, respuestaEfectiva, respuestaInefectiva, fechaEjecucion, userId, tematica, chatId, calificacion, FECHA, caroid, GDPNOMBRE. Guarda las medidas %efectividad. Qué representa cada fila: un registro de PLANILLAUSUARIO.dbo.BotEfri con la fecha de ejecución, el cargo del usuario y su dependencia (Gendepend.GDPNOMBRE). Origen: consulta SQL sobre PLANILLAUSUARIO.dbo.BotEfri, PLANILLAUSUARIO.dbo.usuario, DGEMPRES10.dbo.gendepend en la base DWSES (Import).
- **GESTIONES_EFR**: Tabla del modelo en modo Import, con 20 columnas visibles: TipNecesidadOid, UsuRegOid, NecesidadOid, CsNombre, FECHA_FIN, ESTADO_RESPUESTA, ESTADO_TRAMITE, Oid, DESCRIPCION_ESTADO, ESTADO, FECHA_INICIO, FECHA_TRAMITE, DESCRIPCION_TRAMITE, OBSERVACION_TRAMITE, TIPO_NECESIDAD_LIMPIO, NOMBRE_REGISTRA, UsuSoliOid, NOMBRE_SOLICITA, UsuAsigOid, NOMBRE_SEGUIMIENTO. Columnas calculadas: ESTADO_RESPUESTA, TIPO_NECESIDAD_LIMPIO. Guarda las medidas CASOS_SIN_RESPUESTA, CASOS_RESPONDIDOS, TIEMPO_MAX_SIN_RESPUESTA, PROMEDIO_TIEMPO_RESPUESTA, SIN_RESPUESTA_EFRI, SIN_RESPUESTA_COLABORADOR, TOTAL_EFRI, TOTAL_COLABORADOR, %_CASOS_RESPONDIDOS, USUARIO_COMPLETO. Qué representa cada fila: una solicitud de PLANILLAUSUARIO.dbo.DnSoliServicio_new cuya categoría (DnCatServicio_new.CsNombre) empieza por «efr», creada desde el 1 de enero del año en curso, con su último trámite y su última observación (DnHistorialSs_new). Origen: consulta SQL sobre PLANILLAUSUARIO.dbo.DnSoliServicio_new, PLANILLAUSUARIO.dbo.DnCatServicio_new, PLANILLAUSUARIO.dbo.Usuario, PLANILLAUSUARIO.dbo.DnHistorialSs_new, PLANILLAUSUARIO.dbo.GRLESTADO_NEW en la base DWSES (Import).
- **Calendario**: Tabla calculada con DAX en modo Import, con 1 columnas visibles: Date. Qué representa cada fila: un día. Origen: tabla calculada con DAX `CALENDAR(DATE(2025,1,1), TODAY())` (Import).
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 3 tablas hay 3 en modo Import. Según el PBIP, origen de las tablas: SQL Server, base DWSES; Tabla calculada con DAX. La consulta de cada tabla se resume en el diccionario.

## Definiciones
- **Medida %efectividad**: Suma de DATOS_EFRI[respuestaEfectiva] dividida entre el conteo de DATOS_EFRI[Oid] (división directa, sin DIVIDE). Significado de negocio por confirmar. Unidad: porcentaje. Medida [%efectividad] de la tabla DATOS_EFRI; la fórmula DAX literal está en el diccionario.
- **Medida CASOS_SIN_RESPUESTA**: Número de filas de GESTIONES_EFR con FECHA_FIN vacía. Significado de negocio por confirmar. Unidad: conteo de solicitudes. Medida [CASOS_SIN_RESPUESTA] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida CASOS_RESPONDIDOS**: Calcula el número de filas de GESTIONES_EFR menos la medida CASOS_SIN_RESPUESTA. Significado de negocio por confirmar. Unidad: conteo de solicitudes. Medida [CASOS_RESPONDIDOS] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida TIEMPO_MAX_SIN_RESPUESTA**: Máximo de días entre FECHA_INICIO y hoy entre las solicitudes sin FECHA_FIN. Significado de negocio por confirmar. Unidad: días. Medida [TIEMPO_MAX_SIN_RESPUESTA] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida PROMEDIO_TIEMPO_RESPUESTA**: Promedio de los días entre FECHA_INICIO y FECHA_FIN de las solicitudes con FECHA_FIN. Significado de negocio por confirmar. Unidad: días. Medida [PROMEDIO_TIEMPO_RESPUESTA] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida SIN_RESPUESTA_EFRI**: Número de solicitudes sin FECHA_FIN registradas por el usuario UsuRegOid = 4477. Significado de negocio por confirmar. Unidad: conteo de solicitudes. Medida [SIN_RESPUESTA_EFRI] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida SIN_RESPUESTA_COLABORADOR**: Número de solicitudes sin FECHA_FIN registradas por un usuario distinto de UsuRegOid = 4477. Significado de negocio por confirmar. Unidad: conteo de solicitudes. Medida [SIN_RESPUESTA_COLABORADOR] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida TOTAL_EFRI**: Número de solicitudes registradas por el usuario UsuRegOid = 4477 con NecesidadOid = 121. Significado de negocio por confirmar. Unidad: conteo de solicitudes. Medida [TOTAL_EFRI] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida TOTAL_COLABORADOR**: Número total de solicitudes menos las de UsuRegOid = 4477 con NecesidadOid = 121. Significado de negocio por confirmar. Unidad: conteo de solicitudes. Medida [TOTAL_COLABORADOR] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida %_CASOS_RESPONDIDOS**: Calcula la división de la medida CASOS_RESPONDIDOS entre el número de filas de GESTIONES_EFR (0 si el divisor es cero o vacío). Significado de negocio por confirmar. Unidad: porcentaje. Medida [%_CASOS_RESPONDIDOS] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida USUARIO_COMPLETO**: Texto con el nombre de quien registra y el de quien solicita separados por « / » cuando ambos existen y son distintos; si no, el que exista. Significado de negocio por confirmar. Unidad: texto (no numérica). Medida [USUARIO_COMPLETO] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.

## Reglas de negocio
- **Relaciones del modelo**: DATOS_EFRI[FECHA] -> Calendario[Date]; GESTIONES_EFR[FECHA_INICIO] -> Calendario[Date].

## Observaciones
- **PBIP del informe**: Los visuales, filtros, segmentadores y la navegación de cada página se tomaron del PBIP del informe (carpeta tableros/TABLERO MEDIDAS DE CONCILIACION); el diccionario dice dónde se usa cada medida y columna.
- **Qué se puede consultar**: Constan las 11 medidas del modelo con su fórmula (Definiciones y diccionario) y las tablas, columnas y relaciones. Cada página documenta sus indicadores, visuales y filtros desde el PBIP.
- **Sin documentación del propietario**: No hay documento del propietario: todo lo descrito sale del PBIP y de los metadatos del modelo. El significado de negocio marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-30 · v3**: Actualizado con el PBIP: navegación y relaciones, origen SQL de las tablas, frases de las medidas iguales al diccionario y observaciones sin la marca «Sin PBIP» (fuente: PBIP «TABLERO MEDIDAS DE CONCILIACION»).
