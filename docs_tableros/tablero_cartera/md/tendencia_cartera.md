---
tablero: TABLERO CARTERA
pagina: TENDENCIA CARTERA
nombre_funcional: Tendencia de la cartera por año y mes del documento
bloque: Histórico
tablas: [CARTERA]
actualizado: 2026-11-30
version: 2
id_pagina: cc127bf6ba0969c9810d
---

# TENDENCIA CARTERA

## Propósito
Muestra la suma de CARTERA[TOTAL] por año y mes de la fecha del documento, filtrable por aseguradora y por particulares o aseguradoras. Página visible del informe.

## Fuentes de datos
- **CARTERA**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **CARTERA**: Suma de CARTERA[TOTAL]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(CARTERA[TOTAL]); CARTERA[TOTAL] es una columna calculada: CARTERA[RANGO 1]+CARTERA[RANGO 2]+CARTERA[RANGO 3]+CARTERA[RANGO 4]+CARTERA[RANGO 5]+CARTERA[RANGO 6]+CARTERA[SIN VENCER].

## Visuales
- **Gráfico combinado de líneas y columnas FECHADOCUMENTO Año**: Campos: FECHADOCUMENTO Año (CARTERA[FECHADOCUMENTO] (Año)), FECHADOCUMENTO Mes (CARTERA[FECHADOCUMENTO] (Mes)), CARTERA (SUM(CARTERA[TOTAL]))
- **Segmentaciones**: Filtran la página por CARTERA[NOMTERCERO] y CARTERA[PARTICULARES].

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO CARTERA»).
