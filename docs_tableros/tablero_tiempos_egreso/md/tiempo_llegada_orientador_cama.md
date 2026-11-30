---
tablero: TABLERO TIEMPOS EGRESO
pagina: TIEMPO LLEGADA ORIENTADOR CAMA
nombre_funcional: Tiempo de llegada del orientador a la cama
bloque: Histórico
tablas: [CALENDARIO, QR_CAMAS, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: 0a486d4ef5f6e4fbe7ea
---

# TIEMPO LLEGADA ORIENTADOR CAMA

## Propósito
Muestra el promedio de QR_CAMAS[TIEMPO_ORIENTADOR_C], el porcentaje [%ORIENTADOR], el total [VT_LLEGA_ORIENTADOR] y la tendencia por año y mes, con segmentadores de año, mes y servicio. Página oculta en el informe.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX: CALENDAR("2025-01-01",TODAY()).
- **QR_CAMAS**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: I.OID=J.TFACTURACION; TFTIPPERFIL IN (1); A.ADNINGRESO IS NOT NULL; ….
- **SERVICIOS**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **TIEMPO PROMEDIO**: Promedio de QR_CAMAS[TIEMPO_ORIENTADOR_C]. Unidad: minutos. Cálculo: AVERAGE(QR_CAMAS[TIEMPO_ORIENTADOR_C]).
- **%ORIENTADOR**: Medida [%ORIENTADOR]: calcula la división de la medida VT_LLEGA_ORIENTADOR entre el conteo de valores distintos de la columna ADNINGRESO de QR_CAMAS (0 si el divisor es cero o vacío). Unidad: porcentaje. Cálculo: CALENDARIO[%ORIENTADOR]; medida: DIVIDE( [VT_LLEGA_ORIENTADOR], DISTINCTCOUNT(QR_CAMAS[ADNINGRESO]), 0 ).
- **TOTAL**: Medida [VT_LLEGA_ORIENTADOR]: calcula el número de filas de QR_CAMAS, con los filtros de la fórmula. Unidad: conteo de filas. Cálculo: CALENDARIO[VT_LLEGA_ORIENTADOR]; medida: CALCULATE( COUNTROWS(QR_CAMAS), FILTER( QR_CAMAS, NOT ISBLANK(QR_CAMAS[TIEMPO_ORIENTADOR_C]) && QR_CAMAS[TIEMPO_ORIENTADOR_C] >= 0 ) ).

## Visuales
- **Tarjeta TIEMPO PROMEDIO**: Campos: TIEMPO PROMEDIO (AVERAGE(QR_CAMAS[TIEMPO_ORIENTADOR_C])). Filtros: QR_CAMAS[TIEMPO_ORIENTADOR_C] >= 0.
- **Tarjeta %ORIENTADOR**: Campos: %ORIENTADOR (CALENDARIO[%ORIENTADOR])
- **Tarjeta TOTAL**: Campos: TOTAL (CALENDARIO[VT_LLEGA_ORIENTADOR])
- **Gráfico de áreas TIEMPO PARA LLEGADA ORIENTADOR CAMA POR AÑO Y MES**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO PARA LLEGADA ORIENTADOR (AVERAGE(QR_CAMAS[TIEMPO_ORIENTADOR_C])). Filtros: CALENDARIO[Date] (Año) no está vacío; QR_CAMAS[TIEMPO_ORIENTADOR_C] >= 0.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y SERVICIOS[HSUNOMBRE].
- **Botones de navegación**: Un botón lleva a DATOS HISTORICOS.

## Reglas de negocio
- **Filtro de página**: SERVICIOS[HSUNOMBRE] no en ('ATENCION DOMICILIARIA', 'BLOQUEAR', 'BLOQUEAR - AISLAMIENTO NEONATAL', 'BLOQUEAR - CUIDADO BASICO NEONATAL', 'BLOQUEAR - CUIDADO INTENSIVO NEONATAL', 'BLOQUEAR - CUIDADO INTERMEDIO NEONATAL', 'BLOQUEAR - MEDICINA PREPAGADA NORTE', 'BLOQUEAR - UNIDAD DE CUIDADOS INTENSIVOS', 'BLOQUEAR - URGENCIAS OBS SALA 2', 'BLOQUEAR - URGENCIAS OBS SALA 3', 'BLOQUEAR - URGENCIAS OBS SALA 4', 'BLOQUEAR-CUIDADO INTERMEDIO ADULTO', 'BLOQUEAR-UNIDAD POLIVALENTE', 'CAMAS MAL CREADAS EN EL SISTEMA', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'POLIVALENTE', 'QUIROFANO', 'UNIDAD NEUROCARDIOVASCULAR', 'URGENCIAS')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_TIEMPOS_EGRESO»).
