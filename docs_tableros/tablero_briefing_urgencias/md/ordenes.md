---
tablero: TABLERO BRIEFING URGENCIAS
pagina: ORDENES
nombre_funcional: Órdenes de hospitalización y de salida pendientes en urgencias
bloque: Día
tablas: [ORDENES_HOSPITALIZACION, ORDENES_SALIDA]
actualizado: 2026-11-30
version: 2
id_pagina: cb3cf0e5f45e47bf16e1
---

# ORDENES

## Propósito
Lista los pacientes con orden de hospitalización (aseguradora, tiempo de espera en horas y última especialidad consultada) y los pacientes con orden de salida de menos de 24 horas (EPS y tiempo de espera de egreso en minutos), con su distribución por aseguradora, especialidad y EPS. Página visible del informe.

## Fuentes de datos
- **ORDENES_HOSPITALIZACION**: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: AA.ADNINGRESO=B.OID; AA.GENARESER IN (2); AA.GENESPECI IS NOT NULL; ….
- **ORDENES_SALIDA**: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: hcitipind in (5,6); fol.genareser=2; OIDSERVICIO = 16; ….

## Indicadores
- **PACIENTES**: Conteo de valores distintos de ORDENES_HOSPITALIZACION[DOCUMENTO]. Unidad: conteo. Cálculo: DISTINCTCOUNT(ORDENES_HOSPITALIZACION[DOCUMENTO]).
- **PACIENTES (2)**: Conteo de valores distintos de ORDENES_SALIDA[PACNUMDOC]. Unidad: conteo. Cálculo: DISTINCTCOUNT(ORDENES_SALIDA[PACNUMDOC]).

## Visuales
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (ORDENES_HOSPITALIZACION[DOCUMENTO]), PACIENTE (ORDENES_HOSPITALIZACION[NOMBRE]), ASEGURADORA (ORDENES_HOSPITALIZACION[ASEGURADORA]), TIEMPO_ESPERA (ORDENES_HOSPITALIZACION[TIEMPO_ESPERA]), ULTIMA ESPECIALIDAD CONSULTADA (ORDENES_HOSPITALIZACION[GEEDESCRI]). Filtros: ORDENES_HOSPITALIZACION[NOMBRE] no está vacío.
- **Gráfico circular ASEGURADORA**: Campos: ASEGURADORA (ORDENES_HOSPITALIZACION[ASEGURADORA]), PACIENTES (DISTINCTCOUNT(ORDENES_HOSPITALIZACION[DOCUMENTO]))
- **Gráfico circular ULTIMA ESPECIALIDAD CONSULTADA**: Campos: ULTIMA ESPECIALIDAD CONSULTADA (ORDENES_HOSPITALIZACION[GEEDESCRI]), PACIENTES CON ORDEN HOSPITALIZACION (DISTINCTCOUNT(ORDENES_HOSPITALIZACION[DOCUMENTO]))
- **Tabla DOCUMENTO (2)**: Campos: DOCUMENTO (ORDENES_SALIDA[PACNUMDOC]), PACIENTE (ORDENES_SALIDA[GPANOMCOM]), EPS (ORDENES_SALIDA[GDENOMBRE]), TIEMPO ESPERA EGRESO (ORDENES_SALIDA[TIEMPO_PARA_EGRESO]). Filtros: ORDENES_SALIDA[TIEMPO_PARA_EGRESO] < 1440.
- **Gráfico circular EPS**: Campos: EPS (ORDENES_SALIDA[GDENOMBRE]), PACIENTES (DISTINCTCOUNT(ORDENES_SALIDA[PACNUMDOC]))

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO BRIEFING URGENCIAS»).
