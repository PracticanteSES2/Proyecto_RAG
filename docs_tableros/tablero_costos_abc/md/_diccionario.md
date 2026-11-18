---
tablero: TABLERO COSTOS ABC
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [INFORME_COSTOS]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO COSTOS ABC: qué es cada tabla, medida y columna clave del modelo «TABLERO COSTOS ABC», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **INFORME_COSTOS**: Tabla del modelo en modo Import, con 24 columnas visibles: CODACTI, NOMACTIVIDAD, AREASERVICIOACTIV, CODSERVIPS, CUPS, AREASERVICIOIPS, AÑOCREA, MESCREA, FECHA, ACTIVIDAD, DELTASESCUPS, %DIF, validacion, COSTOVARIACION, ESTIMADOACT, ESTIMADOHIST, COSTOHIST, COSTOPRODUCESTI, COSTOPRODUCSES, COSTOEVITPRODUC, PORCENVARIACOMPRAS, COSTOACTUAL, %VAR, NOM_CUPS. Columnas calculadas: FECHA, ACTIVIDAD, %DIF, validacion, %VAR, NOM_CUPS. Guarda las medidas COSTOS_2024, COSTOS_2025. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: %DIF, %VAR, ACTIVIDAD, AREASERVICIOACTIV, AREASERVICIOIPS, AÑOCREA, CODACTI, CODSERVIPS y 16 más.

## Medidas
- **[COSTOS_2024]**: Medida COSTOS_2024. Calcula el conteo de valores distintos de la columna CODACTI de INFORME_COSTOS, con los filtros de la fórmula. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: INFORME_COSTOS. Cálculo: `CALCULATE( DISTINCTCOUNT(INFORME_COSTOS[CODACTI]), YEAR(INFORME_COSTOS[Fecha]) = 2024 )`. Se usa en: Por confirmar.
- **[COSTOS_2025]**: Medida COSTOS_2025. Calcula el conteo de valores distintos de la columna CODACTI de INFORME_COSTOS, con los filtros de la fórmula. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: INFORME_COSTOS. Cálculo: `CALCULATE( DISTINCTCOUNT(INFORME_COSTOS[CODACTI]), YEAR(INFORME_COSTOS[Fecha]) = 2025 )`. Se usa en: Por confirmar.

## Columnas calculadas
- **INFORME_COSTOS[%DIF]**: Por confirmar. Tipo: decimal. Cálculo: `INFORME_COSTOS[DELTASESCUPS]/INFORME_COSTOS[COSTOACTUAL]`. Se usa en: Por confirmar.
- **INFORME_COSTOS[%VAR]**: Por confirmar. Tipo: decimal. Cálculo: `INFORME_COSTOS[PORCENVARIACOMPRAS]/100`. Se usa en: Por confirmar.
- **INFORME_COSTOS[ACTIVIDAD]**: Por confirmar. Tipo: texto. Cálculo: `CONCATENATE(INFORME_COSTOS[CODACTI],CONCATENATE(" - ",INFORME_COSTOS[NOMACTIVIDAD]))`. Se usa en: Por confirmar.
- **INFORME_COSTOS[FECHA]**: Por confirmar. Tipo: fecha. Cálculo: `FORMAT(DATE(INFORME_COSTOS[AÑOCREA],INFORME_COSTOS[MESCREA],1),"DD-MM-YYYY")`. Se usa en: Por confirmar.
- **INFORME_COSTOS[NOM_CUPS]**: Por confirmar. Tipo: texto. Cálculo: `CONCATENATE(INFORME_COSTOS[CUPS],CONCATENATE(" - ",INFORME_COSTOS[NOMACTIVIDAD]))`. Se usa en: Por confirmar.
- **INFORME_COSTOS[validacion]**: Por confirmar. Tipo: entero. Cálculo: `IF(INFORME_COSTOS[COSTOACTUAL]>INFORME_COSTOS[COSTOHIST],1,0)`. Se usa en: Por confirmar.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_costos_abc.
