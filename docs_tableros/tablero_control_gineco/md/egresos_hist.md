---
tablero: TABLERO CONTROL GINECO
pagina: EGRESOS_HIST
nombre_funcional: Egresos históricos de obstetricia: egresos mensuales y tiempo promedio para el egreso
bloque: Histórico
tablas: [CALENDARIO, HISTORICO_EGRESOS]
actualizado: 2026-11-30
version: 2
id_pagina: 632879329111e0990278
---

# EGRESOS_HIST

## Propósito
Muestra por mes y año los egresos del subgrupo OBSTETRICIA y el tiempo promedio del folio de salida a la orden de salida (en minutos), sin los tiempos marcados como no válidos (VALIDADOR = -1). Página oculta en el informe; se llega desde DATOS HISTORICOS.

## Fuentes de datos
- **CALENDARIO**: Calendario diario del 01/01/2024 a hoy; filtra las tablas históricas por su FECHA. Tabla calculada con DAX: CALENDAR("2024-01-01",TODAY())
- **HISTORICO_EGRESOS**: Órdenes de salida no anuladas desde el 01/01/2025 (AINURGCON = 0) de todas las unidades, con subgrupo, tiempos en minutos y el validador de tiempos de egreso (-1 si son de 0 o menos o de más de 720 minutos). Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….

## Indicadores
- **EGRESOS**: Egresos: ingresos distintos con orden de salida. Unidad: egresos. Cálculo: DISTINCTCOUNT(HISTORICO_EGRESOS[INGRESO])
- **TIEMPO PARA EL EGRESO**: Promedio de los minutos entre el folio de salida y la orden de salida. Unidad: minutos. Cálculo: AVERAGE(HISTORICO_EGRESOS[TIEMPO_EGRESO_OK])

## Visuales
- **Gráfico combinado de líneas y columnas Date Mes**: Campos: Date Mes (CALENDARIO[Date] (Mes)), Date Año (CALENDARIO[Date] (Año)), EGRESOS (DISTINCTCOUNT(HISTORICO_EGRESOS[INGRESO])), TIEMPO PARA EL EGRESO (AVERAGE(HISTORICO_EGRESOS[TIEMPO_EGRESO_OK])). Filtros: HISTORICO_EGRESOS[SUBGRUPO] = 'OBSTETRICIA'; HISTORICO_EGRESOS[VALIDADOR] ≠ -1.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y CALENDARIO[Date] (Día)
- **Botones de navegación**: Un botón lleva a DATOS HISTORICOS.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
