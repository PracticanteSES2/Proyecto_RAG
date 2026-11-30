---
tablero: TABLERO DIETAS
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [CAMAS, DIETAS, DIETAS_R, SERVICIO]
actualizado: 2026-11-30
version: 3
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO DIETAS: qué es cada tabla, medida y columna clave del modelo «TABLERO DIETAS», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **CAMAS**: Tabla del modelo en modo Import, con 6 columnas visibles: OID, HCACODIGO, HCANOMBRE, HPNSUBGRU, ADNINGRESO, HCAESTADO. Qué representa cada fila: una cama del hospital. Origen: consulta SQL `select * from dim_camas` a la base DWSES (Import). Granularidad: una fila por cama. Columnas principales: ADNINGRESO, HCACODIGO, HCAESTADO, HCANOMBRE, HPNSUBGRU, OID.
- **DIETAS**: Tabla del modelo en modo Import, con 18 columnas visibles: Oid_turno, TURNO, CANTIDAD, ValorTotal, Convencion, Nombre, ORDEN, PrecioTotal, TipoDieta, SERVICIO, OID_SERVICIO, GPANOMCOM, PACNUMDOC, FechaOrden, OID_INGRESO, AINCONSEC, OID_ORDEN_SERVICIOS, CamaOid. Qué representa cada fila: una orden de servicio de alimentación con su turno y su dieta o alimento adicional. Origen: consulta SQL a la base DWSES (Import) que une LIQUIDACION_DIETAS, ORDEN_SERVICIOS, ORDEN_PACIENTE, TURNOS_ALIMENTOS, DIETAS, TIPO_DIETA, DIM_UNIDAD, DIM_INGRESO y DIM_PACIENTES; excluye anuladas y toma fechas desde 2024-01-01. Granularidad: una fila por orden de servicio, turno, dieta o alimento adicional, servicio, paciente, fecha y cama. Columnas principales: AINCONSEC, CamaOid, CANTIDAD, Convencion, FechaOrden, GPANOMCOM, Nombre, OID_INGRESO y 10 más.
- **DIETAS_R**: Tabla del modelo en modo Import, con 15 columnas visibles: TURNO, DIA_SOLICITUD, FechaOrden, VALOR_RACION, VALOR_RACION_SIN_IVA, VALOR_TOTAL_SIN_IVA, VALOR_TOTAL, VALOR_IVA, VALOR_TOTAL_IVA, IVAPORCEN, IVANOMBRE, CANTIDAD, DIETA_COBRADA, TIPO_DIETA, HSUNOMBRE. Qué representa cada fila: un grupo de dietas liquidadas con el mismo turno, fecha, valor de ración, dieta cobrada, tipo de dieta, servicio, precio e IVA. Origen: consulta SQL a la base DWSES (Import) sobre TURNOS_ALIMENTOS, ORDEN_SERVICIOS, LIQUIDACION_DIETAS, DIETAS, TIPO_DIETA, Nu_ServicioNutrir, RELACION_DIETA y GENTABIVA; solo liquidaciones no anuladas con valor mayor que 0 y fecha desde 2024-01-01 hasta hoy. Granularidad: una fila por turno, fecha, dieta cobrada, tipo de dieta y servicio (con su valor de ración e IVA). Columnas principales: CANTIDAD, DIA_SOLICITUD, DIETA_COBRADA, FechaOrden, HSUNOMBRE, IVANOMBRE, IVAPORCEN, TIPO_DIETA y 7 más.
- **SERVICIO**: Tabla del modelo en modo Import, con 4 columnas visibles: OID, HSUCODIGO, HSUNOMBRE, GENARESER. Qué representa cada fila: una unidad o servicio del hospital. Origen: consulta SQL `SELECT * FROM DIM_UNIDAD` a la base DWSES (Import). Granularidad: una fila por unidad. Columnas principales: GENARESER, HSUCODIGO, HSUNOMBRE, OID.

## Columnas clave
- **CAMAS[HCACODIGO]**: Código de la cama. Tipo: texto. Valores: códigos de cama; la tarjeta CAMAS los cuenta sin repetir. Se usa en: Duplicado de LIQUIDACION DIETAS › Tarjeta «CAMAS».
- **CAMAS[HCAESTADO]**: Estado de la cama (código numérico). La tarjeta CAMAS solo cuenta las camas con estado 2; el significado de cada código está por confirmar. Tipo: entero. Se usa en: Duplicado de LIQUIDACION DIETAS › Tarjeta «CAMAS».
- **DIETAS[CANTIDAD]**: Número de dietas o alimentos de la orden (COUNT(*) del grupo). Unidad: dietas. Tipo: entero. Se usa en: Duplicado de LIQUIDACION DIETAS › Tabla «NOMBRE PACIENTE».
- **DIETAS[Convencion]**: Convención de la dieta (DIETAS.Convencion del sistema de alimentación). Tipo: texto. Valores: convenciones de dieta; vacío en los alimentos adicionales. Se usa en: Duplicado de LIQUIDACION DIETAS › Segmentación de DIETAS[Convencion]; Duplicado de LIQUIDACION DIETAS › Tabla «NOMBRE PACIENTE».
- **DIETAS[FechaOrden]**: Fecha de la orden de servicio de alimentación; desde 2024-01-01 hasta hoy. Tipo: fecha. Se usa en: Duplicado de LIQUIDACION DIETAS › Segmentación de DIETAS[FechaOrden] (Año); Duplicado de LIQUIDACION DIETAS › Segmentación de DIETAS[FechaOrden] (Mes); Duplicado de LIQUIDACION DIETAS › Segmentación de DIETAS[FechaOrden] (Día).
- **DIETAS[GPANOMCOM]**: Nombre del paciente de la orden (dato personal). Tipo: texto. Valores: no se documentan (dato personal). Se usa en: Duplicado de LIQUIDACION DIETAS › Tabla «NOMBRE PACIENTE».
- **DIETAS[Nombre]**: Nombre de la dieta liquidada o del alimento adicional. Tipo: texto. Valores: nombres de dietas y de alimentos adicionales. Se usa en: Duplicado de LIQUIDACION DIETAS › Segmentación de DIETAS[Nombre]; Duplicado de LIQUIDACION DIETAS › Tabla «NOMBRE PACIENTE».
- **DIETAS[SERVICIO]**: Servicio de la orden: URGENCIAS si el servicio es 1001, QUIROFANO si es 1002, NEONATOS si el tipo de dieta es MADRES NEONATOS y, si no, el nombre de la unidad (DIM_UNIDAD.HSUNOMBRE). Tipo: texto. Valores: URGENCIAS, QUIROFANO, NEONATOS y los nombres de las unidades del hospital. Se usa en: Duplicado de LIQUIDACION DIETAS › Tabla «NOMBRE PACIENTE»; Duplicado de LIQUIDACION DIETAS › Segmentación de DIETAS[SERVICIO].
- **DIETAS[TipoDieta]**: Tipo de dieta (TIPO_DIETA.Nombre). Tipo: texto. Valores: tipos de dieta, entre ellos MADRES NEONATOS. Se usa en: INICIO › Embudo «TIPO DIETA»; DIETAS X TURNO › Gráfico de columnas agrupadas «TIPO DIETA».
- **DIETAS[TURNO]**: Turno de alimentación de la orden (TURNOS_ALIMENTOS.Nombre). Tipo: texto. Valores: turnos de alimentación (el propietario habla de 3 turnos). Se usa en: Duplicado de LIQUIDACION DIETAS › Segmentación de DIETAS[TURNO]; Duplicado de LIQUIDACION DIETAS › Tabla «NOMBRE PACIENTE».
- **DIETAS[ValorTotal]**: Valor de la orden. En la dieta principal es el valor de liquidación menos los adicionales y menos las relaciones de dieta 63, 64 y 65; en los adicionales y en esas relaciones es la suma de su valor. Unidad: valor monetario. Tipo: decimal. Se usa en: Duplicado de LIQUIDACION DIETAS › Tabla «NOMBRE PACIENTE».
- **DIETAS_R[CANTIDAD]**: Número de dietas liquidadas del grupo (COUNT(*)). Unidad: dietas. Tipo: entero. Se usa en: INICIO › Gráfico circular «TURNO»; INICIO › Embudo «TIPO DIETA»; DIETAS X TURNO › Matriz «TURNO»; DIETAS X TURNO › Gráfico circular «TURNO»; DIETAS X TURNO › Gráfico de columnas agrupadas «TIPO DIETA»; LIQUIDACION DIETAS › Tabla «TIPO DIETA».
- **DIETAS_R[DIETA_COBRADA]**: Nombre de la dieta liquidada (cobrada). Tipo: texto. Valores: nombres de dietas; «ADICIONAL» cuando la liquidación no tiene dieta asociada. Se usa en: LIQUIDACION DIETAS › Segmentación de DIETAS_R[DIETA_COBRADA]; LIQUIDACION DIETAS › Tabla «TIPO DIETA».
- **DIETAS_R[FechaOrden]**: Fecha de la orden de servicio de alimentación; desde 2024-01-01 hasta hoy. Tipo: fecha. Se usa en: INICIO › Segmentación de DIETAS_R[FechaOrden] (Año); INICIO › Segmentación de DIETAS_R[FechaOrden] (Mes); INICIO › Segmentación de DIETAS_R[FechaOrden] (Día); DIETAS X TURNO › Segmentación de DIETAS_R[FechaOrden] (Año); DIETAS X TURNO › Segmentación de DIETAS_R[FechaOrden] (Mes); DIETAS X TURNO › Segmentación de DIETAS_R[FechaOrden] (Día) y 3 más.
- **DIETAS_R[HSUNOMBRE]**: Servicio de nutrición que pidió la dieta (Nu_ServicioNutrir.HSUNOMBRE); se relaciona con SERVICIO[HSUNOMBRE]. Tipo: texto. Valores: nombres de los servicios del hospital. Se usa en: INICIO › Segmentación de DIETAS_R[HSUNOMBRE]; DIETAS X TURNO › Segmentación de DIETAS_R[HSUNOMBRE]; DIETAS X TURNO › Matriz «TURNO»; LIQUIDACION DIETAS › Tabla «TIPO DIETA»; LIQUIDACION DIETAS › Segmentación de DIETAS_R[HSUNOMBRE].
- **DIETAS_R[TIPO_DIETA]**: Tipo de dieta (TIPO_DIETA.Nombre). Tipo: texto. Valores: tipos de dieta del servicio de alimentación. Se usa en: INICIO › Embudo «TIPO DIETA»; DIETAS X TURNO › Gráfico de columnas agrupadas «TIPO DIETA»; LIQUIDACION DIETAS › Tabla «TIPO DIETA».
- **DIETAS_R[TURNO]**: Turno de alimentación (TURNOS_ALIMENTOS.Nombre). Tipo: texto. Valores: turnos de alimentación; la consulta ordena Comida, Almuerzo y Desayuno (el propietario habla de 3 turnos). Se usa en: INICIO › Gráfico circular «TURNO»; DIETAS X TURNO › Matriz «TURNO»; DIETAS X TURNO › Gráfico circular «TURNO»; LIQUIDACION DIETAS › Segmentación de DIETAS_R[TURNO]; LIQUIDACION DIETAS › Tabla «TIPO DIETA».
- **DIETAS_R[VALOR_TOTAL]**: Valor total de las dietas del grupo: valor de liquidación de la ración por la cantidad. Unidad: valor monetario. Tipo: decimal. Se usa en: INICIO › Tarjeta «VALOR TOTAL»; DIETAS X TURNO › Matriz «TURNO»; LIQUIDACION DIETAS › Tabla «TIPO DIETA».
- **SERVICIO[HSUNOMBRE]**: Nombre de la unidad o servicio del hospital (DIM_UNIDAD). Tipo: texto. Valores: nombres de unidades, entre ellas ATENCION DOMICILIARIA (excluida en la tarjeta CAMAS). Se usa en: INICIO › Segmentación de DIETAS_R[HSUNOMBRE]; DIETAS X TURNO › Segmentación de DIETAS_R[HSUNOMBRE]; Duplicado de LIQUIDACION DIETAS › Tarjeta «CAMAS».

## Relaciones
- **DIETAS[OID_SERVICIO] → SERVICIO[OID]**: Muchos a uno, filtro en ambos sentidos entre DIETAS y SERVICIO, activa.
- **CAMAS[HPNSUBGRU] → SERVICIO[OID]**: Muchos a uno, filtro en ambos sentidos entre CAMAS y SERVICIO, activa.
- **DIETAS_R[HSUNOMBRE] → SERVICIO[HSUNOMBRE]**: Muchos a uno, SERVICIO filtra a DIETAS_R, activa.

## Observaciones
- **Uso en el informe**: El «Se usa en» de cada campo sale del PBIP local (tableros/TABLERO DIETAS). El modelo no tiene medidas: las cifras son agregaciones de columnas en los visuales.

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_dietas.
- **2026-11-30 · v2**: Esqueleto actualizado con el modelo: 19 entradas nuevas y 0 obsoletas.
- **2026-11-30 · v3**: Tablas y columnas clave completadas con la consulta SQL de cada tabla y el uso en visuales (fuente: Word «1 Documentacion Tablero Dietas - Inicio.docx» / PBIP).
