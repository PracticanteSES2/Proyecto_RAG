---
tablero: TABLERO SERVICIOS
pagina: LUZ
nombre_funcional: Consumo y valor de las facturas de luz
bloque: Histórico
tablas: [FACT_SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: cb07d43739d95b5ca8d1
---

# LUZ

## Propósito
Lista las facturas de luz (TipoFactura = 2) con su periodo, consumo, valor y consumo promedio por día, y muestra la tendencia mensual del consumo. Se filtra por año y mes de la fecha final de la factura. Página oculta en el informe; se llega desde AGUA y GAS.

## Fuentes de datos
- **FACT_SERVICIOS**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **CONSUMO**: Suma de FACT_SERVICIOS[Consumo]. Unidad: por confirmar. Cálculo: SUM(FACT_SERVICIOS[Consumo]).
- **VALOR**: Suma de FACT_SERVICIOS[Valor]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(FACT_SERVICIOS[Valor]).

## Visuales
- **Cuadro de texto LUZ**: Texto: «LUZ»
- **Tabla DESDE**: Campos: DESDE (FACT_SERVICIOS[FechaInicio]), HASTA (FACT_SERVICIOS[FechaFin]), CONSUMO (SUM(FACT_SERVICIOS[Consumo])), VALOR (SUM(FACT_SERVICIOS[Valor])), PROMEDIO DIA (FACT_SERVICIOS[CONSUMO_PROMEDIO_DIA]). Filtros: FACT_SERVICIOS[TipoFactura] = 2.
- **Gráfico de líneas FechaFin Mes**: Campos: FechaFin Mes (FACT_SERVICIOS[FechaFin] (Mes)), SERVICIO (FACT_SERVICIOS[SERVICIO]), CONSUMO TOTAL (SUM(FACT_SERVICIOS[Consumo])). Filtros: FACT_SERVICIOS[SERVICIO] no está vacío.
- **Segmentaciones**: Filtran la página por FACT_SERVICIOS[FechaFin] (Año) y FACT_SERVICIOS[FechaFin] (Mes)
- **Botones de navegación**: «AGUA» lleva a AGUA y «GAS» lleva a GAS.

## Reglas de negocio
- **Filtro de página**: FACT_SERVICIOS[SERVICIO] = 'LUZ'.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_SERVICIOS»).
