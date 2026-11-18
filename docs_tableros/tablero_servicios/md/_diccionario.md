---
tablero: TABLERO SERVICIOS
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [FACT_SERVICIOS]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO SERVICIOS: qué es cada tabla, medida y columna clave del modelo «TABLERO_SERVICIOS», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **FACT_SERVICIOS**: Tabla del modelo en modo Import, con 20 columnas visibles: Oid, TipoFactura, FechaInicio, FechaFin, Consumo, Valor, ValorEmas, OidUsuario, FechaRegistro, SERVICIO, DIAS_MES, CONSUMO_PROMEDIO_DIA, NumeroFactura, TipoFacturaAgua, Mes, IndiceAgua, EtiquetaFacturaPersonalizada, VLR_TOTAL, ConsumoTotalMes, PROP_CONSUMO. Columnas calculadas: SERVICIO, DIAS_MES, CONSUMO_PROMEDIO_DIA, Mes, IndiceAgua, EtiquetaFacturaPersonalizada, VLR_TOTAL, ConsumoTotalMes, PROP_CONSUMO. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Consumo, CONSUMO_PROMEDIO_DIA, ConsumoTotalMes, DIAS_MES, EtiquetaFacturaPersonalizada, FechaFin, FechaInicio, FechaRegistro y 12 más.

## Columnas calculadas
- **FACT_SERVICIOS[CONSUMO_PROMEDIO_DIA]**: Por confirmar. Tipo: decimal. Cálculo: `FACT_SERVICIOS[Consumo]/FACT_SERVICIOS[DIAS_MES]`. Se usa en: Por confirmar.
- **FACT_SERVICIOS[ConsumoTotalMes]**: Por confirmar. Tipo: entero. Cálculo: `CALCULATE( SUM(FACT_SERVICIOS[Consumo]), ALLEXCEPT(FACT_SERVICIOS, FACT_SERVICIOS[Mes]) )`. Se usa en: Por confirmar.
- **FACT_SERVICIOS[DIAS_MES]**: Por confirmar. Tipo: entero. Cálculo: `DAY(EOMONTH(FACT_SERVICIOS[FechaInicio],0))`. Se usa en: Por confirmar.
- **FACT_SERVICIOS[EtiquetaFacturaPersonalizada]**: Por confirmar. Tipo: texto. Cálculo: `SWITCH( TRUE(), FACT_SERVICIOS[NumeroFactura] = 44459, "FACTURA 1 (44459)", FACT_SERVICIOS[NumeroFactura] = 87795, "FACTURA 2 (87795)", FACT_SERVICIOS[NumeroFactura] = 44840, "FACTURA 3 (44840)", "Otro" )`. Se usa en: Por confirmar.
- **FACT_SERVICIOS[IndiceAgua]**: Por confirmar. Tipo: entero. Cálculo: `RANKX( FILTER( FACT_SERVICIOS, FACT_SERVICIOS[Mes] = EARLIER(FACT_SERVICIOS[Mes]) && FACT_SERVICIOS[TipoFactura] = 1 ), FACT_SERVICIOS[NumeroFactura], , ASC )`. Se usa en: Por confirmar.
- **FACT_SERVICIOS[Mes]**: Por confirmar. Tipo: texto. Cálculo: `FORMAT([FechaFin], "MMM-yy")`. Se usa en: Por confirmar.
- **FACT_SERVICIOS[PROP_CONSUMO]**: Por confirmar. Tipo: decimal. Cálculo: `FACT_SERVICIOS[VLR_TOTAL]/FACT_SERVICIOS[ConsumoTotalMes]`. Se usa en: Por confirmar.
- **FACT_SERVICIOS[SERVICIO]**: Por confirmar. Tipo: texto. Cálculo: `IF(FACT_SERVICIOS[TipoFactura]=1, "AGUA",IF(FACT_SERVICIOS[TipoFactura]=2,"LUZ",IF(FACT_SERVICIOS[TipoFactura]=3,"GAS")))`. Se usa en: Por confirmar.
- **FACT_SERVICIOS[VLR_TOTAL]**: Por confirmar. Tipo: entero. Cálculo: `FACT_SERVICIOS[Valor]+FACT_SERVICIOS[ValorEmas]`. Se usa en: Por confirmar.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_servicios.
