---
tablero: TABLERO TIEMPOS EGRESO
pagina: DATOS EGRESO
nombre_funcional: Totales, porcentaje de válidos y tiempo promedio por etapa del egreso
bloque: Histórico
tablas: [CALENDARIO, HISTORICO, QR_CAMAS, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: 34d1a842ecc844ec75b2
---

# DATOS EGRESO

## Propósito
Muestra, para cada etapa (retiro de invasivos, entrega de historia a facturación, generación de orden de salida y llegada del orientador), el total de registros, el porcentaje de válidos y el tiempo promedio, con segmentadores de año, mes y servicio. Página oculta en el informe.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX: CALENDAR("2025-01-01",TODAY()).
- **HISTORICO**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: IM.HCITIPIND = 5; F.HCFECFOL >= '2025-01-01'; F.HCFECFOL < DATEADD(DAY, 1, CAST(GETDATE() AS DATE)); ….
- **QR_CAMAS**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: I.OID=J.TFACTURACION; TFTIPPERFIL IN (1); A.ADNINGRESO IS NOT NULL; ….
- **SERVICIOS**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **TORAL RETIRO ENVASIVOS**: Medida [VT_RETIRO]: cuenta las filas de HISTORICO con HISTORICO[TIEMPO_RETIRO] no vacío. Unidad: conteo de filas. Cálculo: CALENDARIO[VT_RETIRO]; medida: COUNTROWS( FILTER( HISTORICO, NOT ISBLANK(HISTORICO[TIEMPO_RETIRO]) ) ).
- **VALIDOS**: Medida [%RETIRO]: calcula la división de la medida VT_RETIRO entre el conteo de valores distintos de la columna AINCONSEC de HISTORICO (0 si el divisor es cero o vacío). Unidad: porcentaje. Cálculo: CALENDARIO[%RETIRO]; medida: DIVIDE( [VT_RETIRO], DISTINCTCOUNT(HISTORICO[AINCONSEC]), 0 ).
- **TIEMPO PROMEDIO**: Promedio de HISTORICO[TIEMPO_RETIRO]. Unidad: minutos. Cálculo: AVERAGE(HISTORICO[TIEMPO_RETIRO]).
- **ENTREGA DE HISTORIA A FACTURACION**: Medida [VT_ENFERMERIA]: calcula el conteo de valores distintos de la columna AINCONSEC de HISTORICO, con los filtros de la fórmula. Unidad: conteo de ingresos distintos (AINCONSEC). Cálculo: CALENDARIO[VT_ENFERMERIA]; medida: CALCULATE( DISTINCTCOUNT(HISTORICO[AINCONSEC]), FILTER( HISTORICO, NOT ISBLANK(HISTORICO[TIEMPO_ENFERMERIA]) && HISTORICO[TIEMPO_ENFERMERIA] >= 0 ) ).
- **VALIDOS (2)**: Medida [%ENFERMERIA]: calcula la división de la medida VT_ENFERMERIA entre el conteo de valores distintos de la columna AINCONSEC de HISTORICO (0 si el divisor es cero o vacío). Unidad: porcentaje. Cálculo: CALENDARIO[%ENFERMERIA]; medida: DIVIDE( [VT_ENFERMERIA], DISTINCTCOUNT(HISTORICO[AINCONSEC]), 0 ).
- **TIEMPO**: Promedio de HISTORICO[TIEMPO_ENFERMERIA]. Unidad: horas. Cálculo: AVERAGE(HISTORICO[TIEMPO_ENFERMERIA]).
- **GENERACIÓN DE ORDEN DE SALIDA**: Medida [VT_EGRESO_FACTURACION]: calcula el número de filas de HISTORICO, con los filtros de la fórmula. Unidad: conteo de filas. Cálculo: CALENDARIO[VT_EGRESO_FACTURACION]; medida: CALCULATE( COUNTROWS(HISTORICO), FILTER( HISTORICO, NOT ISBLANK(HISTORICO[TIEMPO_FACTURACION]) && HISTORICO[TIEMPO_FACTURACION] >= 0 ) ).
- **VALIDADOS**: Medida [%E_FACTURACION]: calcula la división de la medida VT_EGRESO_FACTURACION entre el conteo de valores distintos de la columna INGRESO de EGRESO_FACTURACION (0 si el divisor es cero o vacío). Unidad: porcentaje. Cálculo: CALENDARIO[%E_FACTURACION]; medida: DIVIDE( [VT_EGRESO_FACTURACION], DISTINCTCOUNT(EGRESO_FACTURACION[INGRESO]), 0 ).
- **TIEMPO PROMEDIO (2)**: Promedio de HISTORICO[TIEMPO_FACTURACION]. Unidad: minutos. Cálculo: AVERAGE(HISTORICO[TIEMPO_FACTURACION]).
- **LLEGADA ORIENTADOR**: Medida [VT_LLEGA_ORIENTADOR]: calcula el número de filas de QR_CAMAS, con los filtros de la fórmula. Unidad: conteo de filas. Cálculo: CALENDARIO[VT_LLEGA_ORIENTADOR]; medida: CALCULATE( COUNTROWS(QR_CAMAS), FILTER( QR_CAMAS, NOT ISBLANK(QR_CAMAS[TIEMPO_ORIENTADOR_C]) && QR_CAMAS[TIEMPO_ORIENTADOR_C] >= 0 ) ).
- **VALIDOS (3)**: Medida [%ORIENTADOR]: calcula la división de la medida VT_LLEGA_ORIENTADOR entre el conteo de valores distintos de la columna ADNINGRESO de QR_CAMAS (0 si el divisor es cero o vacío). Unidad: porcentaje. Cálculo: CALENDARIO[%ORIENTADOR]; medida: DIVIDE( [VT_LLEGA_ORIENTADOR], DISTINCTCOUNT(QR_CAMAS[ADNINGRESO]), 0 ).
- **TIEMPO PROMEDIO (3)**: Promedio de QR_CAMAS[TIEMPO_ORIENTADOR_C]. Unidad: minutos. Cálculo: AVERAGE(QR_CAMAS[TIEMPO_ORIENTADOR_C]).

## Visuales
- **Tarjeta TOTAL RETIRO INVASIVOS**: Campos: TORAL RETIRO ENVASIVOS (CALENDARIO[VT_RETIRO]), VALIDOS (CALENDARIO[%RETIRO]), TIEMPO PROMEDIO (AVERAGE(HISTORICO[TIEMPO_RETIRO])). Filtros: HISTORICO[TIEMPO_RETIRO] >= 0.
- **Tarjeta TOTAL RETIRO INVASIVOS (2)**: Campos: ENTREGA DE HISTORIA A FACTURACION (CALENDARIO[VT_ENFERMERIA]), VALIDOS (CALENDARIO[%ENFERMERIA]), TIEMPO (AVERAGE(HISTORICO[TIEMPO_ENFERMERIA])). Filtros: HISTORICO[TIEMPO_ENFERMERIA] >= 0.
- **Tarjeta TOTAL RETIRO INVASIVOS (3)**: Campos: GENERACIÓN DE ORDEN DE SALIDA (CALENDARIO[VT_EGRESO_FACTURACION]), VALIDADOS (CALENDARIO[%E_FACTURACION]), TIEMPO PROMEDIO (AVERAGE(HISTORICO[TIEMPO_FACTURACION])). Filtros: HISTORICO[TIEMPO_FACTURACION] >= 0.
- **Tarjeta TOTAL RETIRO INVASIVOS (4)**: Campos: LLEGADA ORIENTADOR (CALENDARIO[VT_LLEGA_ORIENTADOR]), VALIDOS (CALENDARIO[%ORIENTADOR]), TIEMPO PROMEDIO (AVERAGE(QR_CAMAS[TIEMPO_ORIENTADOR_C])). Filtros: QR_CAMAS[TIEMPO_ORIENTADOR_C] >= 0.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y SERVICIOS[HSUNOMBRE].
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Filtro de página**: SERVICIOS[HSUNOMBRE] no en ('ATENCION DOMICILIARIA', 'BLOQUEAR', 'BLOQUEAR - AISLAMIENTO NEONATAL', 'BLOQUEAR - CUIDADO BASICO NEONATAL', 'BLOQUEAR - CUIDADO INTENSIVO NEONATAL', 'BLOQUEAR - CUIDADO INTERMEDIO NEONATAL', 'BLOQUEAR - MEDICINA PREPAGADA NORTE', 'BLOQUEAR - UNIDAD DE CUIDADOS INTENSIVOS', 'BLOQUEAR - URGENCIAS OBS SALA 2', 'BLOQUEAR - URGENCIAS OBS SALA 3', 'BLOQUEAR - URGENCIAS OBS SALA 4', 'BLOQUEAR-CUIDADO INTERMEDIO ADULTO', 'BLOQUEAR-UNIDAD POLIVALENTE', 'CAMAS MAL CREADAS EN EL SISTEMA', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'POLIVALENTE', 'QUIROFANO', 'UNIDAD NEUROCARDIOVASCULAR', 'URGENCIAS')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_TIEMPOS_EGRESO»).
