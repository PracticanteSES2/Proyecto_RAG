---
tablero: ANALISIS DE VALOR E INSUMOS POR CUPS
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [DETALLE]
actualizado: 2026-11-30
version: 3
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero ANALISIS DE VALOR E INSUMOS POR CUPS: qué es cada tabla, medida y columna clave del modelo «Analisis de Valor e Insumos por CUPS», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **DETALLE**: Tabla del modelo en modo Import, con 14 columnas visibles: FECHA_INGRESO, INGRESO, CONSECUTIVO, NOMBRE_PACIENTE, DOCUMENTO_PACIENTE, CUPS, DESCRIPCION, CANTIDAD, VALOR_SERVICIO_UNITARIO, VALOR_AJUSTE, VALOR_TOTAL, FACTURACOM, CCNOMBRE, GEEDESCRI. Qué representa cada fila: según la consulta SQL, un servicio o insumo cargado (SLNSERPRO) a una orden de servicio de un ingreso, con su código CUPS o de producto, cantidad y valores; une con UNION dos consultas: una toma el código y la descripción del producto (INNPRODUC_DW) y otra los del servicio CUPS (DIM_GENSERIPS). Excluye órdenes con estado 2 (SOSESTADO <> '2') y cargos con SERMEDICA distinto de 0, y solo carga ingresos desde el 2024-01-01 hasta hoy. Origen: consulta SQL sobre SLNSERPRO, DIM_ORDEN_SERVICIOS, DIM_INGRESO, DIM_PACIENTES, SLNFACTUR_DW en la base DWSES (Import). Granularidad: una fila distinta (SELECT DISTINCT) por cargo de servicio o insumo de un ingreso; si el ingreso tiene varias facturas en SLNFACTUR_DW el cargo se repite por factura. Columnas principales: CANTIDAD, CCNOMBRE, CONSECUTIVO, CUPS, DESCRIPCION, DOCUMENTO_PACIENTE, FACTURACOM, FECHA_INGRESO y 6 más.

## Columnas clave
- **DETALLE[CCNOMBRE]**: Nombre del centro de costos del cargo (CENTRO_COSTOS.CCNOMBRE, unido por SLNSERPRO.CTCENCOS1). Se rotula «CENTRO COSTOS» o «CENTRO DE COSTOS». Tipo: texto. Valores: Por confirmar. Se usa en: Página 1 › Segmentación de DETALLE[CCNOMBRE]; Página 1 › Tabla «FECHA INGRESO»; Página 1 › Mapa de árbol «CENTRO DE COSTOS».
- **DETALLE[CONSECUTIVO]**: Consecutivo del ingreso (ADNINGRESO.AINCONSEC); la tabla lo rotula «INGRESO». Tipo: texto. Valores: Por confirmar. Se usa en: Página 1 › Tabla «FECHA INGRESO».
- **DETALLE[CUPS]**: Código del cargo: en la parte de productos de la consulta es el código del producto (INNPRODUC_DW.IPRCODIGO) y en la de servicios el código CUPS (DIM_GENSERIPS.SIPCODCUP). Un filtro de todo el informe deja solo las filas con DETALLE[CUPS] no vacío. Tipo: texto. Valores: Por confirmar. Se usa en: TODO EL INFORME › Filtro del informe; Página 1 › Tabla «FECHA INGRESO».
- **DETALLE[DESCRIPCION]**: Descripción del cargo: descripción corta del producto (INNPRODUC_DW.IPRDESCOR) o descripción del CUPS (DIM_GENSERIPS.SIPDESCUP), según la parte de la consulta. Tipo: texto. Valores: Por confirmar. Se usa en: Página 1 › Tabla «FECHA INGRESO».
- **DETALLE[DOCUMENTO_PACIENTE]**: Número de documento del paciente (GENPACIEN.PACNUMDOC); la tabla lo rotula «CÉDULA». Dato personal: sus valores no se documentan. Tipo: texto. Valores: Por confirmar. Se usa en: Página 1 › Tabla «FECHA INGRESO».
- **DETALLE[FECHA_INGRESO]**: Fecha de ingreso del paciente (ADNINGRESO.AINFECING); la consulta solo carga ingresos desde el 2024-01-01 hasta hoy. Alimenta los segmentadores de año y mes y la primera columna de la tabla. Tipo: fecha. Se usa en: Página 1 › Segmentación de DETALLE[FECHA_INGRESO] (Año); Página 1 › Segmentación de DETALLE[FECHA_INGRESO] (Mes); Página 1 › Tabla «FECHA INGRESO».
- **DETALLE[GEEDESCRI]**: Descripción de la especialidad del cargo (DIM_ESPECIALIDAD.GEEDESCRI, unida por SLNSERPRO.DGNESPECI1). Se rotula «ESPECIALIDAD». Tipo: texto. Valores: Por confirmar. Se usa en: Página 1 › Segmentación de DETALLE[GEEDESCRI]; Página 1 › Tabla «FECHA INGRESO»; Página 1 › Embudo «ESPECIALIDAD».
- **DETALLE[NOMBRE_PACIENTE]**: Nombre completo del paciente (GENPACIEN.GPANOMCOM); la tabla lo rotula «PACIENTE». Dato personal: sus valores no se documentan. Tipo: texto. Valores: Por confirmar. Se usa en: Página 1 › Tabla «FECHA INGRESO».
- **DETALLE[VALOR_TOTAL]**: Cantidad por valor entregado del cargo (SLNSERPRO.SERCANTID * SLNSERPRO.SERVALENT). Se suma como «TOTAL» en la tabla y como «FACTURACIÓN» en el embudo por especialidad y el mapa de árbol por centro de costos. Tipo: decimal. Se usa en: Página 1 › Tabla «FECHA INGRESO»; Página 1 › Embudo «ESPECIALIDAD»; Página 1 › Mapa de árbol «CENTRO DE COSTOS».

## Observaciones
- **CUPS mezcla códigos de producto**: DETALLE[CUPS] y DETALLE[DESCRIPCION] vienen de dos consultas unidas: en una son el código y la descripción del producto (INNPRODUC_DW) y en la otra el CUPS del servicio (DIM_GENSERIPS). Por confirmar con el área si ambos deben mostrarse como «CUPS».
- **Posible duplicado por factura**: DETALLE se une a SLNFACTUR_DW por el ingreso; si un ingreso tiene varias facturas, un mismo cargo puede repetirse (DETALLE[FACTURACOM] distinto) y sumar dos veces en VALOR_TOTAL. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/analisis_de_valor_e_insumos_por_cups.
- **2026-11-30 · v2**: Esqueleto actualizado con el modelo: 9 entradas nuevas y 0 obsoletas.
- **2026-11-30 · v3**: Se completaron desde el PBIP 13 entradas: dónde se usa cada medida y columna, unidades con evidencia (formato o DATEDIFF), origen SQL de las tablas y lo que calculan las columnas derivadas; el significado de negocio sigue por confirmar (fuente: PBIP «Analisis de Valor e Insumos por CUPS»).
