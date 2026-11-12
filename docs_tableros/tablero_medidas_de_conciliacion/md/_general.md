---
tablero: TABLERO MEDIDAS DE CONCILIACION
pagina: GENERAL
nombre_funcional: Medidas de conciliación: casos, respuestas y tiempos de respuesta (por confirmar)
bloque: General
tablas: [DATOS_EFRI, GESTIONES_EFR, Calendario]
actualizado: 2026-11-12
version: 1
---

# GENERAL

## Propósito
Por sus páginas (INICIO, GESTIONES) y medidas, sigue los casos y gestiones de medidas de conciliación: casos respondidos y sin respuesta, porcentaje de efectividad y tiempos de respuesta. El significado de la sigla EFRI de las tablas y medidas está por confirmar con el área dueña.

El informe TABLERO MEDIDAS DE CONCILIACION del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO MEDIDAS DE CONCILIACION» y tiene 2 páginas en Power BI: INICIO, GESTIONES. El modelo tiene 3 tablas, 11 medidas, 2 columnas calculadas y 2 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **DATOS_EFRI**: Tabla del modelo en modo Import, con 12 columnas visibles: Oid, descripcion, respuestaEfectiva, respuestaInefectiva, fechaEjecucion, userId, tematica, chatId, calificacion, FECHA, caroid, GDPNOMBRE. Guarda las medidas %efectividad. Qué representa cada fila: por confirmar.
- **GESTIONES_EFR**: Tabla del modelo en modo Import, con 20 columnas visibles: TipNecesidadOid, UsuRegOid, NecesidadOid, CsNombre, FECHA_FIN, ESTADO_RESPUESTA, ESTADO_TRAMITE, Oid, DESCRIPCION_ESTADO, ESTADO, FECHA_INICIO, FECHA_TRAMITE, DESCRIPCION_TRAMITE, OBSERVACION_TRAMITE, TIPO_NECESIDAD_LIMPIO, NOMBRE_REGISTRA, UsuSoliOid, NOMBRE_SOLICITA, UsuAsigOid, NOMBRE_SEGUIMIENTO. Columnas calculadas: ESTADO_RESPUESTA, TIPO_NECESIDAD_LIMPIO. Guarda las medidas CASOS_SIN_RESPUESTA, CASOS_RESPONDIDOS, TIEMPO_MAX_SIN_RESPUESTA, PROMEDIO_TIEMPO_RESPUESTA, SIN_RESPUESTA_EFRI, SIN_RESPUESTA_COLABORADOR, TOTAL_EFRI, TOTAL_COLABORADOR, %_CASOS_RESPONDIDOS, USUARIO_COMPLETO. Qué representa cada fila: por confirmar.
- **Calendario**: Tabla calculada con DAX en modo Import, con 1 columnas visibles: Date. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 3 tablas hay 3 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Definiciones
- **Medida %efectividad**: Calcula la división de la suma de la columna respuestaEfectiva de DATOS_EFRI entre el conteo de valores de la columna Oid de DATOS_EFRI. Significado de negocio por confirmar. Medida [%efectividad] de la tabla DATOS_EFRI; la fórmula DAX literal está en el diccionario.
- **Medida CASOS_SIN_RESPUESTA**: Calcula el número de filas de GESTIONES_EFR, con los filtros de la fórmula. Significado de negocio por confirmar. Medida [CASOS_SIN_RESPUESTA] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida CASOS_RESPONDIDOS**: Calcula el número de filas de GESTIONES_EFR menos la medida CASOS_SIN_RESPUESTA. Significado de negocio por confirmar. Medida [CASOS_RESPONDIDOS] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida TIEMPO_MAX_SIN_RESPUESTA**: Cálculo compuesto con las funciones MAXX, FILTER, ISBLANK, DATEDIFF y TODAY sobre la tabla GESTIONES_EFR. Significado de negocio por confirmar. Medida [TIEMPO_MAX_SIN_RESPUESTA] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida PROMEDIO_TIEMPO_RESPUESTA**: Cálculo compuesto con las funciones AVERAGEX, FILTER, ISBLANK y DATEDIFF sobre la tabla GESTIONES_EFR. Significado de negocio por confirmar. Medida [PROMEDIO_TIEMPO_RESPUESTA] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida SIN_RESPUESTA_EFRI**: Calcula el número de filas de GESTIONES_EFR, con los filtros de la fórmula. Significado de negocio por confirmar. Medida [SIN_RESPUESTA_EFRI] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida SIN_RESPUESTA_COLABORADOR**: Calcula el número de filas de GESTIONES_EFR, con los filtros de la fórmula. Significado de negocio por confirmar. Medida [SIN_RESPUESTA_COLABORADOR] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida TOTAL_EFRI**: Calcula el número de filas de GESTIONES_EFR, con los filtros de la fórmula. Significado de negocio por confirmar. Medida [TOTAL_EFRI] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida TOTAL_COLABORADOR**: Calcula el número de filas de GESTIONES_EFR menos el número de filas de GESTIONES_EFR, con los filtros de la fórmula. Significado de negocio por confirmar. Medida [TOTAL_COLABORADOR] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida %_CASOS_RESPONDIDOS**: Calcula la división de la medida CASOS_RESPONDIDOS entre el número de filas de GESTIONES_EFR. Significado de negocio por confirmar. Medida [%_CASOS_RESPONDIDOS] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.
- **Medida USUARIO_COMPLETO**: Cálculo compuesto con las funciones SELECTEDVALUE, SWITCH, TRUE, ISBLANK y BLANK sobre la tabla GESTIONES_EFR. Significado de negocio por confirmar. Medida [USUARIO_COMPLETO] de la tabla GESTIONES_EFR; la fórmula DAX literal está en el diccionario.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Qué se puede consultar**: Constan las 11 medidas del modelo con su fórmula (Definiciones y diccionario) y las tablas, columnas y relaciones. No consta qué medida o columna muestra cada página: por confirmar.
- **Datos personales**: Por su nombre, estas columnas pueden identificar personas: GESTIONES_EFR[NOMBRE_REGISTRA], GESTIONES_EFR[NOMBRE_SOLICITA], GESTIONES_EFR[NOMBRE_SEGUIMIENTO]. Sus valores no se documentan ni se deben mostrar.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
