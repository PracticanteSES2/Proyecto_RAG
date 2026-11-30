---
tablero: TABLERO TIEMPOS EGRESO
pagina: TIEMPO ENTRE ENFERMERIA Y FACTURACION
nombre_funcional: Tiempo entre la salida de enfermería y el egreso por facturación
bloque: Histórico
tablas: [CALENDARIO, EGRESO_FACTURACION, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: 137b9bff6d25e423ec64
---

# TIEMPO ENTRE ENFERMERIA Y FACTURACION

## Propósito
Muestra el promedio de EGRESO_FACTURACION[TIEMPO_FACTURACION], el porcentaje de válidos [%E_FACTURACION], el total de registros [VT_FACTURACION] y la tendencia por año y mes, con segmentadores de año, mes y servicio. Página oculta en el informe.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX: CALENDAR("2025-01-01",TODAY()).
- **EGRESO_FACTURACION**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….
- **SERVICIOS**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **TIEMPO PROMEDIO**: Promedio de EGRESO_FACTURACION[TIEMPO_FACTURACION]. Unidad: minutos. Cálculo: AVERAGE(EGRESO_FACTURACION[TIEMPO_FACTURACION]).
- **% VALIDOS**: Medida [%E_FACTURACION]: calcula la división de la medida VT_EGRESO_FACTURACION entre el conteo de valores distintos de la columna INGRESO de EGRESO_FACTURACION (0 si el divisor es cero o vacío). Unidad: porcentaje. Cálculo: CALENDARIO[%E_FACTURACION]; medida: DIVIDE( [VT_EGRESO_FACTURACION], DISTINCTCOUNT(EGRESO_FACTURACION[INGRESO]), 0 ).
- **TOTAL RESGISTROS**: Medida [VT_FACTURACION]: calcula el número de filas de EGRESO_FACTURACION, con los filtros de la fórmula. Unidad: conteo de filas. Cálculo: CALENDARIO[VT_FACTURACION]; medida: CALCULATE( COUNTROWS(EGRESO_FACTURACION), FILTER( EGRESO_FACTURACION, NOT ISBLANK(EGRESO_FACTURACION[TIEMPO_FACTURACION]) && EGRESO_FACTURACION[TIEMPO_FACTURACION] >= 0 ) ).

## Visuales
- **Tarjeta TIEMPO PROMEDIO**: Campos: TIEMPO PROMEDIO (AVERAGE(EGRESO_FACTURACION[TIEMPO_FACTURACION])). Filtros: EGRESO_FACTURACION[TIEMPO_FACTURACION] >= 0; EGRESO_FACTURACION[TIEMPO_FACTURACION] >= 0.
- **Tarjeta % VALIDOS**: Campos: % VALIDOS (CALENDARIO[%E_FACTURACION])
- **Tarjeta TOTAL RESGISTROS**: Campos: TOTAL RESGISTROS (CALENDARIO[VT_FACTURACION])
- **Gráfico de áreas TIEMPO ENTRE SALIDA ENFERMERÍA Y EGRESO FACTURACIÓN POR AÑO…**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO ENTRE SALIDA ENFERMERÍA Y EGRESO FACTURACIÓN (AVERAGE(EGRESO_FACTURACION[TIEMPO_FACTURACION])). Filtros: EGRESO_FACTURACION[TIEMPO_FACTURACION] >= 0.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y SERVICIOS[HSUNOMBRE].
- **Botones de navegación**: Un botón lleva a DATOS HISTORICOS.

## Reglas de negocio
- **Filtro de página**: SERVICIOS[HSUNOMBRE] no en ('ATENCION DOMICILIARIA', 'BLOQUEAR', 'BLOQUEAR - AISLAMIENTO NEONATAL', 'BLOQUEAR - CUIDADO BASICO NEONATAL', 'BLOQUEAR - CUIDADO INTENSIVO NEONATAL', 'BLOQUEAR - CUIDADO INTERMEDIO NEONATAL', 'BLOQUEAR - MEDICINA PREPAGADA NORTE', 'BLOQUEAR - UNIDAD DE CUIDADOS INTENSIVOS', 'BLOQUEAR - URGENCIAS OBS SALA 2', 'BLOQUEAR - URGENCIAS OBS SALA 3', 'BLOQUEAR - URGENCIAS OBS SALA 4', 'BLOQUEAR-CUIDADO INTERMEDIO ADULTO', 'BLOQUEAR-UNIDAD POLIVALENTE', 'CAMAS MAL CREADAS EN EL SISTEMA', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'POLIVALENTE', 'QUIROFANO', 'UNIDAD NEUROCARDIOVASCULAR', 'URGENCIAS')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_TIEMPOS_EGRESO»).
