---
tablero: MAESTRO DE TARIFAS
pagina: DESVIACION
nombre_funcional: Desviación de las tarifas de cada asegurador frente a la tarifa de referencia
bloque: Histórico
tablas: [CALENDARIO, DIM_MANUAL, DIM_SERVICIO, Medidas]
actualizado: 2026-11-30
version: 2
id_pagina: dccac1a3d9419100c484
---

# DESVIACION

## Propósito
Mide las diferencias o desviaciones entre las tarifas negociadas con los diferentes aseguradores y una tarifa de referencia: la mediana de cada grupo de planes (Nueva EPS, Sura y Fomag; Colsanitas y Suramericana; ofertas mercantiles PCG y PAS). Se llega desde INICIO. Página oculta en el informe;

## Fuentes de datos
- **CALENDARIO**: Calendario de fechas desde 2026-01-01 hasta hoy; filtra FRECUENCIA por fecha. Tabla calculada con DAX: CALENDAR("2026-01-01",TODAY())
- **DIM_MANUAL**: Dimensión de manuales tarifarios: un manual por fila. Tabla en Import con consulta SQL a la base DWSES.
- **DIM_SERVICIO**: Servicios IPS activos (GENSERIPS con SIPESTADO = '1'): OID, código de tarifa, CUPS, nombre del servicio (el primero por código), nombre original, descripción CUPS y tipo de servicio; descarta los códigos repetidos con espacios al inicio cuando existe el código limpio y no están en ningún plan (consulta 2 del Word). Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: SER.SIPESTADO = '1'; NOT ( SER.SIPCODIGO <> LTRIM(SER.SIPCODIGO) AND EXISTS ( SELECT 1 FROM DGempres10..GENSERIPS G WITH (NOLOCK) WHERE G.SI…; G.SIPESTADO = '1'; ….
- **Medidas**: Tabla auxiliar que agrupa las medidas del tablero. Tabla calculada con DAX: ROW("Column1", 0)

## Indicadores
- **MEDIANA NUEVA EPS-SURA-FOMAG**: Mediana de las tarifas de Nueva EPS contributivo y subsidiado, EPS Sura contributivo y subsidiado y Fomag para el servicio, contando solo valores numéricos mayores que 1; necesita al menos dos tarifas. Es la tarifa de referencia de la página DESVIACION. Cálculo: Medidas[Mediana Promedio Tarifa]; medida: VAR ct = SELECTEDVALUE(DIM_SERVICIO[COD_TARIFA_LIMPIO]) VAR v = FILTER(FILTER({ [Eps sura Contributivo], [Eps sura Subsidiado], [Nueva eps Contributivo], [Nueva eps Subsidiado], [Fomag] }, ISNUMBER([….
- **MEDIANA COLSANITAS - SURAMERICANA**: Mediana de las tarifas de Suramericana hospitalario, Suramericana ambulatorio y Colsanitas para el servicio, contando solo valores numéricos mayores que 1; necesita al menos dos tarifas. Es la tarifa de referencia de la página DESVIACION. Cálculo: Medidas[Mediana Suramericana Colsanitas]; medida: VAR ct = SELECTEDVALUE(DIM_SERVICIO[COD_TARIFA_LIMPIO]) VAR v = FILTER(FILTER({ [Suramericana Hospitalario], [Suramericana Ambulatorio], [Colsanitas] }, ISNUMBER([Value])), [Value] > 1) RETURN IF(NOT….
- **MEDIANA OFERTAS MERCANTILES**: Mediana de las tarifas de PCG y PAS para el servicio, contando solo valores numéricos mayores que 1; necesita al menos dos tarifas. Es la tarifa de referencia de la página DESVIACION. Cálculo: Medidas[Mediana Ofertas Mercantiles]; medida: VAR ct = SELECTEDVALUE(DIM_SERVICIO[COD_TARIFA_LIMPIO]) VAR v = FILTER(FILTER({ [Pcg], [Pas] }, ISNUMBER([Value])), [Value] > 1) RETURN IF(NOT ISBLANK(ct) && COUNTROWS(v) >= 2, MEDIANX(v, [Value]))
- **% DESV NUEVA EPS CONTRIBUTIVO**: Desviación porcentual de la tarifa [Nueva eps Contributivo] frente a [Mediana Promedio Tarifa]: (tarifa − mediana) / mediana. Queda vacía si la tarifa no es numérica o es 1 o menos, o si no hay mediana. Cálculo: Medidas[Desv Nueva EPS Contributivo %]; medida: VAR med = [Mediana Promedio Tarifa] VAR v = [Nueva eps Contributivo] RETURN IF(ISNUMBER(v), IF(v > 1, IF(NOT ISBLANK(med) && med > 0, DIVIDE(v - med, med))))
- **% DESV NUEVA EPS SUBSIDIADO**: Desviación porcentual de la tarifa [Nueva eps Subsidiado] frente a [Mediana Promedio Tarifa]: (tarifa − mediana) / mediana. Queda vacía si la tarifa no es numérica o es 1 o menos, o si no hay mediana. Cálculo: Medidas[Desv Nueva EPS Subsidiado %]; medida: VAR med = [Mediana Promedio Tarifa] VAR v = [Nueva eps Subsidiado] RETURN IF(ISNUMBER(v), IF(v > 1, IF(NOT ISBLANK(med) && med > 0, DIVIDE(v - med, med))))
- **% DESV EPS SURA CONTRIBUTIVO**: Desviación porcentual de la tarifa [Eps sura Contributivo] frente a [Mediana Promedio Tarifa]: (tarifa − mediana) / mediana. Queda vacía si la tarifa no es numérica o es 1 o menos, o si no hay mediana. Cálculo: Medidas[Desv EPS Sura Contributivo %]; medida: VAR med = [Mediana Promedio Tarifa] VAR v = [Eps sura Contributivo] RETURN IF(ISNUMBER(v), IF(v > 1, IF(NOT ISBLANK(med) && med > 0, DIVIDE(v - med, med))))
- **% DESV EPS SURA SUBSIDIADO**: Desviación porcentual de la tarifa [Eps sura Subsidiado] frente a [Mediana Promedio Tarifa]: (tarifa − mediana) / mediana. Queda vacía si la tarifa no es numérica o es 1 o menos, o si no hay mediana. Cálculo: Medidas[Desv EPS Sura Subsidiado %]; medida: VAR med = [Mediana Promedio Tarifa] VAR v = [Eps sura Subsidiado] RETURN IF(ISNUMBER(v), IF(v > 1, IF(NOT ISBLANK(med) && med > 0, DIVIDE(v - med, med))))
- **% DESV FOMAG**: Desviación porcentual de la tarifa [Fomag] frente a [Mediana Promedio Tarifa]: (tarifa − mediana) / mediana. Queda vacía si la tarifa no es numérica o es 1 o menos, o si no hay mediana. Cálculo: Medidas[Desv Fomag %]; medida: VAR med = [Mediana Promedio Tarifa] VAR v = [Fomag] RETURN IF(ISNUMBER(v), IF(v > 1, IF(NOT ISBLANK(med) && med > 0, DIVIDE(v - med, med))))
- **% DESV COLSANITAS**: Desviación porcentual de la tarifa [Colsanitas] frente a [Mediana Suramericana Colsanitas]: (tarifa − mediana) / mediana. Queda vacía si la tarifa no es numérica o es 1 o menos, o si no hay mediana. Cálculo: Medidas[Desv Colsanitas %]; medida: VAR med = [Mediana Suramericana Colsanitas] VAR v = [Colsanitas] RETURN IF(ISNUMBER(v), IF(v > 1, IF(NOT ISBLANK(med) && med > 0, DIVIDE(v - med, med))))
- **% DESV SURAMERICANA AMBULATORIO**: Desviación porcentual de la tarifa [Suramericana Ambulatorio] frente a [Mediana Suramericana Colsanitas]: (tarifa − mediana) / mediana. Queda vacía si la tarifa no es numérica o es 1 o menos, o si no hay mediana. Cálculo: Medidas[Desv Suramericana Ambulatorio %]; medida: VAR med = [Mediana Suramericana Colsanitas] VAR v = [Suramericana Ambulatorio] RETURN IF(ISNUMBER(v), IF(v > 1, IF(NOT ISBLANK(med) && med > 0, DIVIDE(v - med, med))))
- **% DESV SURAMERICANA HOSPITALARIO**: Desviación porcentual de la tarifa [Suramericana Hospitalario] frente a [Mediana Suramericana Colsanitas]: (tarifa − mediana) / mediana. Queda vacía si la tarifa no es numérica o es 1 o menos, o si no hay mediana. Cálculo: Medidas[Desv Suramericana Hospitalario %]; medida: VAR med = [Mediana Suramericana Colsanitas] VAR v = [Suramericana Hospitalario] RETURN IF(ISNUMBER(v), IF(v > 1, IF(NOT ISBLANK(med) && med > 0, DIVIDE(v - med, med))))
- **% DESV PCG**: Desviación porcentual de la tarifa [Pcg] frente a [Mediana Ofertas Mercantiles]: (tarifa − mediana) / mediana. Queda vacía si la tarifa no es numérica o es 1 o menos, o si no hay mediana. Cálculo: Medidas[Desv Pcg %]; medida: VAR med = [Mediana Ofertas Mercantiles] VAR v = [Pcg] RETURN IF(ISNUMBER(v), IF(v > 1, IF(NOT ISBLANK(med) && med > 0, DIVIDE(v - med, med))))
- **% DESV PAS**: Desviación porcentual de la tarifa [Pas] frente a [Mediana Ofertas Mercantiles]: (tarifa − mediana) / mediana. Queda vacía si la tarifa no es numérica o es 1 o menos, o si no hay mediana. Cálculo: Medidas[Desv Pas %]; medida: VAR med = [Mediana Ofertas Mercantiles] VAR v = [Pas] RETURN IF(ISNUMBER(v), IF(v > 1, IF(NOT ISBLANK(med) && med > 0, DIVIDE(v - med, med))))

## Visuales
- **Tabla DESVIACION**: Campos: CUPS (DIM_SERVICIO[CUPS]), COD IPS (DIM_SERVICIO[COD_TARIFA]), DESCRIPCION SES (DIM_SERVICIO[SERVICIO]), MEDIANA NUEVA EPS-SURA-FOMAG (Medidas[Mediana Promedio Tarifa]), MEDIANA COLSANITAS - SURAMERICANA (Medidas[Mediana Suramericana Colsanitas]), MEDIANA OFERTAS MERCANTILES (Medidas[Mediana Ofertas Mercantiles]), % DESV NUEVA EPS CONTRIBUTIVO (Medidas[Desv Nueva EPS Contributivo %]), % DESV NUEVA EPS SUBSIDIADO (Medidas[Desv Nueva EPS Subsidiado %]), % DESV EPS SURA CONTRIBUTIVO (Medidas[Desv EPS Sura Contributivo %]), % DESV EPS SURA SUBSIDIADO (Medidas[Desv EPS Sura Subsidiado %]), % DESV FOMAG (Medidas[Desv Fomag %]), % DESV COLSANITAS (Medidas[Desv Colsanitas %]), % DESV SURAMERICANA AMBULATORIO (Medidas[Desv Suramericana Ambulatorio %]), % DESV SURAMERICANA HOSPITALARIO (Medidas[Desv Suramericana Hospitalario %]), % DESV PCG (Medidas[Desv Pcg %]), % DESV PAS (Medidas[Desv Pas %]). Filtros: DIM_SERVICIO[COD_TARIFA] no está vacío.
- **Segmentaciones**: Filtran la página por DIM_MANUAL[MANUAL_NOMBRE], CALENDARIO[Año], CALENDARIO[Mes] y DIM_SERVICIO[COD_IPS_DESCRIPCION].
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, fuentes e indicadores completados (fuente: Word «1 Documentacion Tablero Maestro de Tarifas.docx» / PBIP).
