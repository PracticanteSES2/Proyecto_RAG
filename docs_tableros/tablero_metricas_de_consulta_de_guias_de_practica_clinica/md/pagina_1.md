---
tablero: METRICAS DE CONSULTA DE GUIAS DE PRACTICA CLINICA
pagina: Página 1
nombre_funcional: Consultas a guías de práctica clínica y protocolos de enfermería
bloque: Histórico
tablas: [CONSULTAS]
actualizado: 2026-11-30
version: 2
id_pagina: 1e7b81ffb1c3e1a43070
---

# Página 1

## Propósito
Cuenta las consultas (ejecuciones distintas) al agente de guías médicas y protocolos por mes, por servicio (dependencia del usuario), por cargo y por documento consultado. Se filtra por año y mes de la fecha y por tipo (guías de práctica clínica o protocolos de enfermería). Página visible del informe.

## Fuentes de datos
- **CONSULTAS**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: LTRIM(RTRIM(s.value)) <> ''.

## Indicadores
- **CONSULTAS**: Conteo de valores distintos de CONSULTAS[Oid]. Unidad: conteo de consultas (ejecuciones distintas). Cálculo: DISTINCTCOUNT(CONSULTAS[Oid]).

## Visuales
- **Gráfico de líneas CONSULTAS POR MES**: Campos: FECHA Mes (CONSULTAS[FECHA] (Mes)), FECHA Año (CONSULTAS[FECHA] (Año)), CONSULTAS (DISTINCTCOUNT(CONSULTAS[Oid]))
- **Gráfico de columnas agrupadas CONSULTAS POR SERVICIO**: Campos: SERVICIO (CONSULTAS[GDPNOMBRE]), CONSULTAS (DISTINCTCOUNT(CONSULTAS[Oid]))
- **Gráfico circular CONSULTAS POR CARGO**: Campos: CARGO (CONSULTAS[carnombre]), CONSULTAS (DISTINCTCOUNT(CONSULTAS[Oid]))
- **Gráfico de barras agrupadas DOCUMENTOS CONSULTADOS**: Campos: DOCUMENTO (CONSULTAS[documentoIndividual]), CONSULTAS (DISTINCTCOUNT(CONSULTAS[Oid]))
- **Segmentaciones**: Filtran la página por CONSULTAS[FECHA] (Año), CONSULTAS[FECHA] (Mes) y CONSULTAS[TIPO].

## Reglas de negocio
- **Filtro de página**: CONSULTAS[documentoIndividual] ≠ 'undefined'.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «Metricas de Consulta de Guias de practica clinica»).
