---
tablero: TABLERO CARTERA
pagina: CARTERA X EDADES
nombre_funcional: Cartera por edades de vencimiento por aseguradora
bloque: Histórico
tablas: [CARTERA]
actualizado: 2026-11-30
version: 2
id_pagina: 085c6d296335ba0ff54b
---

# CARTERA X EDADES

## Propósito
Muestra el saldo de cartera por aseguradora (tercero) repartido en franjas: sin vencer, 0-30, 31-60, 61-90, 91-180, 181-360 y más de 360 días, con anticipos, valor inicial y porcentaje de recuperación; además la proporción de facturas radicadas y un mapa de árbol por franja. Se filtra por aseguradora y por particulares o aseguradoras. Página visible del informe.

## Fuentes de datos
- **CARTERA**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **PROPORCIÓN DE FACTURAS RADICADAS**: Medida [PRP_RADICADO]: suma de CARTERA[RADICADOS] (documentos con estado «RADICADO ENTIDAD») dividida entre el número de valores de CARTERA[DOCUMENTO]. Unidad: porcentaje. Cálculo: CARTERA[PRP_RADICADO]; medida: SUM(CARTERA[RADICADOS])/COUNT(CARTERA[DOCUMENTO]).
- **PORCENTAJE DE RECUPERACIÓN**: Medida [%recuperacion]: suma de CARTERA[VALORRADICADO] dividida entre la suma de CARTERA[VLRINIDOCUME] (división directa, sin DIVIDE). Unidad: porcentaje. Cálculo: CARTERA[%recuperacion]; medida: SUM(CARTERA[VALORRADICADO])/SUM(CARTERA[VLRINIDOCUME]).
- **SALDO**: Suma de CARTERA[TOTAL]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(CARTERA[TOTAL]); CARTERA[TOTAL] es una columna calculada: CARTERA[RANGO 1]+CARTERA[RANGO 2]+CARTERA[RANGO 3]+CARTERA[RANGO 4]+CARTERA[RANGO 5]+CARTERA[RANGO 6]+CARTERA[SIN VENCER].
- **ANTICIPOS**: Suma de CARTERA[ANTICIPOS]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(CARTERA[ANTICIPOS]); CARTERA[ANTICIPOS] es una columna calculada: IF(CARTERA[TIPODOC]=2,CARTERA[SALDOACTUAL],0).
- **VALOR INICIAL**: Suma de CARTERA[VLRINIDOCUME]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(CARTERA[VLRINIDOCUME]).
- **SIN VENCER**: Suma de CARTERA[SIN VENCER]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(CARTERA[SIN VENCER]).
- **0-30 DÍAS**: Suma de CARTERA[RANGO 1]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(CARTERA[RANGO 1]).
- **31-60 DÍAS**: Suma de CARTERA[RANGO 2]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(CARTERA[RANGO 2]).
- **61-90 DÍAS**: Suma de CARTERA[RANGO 3]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(CARTERA[RANGO 3]).
- **91-180 DÍAS**: Suma de CARTERA[RANGO 4]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(CARTERA[RANGO 4]).
- **181-360 DÍAS**: Suma de CARTERA[RANGO 5]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(CARTERA[RANGO 5]).
- **MÁS DE 360 DÍAS**: Suma de CARTERA[RANGO 6]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(CARTERA[RANGO 6]).

## Visuales
- **Tarjeta PROPORCIÓN DE FACTURAS RADICADAS**: Campos: PROPORCIÓN DE FACTURAS RADICADAS (CARTERA[PRP_RADICADO]). Filtros: CARTERA[SALDOACTUAL] > 0.
- **Tarjeta PORCENTAJE DE RECUPERACIÓN**: Campos: PORCENTAJE DE RECUPERACIÓN (CARTERA[%recuperacion])
- **Tabla ASEGURADORA**: Campos: ASEGURADORA (CARTERA[NOMTERCERO]), SALDO (SUM(CARTERA[TOTAL])), ANTICIPOS (SUM(CARTERA[ANTICIPOS])), VALOR INICIAL (SUM(CARTERA[VLRINIDOCUME])), % RECUPERACIÓN (CARTERA[%recuperacion]), SIN VENCER (SUM(CARTERA[SIN VENCER])), 0-30 DÍAS (SUM(CARTERA[RANGO 1])), 31-60 DÍAS (SUM(CARTERA[RANGO 2])), 61-90 DÍAS (SUM(CARTERA[RANGO 3])), 91-180 DÍAS (SUM(CARTERA[RANGO 4])), 181-360 DÍAS (SUM(CARTERA[RANGO 5])), MÁS DE 360 DÍAS (SUM(CARTERA[RANGO 6])), %SALDO TOTAL ((SUM(CARTERA[TOTAL]) / total de SUM(CARTERA[TOTAL])))
- **Mapa de árbol SIN VENCER**: Campos: SIN VENCER (SUM(CARTERA[SIN VENCER])), 0-30 DÍAS (SUM(CARTERA[RANGO 1])), 31-60 DÍAS (SUM(CARTERA[RANGO 2])), 61-90 DÍAS (SUM(CARTERA[RANGO 3])), 91-180 DÍAS (SUM(CARTERA[RANGO 4])), 181-360 DÍAS (SUM(CARTERA[RANGO 5])), MÁS DE 360 DÍAS (SUM(CARTERA[RANGO 6]))
- **Segmentaciones**: Filtran la página por CARTERA[NOMTERCERO] y CARTERA[PARTICULARES].

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO CARTERA»).
