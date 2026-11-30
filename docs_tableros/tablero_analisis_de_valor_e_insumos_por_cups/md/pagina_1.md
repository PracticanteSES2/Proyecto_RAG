---
tablero: ANALISIS DE VALOR E INSUMOS POR CUPS
pagina: Página 1
nombre_funcional: Detalle y valor de servicios e insumos por CUPS, especialidad y centro de costos
bloque: Histórico
tablas: [DETALLE]
actualizado: 2026-11-30
version: 2
id_pagina: 3a0b40dcd6c8e19206ae
---

# Página 1

## Propósito
Lista por ingreso los servicios e insumos cargados (fecha de ingreso, consecutivo, paciente, CUPS, descripción, especialidad, centro de costos y valor total) y muestra la facturación por especialidad (embudo con Top N) y por centro de costos (mapa de árbol). Se filtra por año y mes de la fecha de ingreso, centro de costos y especialidad. Página visible del informe.

## Fuentes de datos
- **DETALLE**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: SLNORDSER.SOSESTADO <> '2'; SLNSERPRO.SERMEDICA = '0'; CAST(ADNINGRESO.AINFECING AS DATE) BETWEEN '2024-01-01' AND CAST(GETDATE() AS DATE).

## Indicadores
- **TOTAL**: Suma de DETALLE[VALOR_TOTAL]. Unidad: moneda ($, según el formato de la columna). Cálculo: SUM(DETALLE[VALOR_TOTAL]).

## Visuales
- **Tabla FECHA INGRESO**: Campos: FECHA INGRESO (DETALLE[FECHA_INGRESO]), INGRESO (DETALLE[CONSECUTIVO]), CÉDULA (DETALLE[DOCUMENTO_PACIENTE]), PACIENTE (DETALLE[NOMBRE_PACIENTE]), CUPS (DETALLE[CUPS]), DESCRIPCION (DETALLE[DESCRIPCION]), ESPECIALIDAD (DETALLE[GEEDESCRI]), CENTRO COSTOS (DETALLE[CCNOMBRE]), TOTAL (SUM(DETALLE[VALOR_TOTAL]))
- **Embudo ESPECIALIDAD**: Campos: ESPECIALIDAD (DETALLE[GEEDESCRI]), FACTURACIÓN (SUM(DETALLE[VALOR_TOTAL])). Filtros: Top N sobre DETALLE[GEEDESCRI].
- **Mapa de árbol CENTRO DE COSTOS**: Campos: CENTRO DE COSTOS (DETALLE[CCNOMBRE]), FACTURACIÓN (SUM(DETALLE[VALOR_TOTAL]))
- **Segmentaciones**: Filtran la página por DETALLE[FECHA_INGRESO] (Año), DETALLE[FECHA_INGRESO] (Mes), DETALLE[CCNOMBRE] y DETALLE[GEEDESCRI].

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «Analisis de Valor e Insumos por CUPS»).
