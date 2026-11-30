---
tablero: TABLERO MEDIDAS DE CONCILIACION
pagina: INICIO
nombre_funcional: Efectividad e interacciones con EFRI por mes y por área
bloque: Histórico
tablas: [Calendario, DATOS_EFRI]
actualizado: 2026-11-30
version: 2
id_pagina: f9031222996f7e267540
---

# INICIO

## Propósito
Muestra el porcentaje de efectividad [%efectividad] de los registros de BotEfri, las interacciones por mes y las interacciones por área (dependencia), con segmentadores de año y mes. Un botón lleva a GESTIONES. Página visible del informe; se llega desde GESTIONES.

## Fuentes de datos
- **Calendario**: Tabla calculada con DAX: CALENDAR(DATE(2025,1,1), TODAY()).
- **DATOS_EFRI**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **% EFECTIVIDAD**: Medida [%efectividad]: suma de DATOS_EFRI[respuestaEfectiva] dividida entre el conteo de DATOS_EFRI[Oid] (división directa, sin DIVIDE). Unidad: porcentaje. Cálculo: DATOS_EFRI[%efectividad]; medida: SUM(DATOS_EFRI[respuestaEfectiva])/ COUNT(DATOS_EFRI[Oid]).
- **INTERACCIONES**: Conteo de DATOS_EFRI[Oid]. Unidad: conteo. Cálculo: COUNT(DATOS_EFRI[Oid]).

## Visuales
- **Visual personalizado (advanceCard) EFECTIVIDAD**: Campos: % EFECTIVIDAD (DATOS_EFRI[%efectividad])
- **Gráfico de líneas INTERACCIONES CON EFRI**: Campos: Date Mes (Calendario[Date] (Mes)), INTERACCIONES (COUNT(DATOS_EFRI[Oid]))
- **Gráfico de barras agrupadas INTERACCIONES POR ÁREA**: Campos: GDPNOMBRE (DATOS_EFRI[GDPNOMBRE]), Recuento de Oid (COUNT(DATOS_EFRI[Oid])). Filtros: DATOS_EFRI[GDPNOMBRE] no está vacío.
- **Segmentaciones**: Filtran la página por Calendario[Date] (Año) y Calendario[Date] (Mes)
- **Botones de navegación**: «GESTIONES» lleva a GESTIONES.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO MEDIDAS DE CONCILIACION»).
