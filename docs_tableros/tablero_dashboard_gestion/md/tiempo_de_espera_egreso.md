---
tablero: DASHBOARD GESTION
pagina: TIEMPO DE ESPERA EGRESO
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [TIEMPO_PARA_EGRESO]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection2fb1abb24393e295a206
---

# TIEMPO DE ESPERA EGRESO

## Propósito
Muestra los visuales Tarjeta EGRESOS HOSPITALARIOS, Tarjeta TIEMPO PROMEDIO PARA EL EGRESO, Tarjeta EGRESOS VÁLIDOS, Tarjeta %MEDIDO, Gráfico de líneas SERVICIO. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **TIEMPO_PARA_EGRESO**: Origen: consulta SQL sobre DIM_ORDEN_SALIDA, DIM_INGRESO, DIM_CAMAS, DIM_UNIDAD, DIM_EGRESO en la base DWSES (Import). Condiciones SQL: Q.ADNINGRES=B.OID; C.ADNINGRESO=B.AINCONSEC; E.OID=1; ….

## Indicadores
- **EGRESOS HOSPITALARIOS**: Calcula el conteo de valores distintos de la columna INGRESO de TIEMPO_PARA_EGRESO. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(TIEMPO_PARA_EGRESO[INGRESO]).
- **TIEMPO PROMEDIO PARA EL EGRESO**: Calcula el promedio de la columna TIEMPO_EGRESO_ENT_HISTORIA de TIEMPO_PARA_EGRESO. Unidad: minutos. Cálculo: AVERAGE(TIEMPO_PARA_EGRESO[TIEMPO_EGRESO_ENT_HISTORIA]); TIEMPO_PARA_EGRESO[TIEMPO_EGRESO_ENT_HISTORIA] es una columna calculada: DATEDIFF(TIEMPO_PARA_EGRESO[FECHAENTREGA],TIEMPO_PARA_EGRESO[FECORDENSALIDADGH],MINUTE).
- **EGRESOS VÁLIDOS**: Calcula la suma de la columna EGRESOS_VALIDOS de TIEMPO_PARA_EGRESO. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(TIEMPO_PARA_EGRESO[EGRESOS_VALIDOS]); TIEMPO_PARA_EGRESO[EGRESOS_VALIDOS] es una columna calculada: IF(TIEMPO_PARA_EGRESO[TiempoMinutos2]<>-1,1,0).
- **%MEDIDO**: Muestra la medida [%MEDIDO]. Calcula la división de la suma de la columna EGRESOS_VALIDOS de TIEMPO_PARA_EGRESO entre la suma de la columna TOTAL de TIEMPO_PARA_EGRESO. Unidad: porcentaje (formato 0.00 %). Cálculo: TIEMPO_PARA_EGRESO[%MEDIDO]; medida: SUM(TIEMPO_PARA_EGRESO[EGRESOS_VALIDOS])/SUM(TIEMPO_PARA_EGRESO[TOTAL]).

## Visuales
- **Tarjeta EGRESOS HOSPITALARIOS**: Campos: EGRESOS HOSPITALARIOS (DISTINCTCOUNT(TIEMPO_PARA_EGRESO[INGRESO]))
- **Tarjeta TIEMPO PROMEDIO PARA EL EGRESO**: Campos: TIEMPO PROMEDIO PARA EL EGRESO (AVERAGE(TIEMPO_PARA_EGRESO[TIEMPO_EGRESO_ENT_HISTORIA])). Filtros: TIEMPO_PARA_EGRESO[TiempoMinutos2] ≠ -1.
- **Tarjeta EGRESOS VÁLIDOS**: Campos: EGRESOS VÁLIDOS (SUM(TIEMPO_PARA_EGRESO[EGRESOS_VALIDOS])). Filtros: TIEMPO_PARA_EGRESO[TiempoMinutos2] ≠ -1.
- **Tarjeta %MEDIDO**: Campos: %MEDIDO (TIEMPO_PARA_EGRESO[%MEDIDO])
- **Gráfico de líneas SERVICIO**: Campos: SERVICIO (TIEMPO_PARA_EGRESO[SUBGRUPO]), TIEMPO PROMEDIO PARA EGRESO (AVERAGE(TIEMPO_PARA_EGRESO[TIEMPO_EGRESO_ENT_HISTORIA])). Filtros: TIEMPO_PARA_EGRESO[TiempoMinutos2] ≠ -1.
- **Segmentaciones**: Filtran la página por TIEMPO_PARA_EGRESO[FECORDENSALIDADGH].
- **Botones de navegación**: Un botón lleva a INICIO, «GENERAL» lleva a el marcador «TEGRESO_GEN» (TIEMPO DE ESPERA EGRESO), «HOSPITALIZACIÓN» lleva a el marcador «TEGRESO_HOSP» (TIEMPO DE ESPERA EGRESO), «SEXTO PISO» lleva a el marcador «TEGRESO_SEXTO» (TIEMPO DE ESPERA EGRESO), «OBSTETRICIA» lleva a el marcador «TEGRESO_OBS» (TIEMPO DE ESPERA EGRESO) y «CUIDADO INTENSIVO» lleva a el marcador «TEGRESO_UCI» (TIEMPO DE ESPERA EGRESO)

## Reglas de negocio
- **Filtro de página**: TIEMPO_PARA_EGRESO[SUBGRUPO] no en ('ATENCION DOMICILIARIA', 'HOSPITALIZACION PARCIAL', 'QUIROFANO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
