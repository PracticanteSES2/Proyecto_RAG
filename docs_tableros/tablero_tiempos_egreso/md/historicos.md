---
tablero: TABLERO TIEMPOS EGRESO
pagina: HISTORICOS
nombre_funcional: Tendencia mensual de los tiempos de egreso por etapa
bloque: Histórico
tablas: [CALENDARIO, HISTORICO, SALIDA_ENFERMERIA, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: b0bb78fc96d29950d044
---

# HISTORICOS

## Propósito
Muestra en gráficos de áreas por año y mes el promedio histórico de HISTORICO[TIEMPO_ENFERMERIA], HISTORICO[TIEMPO_FACTURACION], HISTORICO[TIEMPO_RETIRO] y HISTORICO[TIEMPO_ORIENTADOR], con segmentadores de año, mes y servicio. Página oculta en el informe.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX: CALENDAR("2025-01-01",TODAY()).
- **HISTORICO**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: IM.HCITIPIND = 5; F.HCFECFOL >= '2025-01-01'; F.HCFECFOL < DATEADD(DAY, 1, CAST(GETDATE() AS DATE)); ….
- **SALIDA_ENFERMERIA**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: IM.HCITIPIND = 5; F.HCFECFOL >= '2025-01-01'; F.HCFECFOL < DATEADD(DAY, 1, CAST(GETDATE() AS DATE)); ….
- **SERVICIOS**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **TIEMPO EGRESO ENFERMERIA**: Promedio de HISTORICO[TIEMPO_ENFERMERIA]. Unidad: horas. Cálculo: AVERAGE(HISTORICO[TIEMPO_ENFERMERIA]).
- **TIEMPO EGRESO FACTURACIÓN**: Promedio de HISTORICO[TIEMPO_FACTURACION]. Unidad: minutos. Cálculo: AVERAGE(HISTORICO[TIEMPO_FACTURACION]).
- **TIEMPO RETIRO DE INVASIVOS**: Promedio de HISTORICO[TIEMPO_RETIRO]. Unidad: minutos. Cálculo: AVERAGE(HISTORICO[TIEMPO_RETIRO]).
- **TIEMPO LLEGADA ORIENTADOR**: Promedio de HISTORICO[TIEMPO_ORIENTADOR]. Unidad: minutos. Cálculo: AVERAGE(HISTORICO[TIEMPO_ORIENTADOR]).

## Visuales
- **Gráfico de áreas Date Año**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO EGRESO ENFERMERIA (AVERAGE(HISTORICO[TIEMPO_ENFERMERIA])). Filtros: AVERAGE(SALIDA_ENFERMERIA[MINUTOS_DIF]) >= 0; HISTORICO[TIEMPO_ENFERMERIA] >= 0.
- **Gráfico de áreas Date Año (2)**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO EGRESO FACTURACIÓN (AVERAGE(HISTORICO[TIEMPO_FACTURACION])). Filtros: HISTORICO[TIEMPO_FACTURACION] >= 0 y HISTORICO[TIEMPO_FACTURACION] <= 300.
- **Gráfico de áreas Date Año (3)**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO RETIRO DE INVASIVOS (AVERAGE(HISTORICO[TIEMPO_RETIRO])). Filtros: CALENDARIO[Date] (Año) no está vacío; HISTORICO[TIEMPO_RETIRO] >= 0 y HISTORICO[TIEMPO_RETIRO] <= 480.
- **Gráfico de áreas Date Año (4)**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO LLEGADA ORIENTADOR (AVERAGE(HISTORICO[TIEMPO_ORIENTADOR])). Filtros: CALENDARIO[Date] (Año) no está vacío; HISTORICO[HSUNOMBRE] no en ('ATENCION DOMICILIARIA', 'HOSPITALIZACION PARCIAL', 'QUIROFANO', 'URGENCIAS'); HISTORICO[TIEMPO_ORIENTADOR] >= 0.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y HISTORICO[HSUNOMBRE].
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_TIEMPOS_EGRESO»).
