---
tablero: DASHBOARD GESTION
pagina: REFERENCIA
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, DIM_CAUSAS, DIM_ESTADOS_ACEPTACION, FACT_CIRUGIAS_PROGRAMADAS, FACT_REFERENCIA]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection039d75233fd96c013ab3
---

# REFERENCIA

## Propósito
Muestra los visuales Tarjeta CANTIDAD DE SOLICITUDES, Tarjeta CANTIDAD ACEPTADOS, Medidor %ACEPTACIÓN, Gráfico de anillos SOLICITUDES POR ESTADO, Gráfico de anillos CAUSAS DE NO ACEPTACIÓN. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_CAUSAS**: Origen: consulta SQL sobre DIM_CAUSAS en la base DWSES (Import).
- **DIM_ESTADOS_ACEPTACION**: Origen: consulta SQL sobre DIM_ESTADOS_ACEPTACION en la base DWSES (Import).
- **FACT_CIRUGIAS_PROGRAMADAS**: Origen: consulta SQL sobre FACT_CIRUGIAS_PROGRAMADAS en la base DWSES (Import).
- **FACT_REFERENCIA**: Origen: consulta SQL sobre fact_referencia en la base DWSES (Import).

## Indicadores
- **CANTIDAD DE SOLICITUDES**: Calcula el conteo de valores de la columna OID de FACT_REFERENCIA. Unidad: cantidad (conteo). Cálculo: COUNT(FACT_REFERENCIA[OID]).
- **%ACEPTACIÓN**: Muestra la medida [%ACEPTACION]. Calcula la división de la suma de la columna ACEPTADO de FACT_REFERENCIA entre el conteo de valores de la columna OID de FACT_REFERENCIA. Unidad: porcentaje (formato 0.00 %). Cálculo: FACT_REFERENCIA[%ACEPTACION]; medida: SUM(FACT_REFERENCIA[ACEPTADO])/COUNT(FACT_REFERENCIA[OID]).

## Visuales
- **Tarjeta CANTIDAD DE SOLICITUDES**: Campos: CANTIDAD DE SOLICITUDES (COUNT(FACT_REFERENCIA[OID]))
- **Tarjeta CANTIDAD ACEPTADOS**: Campos: CANTIDAD ACEPTADOS (COUNT(FACT_REFERENCIA[OID])). Filtros: DIM_ESTADOS_ACEPTACION[NOMBRE] en ('Aceptado', 'Con Ingreso', 'Es Urgencia Vital', 'Tramite Por SES')
- **Medidor %ACEPTACIÓN**: Campos: %ACEPTACIÓN (FACT_REFERENCIA[%ACEPTACION])
- **Gráfico de anillos SOLICITUDES POR ESTADO**: Campos: ESTADO (DIM_ESTADOS_ACEPTACION[NOMBRE]), CANTIDAD (COUNT(FACT_REFERENCIA[OID]))
- **Gráfico de anillos CAUSAS DE NO ACEPTACIÓN**: Campos: NOMBRE (DIM_CAUSAS[NOMBRE]), Recuento de OID (COUNT(FACT_REFERENCIA[OID]))
- **Botones de navegación**: Un botón lleva a INICIO y «COMPARATIVO POR SERVICIO» lleva a COMPARATIVO REFERENCIA.

## Reglas de negocio
- **Filtro de página**: FACT_REFERENCIA[FECHALLAM] entre el día de ahora + 1 día(s) - 30 día(s) y hoy.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
