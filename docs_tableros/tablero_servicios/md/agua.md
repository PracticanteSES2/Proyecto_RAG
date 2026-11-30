---
tablero: TABLERO SERVICIOS
pagina: AGUA
nombre_funcional: Consumo y valor de las facturas de agua
bloque: Histórico
tablas: [FACT_SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: c45ad4f497ee04204aa5
---

# AGUA

## Propósito
Muestra por factura y mes el consumo de agua, el consumo promedio por día, el valor total y el valor por m³, la tendencia mensual del consumo por factura y el valor por factura. Se filtra por año y mes de la fecha final de la factura. Página visible del informe; se llega desde LUZ y GAS.

## Fuentes de datos
- **FACT_SERVICIOS**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **CONSUMO**: Suma de FACT_SERVICIOS[Consumo]. Unidad: m³ (según los rótulos de la página). Cálculo: SUM(FACT_SERVICIOS[Consumo]).
- **CONSUMO M3 DÍA**: Suma de FACT_SERVICIOS[CONSUMO_PROMEDIO_DIA]. Unidad: m³ por día (según el rótulo). Cálculo: SUM(FACT_SERVICIOS[CONSUMO_PROMEDIO_DIA]); FACT_SERVICIOS[CONSUMO_PROMEDIO_DIA] es una columna calculada: FACT_SERVICIOS[Consumo]/FACT_SERVICIOS[DIAS_MES].
- **VALOR**: Suma de FACT_SERVICIOS[VLR_TOTAL]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(FACT_SERVICIOS[VLR_TOTAL]); FACT_SERVICIOS[VLR_TOTAL] es una columna calculada: FACT_SERVICIOS[Valor]+FACT_SERVICIOS[ValorEmas].
- **$/M3**: Suma de FACT_SERVICIOS[PROP_CONSUMO]. Unidad: $ por m³ (según el rótulo; ver observación del diccionario sobre ConsumoTotalMes). Cálculo: SUM(FACT_SERVICIOS[PROP_CONSUMO]); FACT_SERVICIOS[PROP_CONSUMO] es una columna calculada: FACT_SERVICIOS[VLR_TOTAL]/FACT_SERVICIOS[ConsumoTotalMes].
- **VALOR (2)**: Suma de FACT_SERVICIOS[Valor]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(FACT_SERVICIOS[Valor]).

## Visuales
- **Cuadro de texto AGUA**: Texto: «AGUA»
- **Matriz FACTURA**: Campos: FACTURA (FACT_SERVICIOS[EtiquetaFacturaPersonalizada]), MES (FACT_SERVICIOS[Mes]), CONSUMO (SUM(FACT_SERVICIOS[Consumo])), CONSUMO M3 DÍA (SUM(FACT_SERVICIOS[CONSUMO_PROMEDIO_DIA])), VALOR (SUM(FACT_SERVICIOS[VLR_TOTAL])), $/M3 (SUM(FACT_SERVICIOS[PROP_CONSUMO])). Filtros: FACT_SERVICIOS[TipoFactura] = 1.
- **Gráfico de líneas FechaFin Mes**: Campos: FechaFin Mes (FACT_SERVICIOS[FechaFin] (Mes)), EtiquetaFacturaPersonalizada (FACT_SERVICIOS[EtiquetaFacturaPersonalizada]), CONSUMO TOTAL (SUM(FACT_SERVICIOS[Consumo])). Filtros: FACT_SERVICIOS[SERVICIO] no está vacío; FACT_SERVICIOS[SERVICIO] = 'AGUA'.
- **Gráfico circular VALOR**: Campos: VALOR (SUM(FACT_SERVICIOS[Valor]))
- **Segmentaciones**: Filtran la página por FACT_SERVICIOS[FechaFin] (Año) y FACT_SERVICIOS[FechaFin] (Mes)
- **Botones de navegación**: «LUZ» lleva a LUZ y «GAS» lleva a GAS.

## Reglas de negocio
- **Filtro de página**: FACT_SERVICIOS[SERVICIO] = 'AGUA'.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_SERVICIOS»).
