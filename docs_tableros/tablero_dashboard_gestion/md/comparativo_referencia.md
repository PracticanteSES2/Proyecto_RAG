---
tablero: DASHBOARD GESTION
pagina: COMPARATIVO REFERENCIA
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAUSAS, DIM_ESTADOS_ACEPTACION, DIM_UNIDAD, FACT_REFERENCIA]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectione764f26fbd3fd31bebb0
---

# COMPARATIVO REFERENCIA

## Propósito
Muestra los visuales Tarjeta CANTIDAD DE SOLICITUDES, Tarjeta CANTIDAD ACEPTADOS, Medidor %ACEPTACIÓN, Embudo SERVICIO. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde REFERENCIA.

## Fuentes de datos
- **DIM_CAUSAS**: Origen: consulta SQL sobre DIM_CAUSAS en la base DWSES (Import).
- **DIM_ESTADOS_ACEPTACION**: Origen: consulta SQL sobre DIM_ESTADOS_ACEPTACION en la base DWSES (Import).
- **DIM_UNIDAD**: Origen: consulta SQL sobre DIM_UNIDAD en la base DWSES (Import).
- **FACT_REFERENCIA**: Origen: consulta SQL sobre fact_referencia en la base DWSES (Import).

## Indicadores
- **CANTIDAD DE SOLICITUDES**: Calcula el conteo de valores de la columna OID de FACT_REFERENCIA. Unidad: cantidad (conteo). Cálculo: COUNT(FACT_REFERENCIA[OID]).
- **%ACEPTACIÓN**: Muestra la medida [%ACEPTACION]. Calcula la división de la suma de la columna ACEPTADO de FACT_REFERENCIA entre el conteo de valores de la columna OID de FACT_REFERENCIA. Unidad: porcentaje (formato 0.00 %). Cálculo: FACT_REFERENCIA[%ACEPTACION]; medida: SUM(FACT_REFERENCIA[ACEPTADO])/COUNT(FACT_REFERENCIA[OID]).
- **CANTIDAD**: Calcula el conteo de valores distintos de la columna OID de FACT_REFERENCIA. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(FACT_REFERENCIA[OID]).

## Visuales
- **Tarjeta CANTIDAD DE SOLICITUDES**: Campos: CANTIDAD DE SOLICITUDES (COUNT(FACT_REFERENCIA[OID]))
- **Tarjeta CANTIDAD ACEPTADOS**: Campos: CANTIDAD ACEPTADOS (COUNT(FACT_REFERENCIA[OID])). Filtros: DIM_ESTADOS_ACEPTACION[NOMBRE] en ('Aceptado', 'Con Ingreso', 'Es Urgencia Vital', 'Tramite Por SES')
- **Medidor %ACEPTACIÓN**: Campos: %ACEPTACIÓN (FACT_REFERENCIA[%ACEPTACION])
- **Embudo SERVICIO**: Campos: SERVICIO (DIM_UNIDAD[HSUNOMBRE]), CANTIDAD (DISTINCTCOUNT(FACT_REFERENCIA[OID]))
- **Segmentaciones**: Filtran la página por DIM_CAUSAS[NOMBRE].
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Filtro de página**: FACT_REFERENCIA[FECHALLAM] entre el día de ahora + 1 día(s) - 30 día(s) y hoy.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
