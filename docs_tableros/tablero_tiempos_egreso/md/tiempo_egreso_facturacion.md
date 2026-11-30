---
tablero: TABLERO TIEMPOS EGRESO
pagina: TIEMPO EGRESO FACTURACION
nombre_funcional: Tiempo de egreso por facturación: promedio, total y tendencia mensual
bloque: Histórico
tablas: [CALENDARIO, EGRESO_FACTURACION, HISTORICO, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: 145ec76da618afbb6947
---

# TIEMPO EGRESO FACTURACION

## Propósito
Muestra el promedio de EGRESO_FACTURACION[TIEMPO_FACTURACION], el total [VT_EGRESO_FACTURACION] y la tendencia por año y mes del promedio de HISTORICO[TIEMPO_FACTURACION], con segmentadores de año, mes y servicio. Página oculta en el informe; se llega desde DATOS HISTORICOS.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX: CALENDAR("2025-01-01",TODAY()).
- **EGRESO_FACTURACION**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….
- **HISTORICO**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: IM.HCITIPIND = 5; F.HCFECFOL >= '2025-01-01'; F.HCFECFOL < DATEADD(DAY, 1, CAST(GETDATE() AS DATE)); ….
- **SERVICIOS**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **TIEMPO PROMEDIO**: Promedio de EGRESO_FACTURACION[TIEMPO_FACTURACION]. Unidad: minutos. Cálculo: AVERAGE(EGRESO_FACTURACION[TIEMPO_FACTURACION]).
- **TOTAL**: Medida [VT_EGRESO_FACTURACION]: calcula el número de filas de HISTORICO, con los filtros de la fórmula. Unidad: conteo de filas. Cálculo: CALENDARIO[VT_EGRESO_FACTURACION]; medida: CALCULATE( COUNTROWS(HISTORICO), FILTER( HISTORICO, NOT ISBLANK(HISTORICO[TIEMPO_FACTURACION]) && HISTORICO[TIEMPO_FACTURACION] >= 0 ) ).
- **TIEMPO EGRESO FACTURACIÓN**: Promedio de HISTORICO[TIEMPO_FACTURACION]. Unidad: minutos. Cálculo: AVERAGE(HISTORICO[TIEMPO_FACTURACION]).

## Visuales
- **Tarjeta TIEMPO PROMEDIO**: Campos: TIEMPO PROMEDIO (AVERAGE(EGRESO_FACTURACION[TIEMPO_FACTURACION])). Filtros: EGRESO_FACTURACION[TIEMPO_FACTURACION] >= 0 y EGRESO_FACTURACION[TIEMPO_FACTURACION] <= 300.
- **Tarjeta TOTAL**: Campos: TOTAL (CALENDARIO[VT_EGRESO_FACTURACION])
- **Gráfico de áreas Date Año**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO EGRESO FACTURACIÓN (AVERAGE(HISTORICO[TIEMPO_FACTURACION])). Filtros: HISTORICO[TIEMPO_FACTURACION] >= 0 y HISTORICO[TIEMPO_FACTURACION] <= 300.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y SERVICIOS[HSUNOMBRE].
- **Botones de navegación**: Un botón lleva a DATOS HISTORICOS.

## Reglas de negocio
- **Filtro de página**: SERVICIOS[HSUNOMBRE] no en ('ATENCION DOMICILIARIA', 'BLOQUEAR', 'BLOQUEAR - AISLAMIENTO NEONATAL', 'BLOQUEAR - CUIDADO BASICO NEONATAL', 'BLOQUEAR - CUIDADO INTENSIVO NEONATAL', 'BLOQUEAR - CUIDADO INTERMEDIO NEONATAL', 'BLOQUEAR - MEDICINA PREPAGADA NORTE', 'BLOQUEAR - UNIDAD DE CUIDADOS INTENSIVOS', 'BLOQUEAR - URGENCIAS OBS SALA 2', 'BLOQUEAR - URGENCIAS OBS SALA 3', 'BLOQUEAR - URGENCIAS OBS SALA 4', 'BLOQUEAR-CUIDADO INTERMEDIO ADULTO', 'BLOQUEAR-UNIDAD POLIVALENTE', 'CAMAS MAL CREADAS EN EL SISTEMA', 'CUIDADO ESPECIAL', 'CUIDADO INTERMEDIO NORTE', 'CUIDADO INTERMEDIO SUR', 'HOSPITALIZACION NEONATOS', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'OBSTETRICIA', 'QUIROFANO', 'SALA AZUL 3 PISO', 'SALA TUCAN', 'UNIDAD DE CUIDADO INTENSIVO', 'UNIDAD NEUROCARDIOVASCULAR', 'URGENCIAS', 'POLIVALENTE', 'URGENCIAS 2 PISO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_TIEMPOS_EGRESO»).
