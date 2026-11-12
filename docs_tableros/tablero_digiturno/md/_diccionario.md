---
tablero: TABLERO DIGITURNO
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [HISTORICO, TURNOS_DIA]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO DIGITURNO: qué es cada tabla, medida y columna clave del modelo «TABLERO DIGITURNO», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **HISTORICO**: Tabla del modelo en modo Import, con 23 columnas visibles: PREFTURNO, TURNO, DIGITURNO, FECTURNO, FECATENCIONTUR, FECINGRESO, INGRESO, MINUTOS, FACTUTURNO, FACTUINGRESO, LLAMADOTIPO, COLABORADOR, GPANOMCOM, PACNUMDOC, NUM_DIA, DIA_SEMANA, TRAMO_HORA, ORDEN_TRAMO, VALOR_FACTURADO, FACTURACION_LABORATORIO, FACTURACION_IMAGENES, FACTURACION_CONSULTA_AMBULATORIA, FACTURADOR. Columnas calculadas: ORDEN_TRAMO. Guarda las medidas ATENCIONES_2024, ATENCIONES_2025, TIEMPO_REAL_ATENCION. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: COLABORADOR, DIA_SEMANA, DIGITURNO, FACTUINGRESO, FACTURACION_CONSULTA_AMBULATORIA, FACTURACION_IMAGENES, FACTURACION_LABORATORIO, FACTURADOR y 15 más.
- **TURNOS_DIA**: Tabla del modelo en modo DirectQuery, con 14 columnas visibles: PREFTURNO, TURNO, DIGITURNO, FECTURNO, FECATENCIONTUR, FECINGRESO, INGRESO, MINUTOS, FACTUTURNO, FACTUINGRESO, HCLLPERSON, COLABORADOR, ESPERA_TURNO, TIEMPO_ESPERA. Columnas calculadas: ESPERA_TURNO. Guarda las medidas TIEMPO_REAL_MAYOR. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: COLABORADOR, DIGITURNO, ESPERA_TURNO, FACTUINGRESO, FACTUTURNO, FECATENCIONTUR, FECINGRESO, FECTURNO y 6 más.

## Medidas
- **[ATENCIONES_2024]**: Medida ATENCIONES_2024. Calcula el promedio de la columna MINUTOS de HISTORICO, con los filtros de la fórmula. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: HISTORICO. Cálculo: `CALCULATE( AVERAGE(HISTORICO[MINUTOS]), YEAR(HISTORICO[FECTURNO]) = 2024 )`. Se usa en: Por confirmar.
- **[ATENCIONES_2025]**: Medida ATENCIONES_2025. Calcula el promedio de la columna MINUTOS de HISTORICO, con los filtros de la fórmula. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: HISTORICO. Cálculo: `CALCULATE( AVERAGE(HISTORICO[MINUTOS]), YEAR(HISTORICO[FECTURNO]) = 2025 )`. Se usa en: Por confirmar.
- **[TIEMPO_REAL_ATENCION]**: Medida TIEMPO_REAL_ATENCION. Cálculo compuesto con las funciones AVERAGEX, IF, ISBLANK, DATEDIFF y BLANK sobre la tabla HISTORICO. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: HISTORICO. Cálculo: `AVERAGEX( HISTORICO, IF(NOT(ISBLANK(HISTORICO[FECATENCIONTUR])), DATEDIFF(HISTORICO[FECTURNO], HISTORICO[FECATENCIONTUR], MINUTE), BLANK() ) )`. Se usa en: Por confirmar.
- **[TIEMPO_REAL_MAYOR]**: Medida TIEMPO_REAL_MAYOR. Cálculo compuesto con las funciones AVERAGEX, IF, ISBLANK, DATEDIFF y BLANK sobre la tabla TURNOS_DIA. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: TURNOS_DIA. Cálculo: `AVERAGEX( TURNOS_DIA, IF(NOT(ISBLANK(TURNOS_DIA[FECATENCIONTUR])), DATEDIFF(TURNOS_DIA[FECTURNO], TURNOS_DIA[FECATENCIONTUR], MINUTE), BLANK() ) )`. Se usa en: Por confirmar.

## Columnas calculadas
- **HISTORICO[ORDEN_TRAMO]**: Por confirmar. Tipo: entero. Cálculo: `HOUR([FECTURNO])`. Se usa en: Por confirmar.
- **TURNOS_DIA[ESPERA_TURNO]**: Por confirmar. Tipo: entero. Cálculo: `DATEDIFF(TURNOS_DIA[FECTURNO],IF(ISBLANK(TURNOS_DIA[FECATENCIONTUR]),TODAY(),TURNOS_DIA[FECATENCIONTUR]),MINUTE)`. Se usa en: Por confirmar.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_digiturno.
