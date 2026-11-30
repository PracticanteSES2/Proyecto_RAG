---
tablero: TABLERO COSTOS ABC
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [INFORME_COSTOS]
actualizado: 2026-11-30
version: 4
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO COSTOS ABC: qué es cada tabla, medida y columna clave del modelo «TABLERO COSTOS ABC», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **INFORME_COSTOS**: Tabla del modelo en modo Import, con 24 columnas visibles: CODACTI, NOMACTIVIDAD, AREASERVICIOACTIV, CODSERVIPS, CUPS, AREASERVICIOIPS, AÑOCREA, MESCREA, FECHA, ACTIVIDAD, DELTASESCUPS, %DIF, validacion, COSTOVARIACION, ESTIMADOACT, ESTIMADOHIST, COSTOHIST, COSTOPRODUCESTI, COSTOPRODUCSES, COSTOEVITPRODUC, PORCENVARIACOMPRAS, COSTOACTUAL, %VAR, NOM_CUPS. Columnas calculadas: FECHA, ACTIVIDAD, %DIF, validacion, %VAR, NOM_CUPS. Guarda las medidas COSTOS_2024, COSTOS_2025. Qué representa cada fila: por confirmar. Origen: consulta `SELECT * FROM planillaUsuario.dbo.VALOR_COSTO_ACTIVIDADES(NULL)` según el Word del propietario (Import). Granularidad: Por confirmar. Columnas principales: %DIF, %VAR, ACTIVIDAD, AREASERVICIOACTIV, AREASERVICIOIPS, AÑOCREA, CODACTI, CODSERVIPS y 16 más.

## Medidas
- **[COSTOS_2024]**: Medida COSTOS_2024. Calcula el conteo de valores distintos de la columna CODACTI de INFORME_COSTOS, con los filtros de la fórmula. Actividades registradas (CODACTI distintos) con fecha en 2024; pese al nombre, no suma costos. Unidad: número de actividades distintas. Tabla: INFORME_COSTOS. Cálculo: `CALCULATE( DISTINCTCOUNT(INFORME_COSTOS[CODACTI]), YEAR(INFORME_COSTOS[Fecha]) = 2024 )`. Se usa en: ningún visual del informe.
- **[COSTOS_2025]**: Medida COSTOS_2025. Calcula el conteo de valores distintos de la columna CODACTI de INFORME_COSTOS, con los filtros de la fórmula. Actividades registradas (CODACTI distintos) con fecha en 2025; pese al nombre, no suma costos. Unidad: número de actividades distintas. Tabla: INFORME_COSTOS. Cálculo: `CALCULATE( DISTINCTCOUNT(INFORME_COSTOS[CODACTI]), YEAR(INFORME_COSTOS[Fecha]) = 2025 )`. Se usa en: ningún visual del informe.

## Columnas calculadas
- **INFORME_COSTOS[%DIF]**: DELTASESCUPS dividido entre COSTOACTUAL, como fracción que el modelo muestra en porcentaje. Tipo: decimal. Cálculo: `INFORME_COSTOS[DELTASESCUPS]/INFORME_COSTOS[COSTOACTUAL]`. Se usa en: ningún visual del informe.
- **INFORME_COSTOS[%VAR]**: Variación de compras mes a mes como fracción que el modelo muestra en porcentaje (PORCENVARIACOMPRAS dividido entre 100); la tabla de detalle la titula «VAR. COMPRAS M/M». Significado de negocio por confirmar. Tipo: decimal. Cálculo: `INFORME_COSTOS[PORCENVARIACOMPRAS]/100`. Se usa en: Página 1 › Tabla «ACTIVIDAD1».
- **INFORME_COSTOS[ACTIVIDAD]**: Código y nombre de la actividad en un solo texto («código - nombre»). Tipo: texto. Cálculo: `CONCATENATE(INFORME_COSTOS[CODACTI],CONCATENATE(" - ",INFORME_COSTOS[NOMACTIVIDAD]))`. Se usa en: Página 1 › Tabla «ACTIVIDAD1»; Página 1 › Segmentación ACTIVIDAD.
- **INFORME_COSTOS[FECHA]**: Primer día del mes de creación, armado con AÑOCREA y MESCREA. Tipo: fecha. Cálculo: `FORMAT(DATE(INFORME_COSTOS[AÑOCREA],INFORME_COSTOS[MESCREA],1),"DD-MM-YYYY")`. Se usa en: Página 1 › Gráfico de líneas «ACTIVIDADES REGISTRADAS POR MES» (mes en el eje y año como serie).
- **INFORME_COSTOS[NOM_CUPS]**: Código CUPS y nombre de la actividad en un solo texto («CUPS - nombre»). Tipo: texto. Cálculo: `CONCATENATE(INFORME_COSTOS[CUPS],CONCATENATE(" - ",INFORME_COSTOS[NOMACTIVIDAD]))`. Se usa en: Página 1 › Segmentación CUPS.
- **INFORME_COSTOS[validacion]**: Vale 1 si COSTOACTUAL es mayor que COSTOHIST y 0 si no. Tipo: entero. Cálculo: `IF(INFORME_COSTOS[COSTOACTUAL]>INFORME_COSTOS[COSTOHIST],1,0)`. Se usa en: ningún visual del informe.

## Columnas clave
- **INFORME_COSTOS[AREASERVICIOACTIV]**: Centro de costos de la actividad; la segmentación se titula «CENTRO DE COSTOS» y el Word la llama centro de costos. Tipo: texto. Valores: Por confirmar. Se usa en: Página 1 › Segmentación CENTRO DE COSTOS.
- **INFORME_COSTOS[AREASERVICIOIPS]**: Área de servicio IPS de la actividad; la segmentación «AREA SERVICIO IPS» oculta las áreas cuyo nombre contiene «BLOQUEADO». Tipo: texto. Valores: Por confirmar. Se usa en: Página 1 › Segmentación AREA SERVICIO IPS.
- **INFORME_COSTOS[CODACTI]**: Código de la actividad; su conteo distinto es ACTIVIDADES REGISTRADAS. Tipo: texto. Valores: un código por actividad. Se usa en: Página 1 › Tarjeta «ACTIVIDADES REGISTRADAS»; Página 1 › Gráfico de líneas «ACTIVIDADES REGISTRADAS POR MES»; las medidas [COSTOS_2024], [COSTOS_2025].
- **INFORME_COSTOS[CODSERVIPS]**: Servicio IPS de la actividad; la tabla de detalle lo titula «SERVICIO IPS». Tipo: texto. Valores: códigos de servicio IPS. Se usa en: Página 1 › Tabla «ACTIVIDAD1».
- **INFORME_COSTOS[COSTOEVITPRODUC]**: Valor en pesos (formato $ del modelo). La tabla de detalle lo titula «AHORRO REUSO SES»; significado de negocio por confirmar. Tipo: decimal. Se usa en: Página 1 › Tabla «ACTIVIDAD1».
- **INFORME_COSTOS[COSTOHIST]**: Valor en pesos (formato $ del modelo). La tabla de detalle lo titula «COSTO»; significado de negocio por confirmar. Tipo: decimal. Se usa en: Página 1 › Tabla «ACTIVIDAD1».
- **INFORME_COSTOS[COSTOPRODUCESTI]**: Valor en pesos (formato $ del modelo). La tabla de detalle lo titula «COSTO APROV. PROD.»; significado de negocio por confirmar. Tipo: decimal. Se usa en: Página 1 › Tabla «ACTIVIDAD1».
- **INFORME_COSTOS[COSTOPRODUCSES]**: Valor en pesos (formato $ del modelo). La tabla de detalle lo titula «COSTO PRODUCTO SES»; significado de negocio por confirmar. Tipo: decimal. Se usa en: Página 1 › Tabla «ACTIVIDAD1».
- **INFORME_COSTOS[COSTOVARIACION]**: Valor en pesos (formato $ del modelo). La tabla de detalle lo titula «COSTO VARIABLE»; significado de negocio por confirmar. Tipo: decimal. Se usa en: Página 1 › Tabla «ACTIVIDAD1».
- **INFORME_COSTOS[CUPS]**: Código CUPS (Clasificación Única de Procedimientos en Salud) de la actividad. Tipo: texto. Valores: códigos CUPS. Se usa en: Página 1 › Tabla «ACTIVIDAD1».
- **INFORME_COSTOS[DELTASESCUPS]**: Valor en pesos (formato $ del modelo). La tabla de detalle lo titula «DELTA SES CUPS»; significado de negocio por confirmar. Tipo: decimal. Se usa en: Página 1 › Tabla «ACTIVIDAD1».

## Observaciones
- **Informe PBIP**: El informe está guardado como PBIP en tableros/TABLERO COSTOS ABC (con modelo semántico); `diccionario.carpeta_pbip` lo reconoce y el esqueleto se regenera sin pasos manuales.
- **Fecha en texto**: INFORME_COSTOS[FECHA] se construye con FORMAT (devuelve texto «DD-MM-YYYY»); el modelo la tipa como fecha y el gráfico mensual usa su jerarquía de año y mes.

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_costos_abc.
- **2026-11-30 · v2**: Esqueleto actualizado con el modelo: 11 entradas nuevas y 0 obsoletas.
- **2026-11-30 · v3**: Origen, «Se usa en» y descripciones de columnas completados (fuente: Word «1 Documentacion Tablero Costos ABC.docx» / PBIP «TABLERO COSTOS ABC.pbix»).
- **2026-11-30 · v4**: Unidades de las columnas de costo (pesos) y porcentajes tomadas del modelo; observación del .pbix reemplazada (fuente: PBIP «TABLERO COSTOS ABC.pbip», con modelo).
