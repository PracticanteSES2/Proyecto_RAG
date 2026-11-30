---
tablero: TABLERO TIEMPOS EGRESO
pagina: TIEMPO ENTRE EL MEDICO Y EGRESO ENFERMERIA
nombre_funcional: Tiempo entre la salida del médico y el egreso de enfermería
bloque: Histórico
tablas: [CALENDARIO, EGRESO_FACTURACION, SALIDA_ENFERMERIA, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: 19a43af97b22b15293ab
---

# TIEMPO ENTRE EL MEDICO Y EGRESO ENFERMERIA

## Propósito
Muestra el promedio de SALIDA_ENFERMERIA[MINUTOS_DIF], el porcentaje de válidos [%E_SALIDA_ENFERMERIA], el total de registros [VT_SALIDA_ENFERMERIA] y la tendencia por año y mes, con segmentadores de año, mes y servicio. Página oculta en el informe.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX: CALENDAR("2025-01-01",TODAY()).
- **EGRESO_FACTURACION**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….
- **SALIDA_ENFERMERIA**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: IM.HCITIPIND = 5; F.HCFECFOL >= '2025-01-01'; F.HCFECFOL < DATEADD(DAY, 1, CAST(GETDATE() AS DATE)); ….
- **SERVICIOS**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **TIEMPO PROMEDIO**: Promedio de SALIDA_ENFERMERIA[MINUTOS_DIF]. Unidad: horas. Cálculo: AVERAGE(SALIDA_ENFERMERIA[MINUTOS_DIF]).
- **% VALIDOS**: Medida [%E_SALIDA_ENFERMERIA]: calcula la división de la medida VT_SALIDA_ENFERMERIA entre el conteo de valores distintos de la columna AINCONSEC de SALIDA_ENFERMERIA (0 si el divisor es cero o vacío). Unidad: porcentaje. Cálculo: CALENDARIO[%E_SALIDA_ENFERMERIA]; medida: DIVIDE( [VT_SALIDA_ENFERMERIA], DISTINCTCOUNT(SALIDA_ENFERMERIA[AINCONSEC]), 0 ).
- **TOTAL REGISTROS**: Medida [VT_SALIDA_ENFERMERIA]: calcula el número de filas de SALIDA_ENFERMERIA, con los filtros de la fórmula. Unidad: conteo de filas. Cálculo: CALENDARIO[VT_SALIDA_ENFERMERIA]; medida: CALCULATE( COUNTROWS(SALIDA_ENFERMERIA), FILTER( SALIDA_ENFERMERIA, NOT ISBLANK(SALIDA_ENFERMERIA[MINUTOS_DIF]) && SALIDA_ENFERMERIA[MINUTOS_DIF] >= 0 ) ).

## Visuales
- **Tarjeta TIEMPO PROMEDIO**: Campos: TIEMPO PROMEDIO (AVERAGE(SALIDA_ENFERMERIA[MINUTOS_DIF]))
- **Tarjeta % VALIDOS**: Campos: % VALIDOS (CALENDARIO[%E_SALIDA_ENFERMERIA])
- **Tarjeta TOTAL REGISTROS**: Campos: TOTAL REGISTROS (CALENDARIO[VT_SALIDA_ENFERMERIA])
- **Gráfico de áreas TIEMPO ENTRE SALIDA MÉDICO Y EGRESO ENFERMERÍA POR AÑO Y MES**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO ENTRE SALIDA MÉDICO Y EGRESO ENFERMERÍA (AVERAGE(SALIDA_ENFERMERIA[MINUTOS_DIF])). Filtros: AVERAGE(SALIDA_ENFERMERIA[MINUTOS_DIF]) >= 0; AVERAGE(EGRESO_FACTURACION[TiempoMinutos]) >= 0.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y SERVICIOS[HSUNOMBRE].
- **Botones de navegación**: Un botón lleva a DATOS HISTORICOS.

## Reglas de negocio
- **Filtro de página**: SERVICIOS[HSUNOMBRE] no en ('ATENCION DOMICILIARIA', 'BLOQUEAR', 'BLOQUEAR - AISLAMIENTO NEONATAL', 'BLOQUEAR - CUIDADO BASICO NEONATAL', 'BLOQUEAR - CUIDADO INTENSIVO NEONATAL', 'BLOQUEAR - CUIDADO INTERMEDIO NEONATAL', 'BLOQUEAR - MEDICINA PREPAGADA NORTE', 'BLOQUEAR - UNIDAD DE CUIDADOS INTENSIVOS', 'BLOQUEAR - URGENCIAS OBS SALA 2', 'BLOQUEAR - URGENCIAS OBS SALA 3', 'BLOQUEAR - URGENCIAS OBS SALA 4', 'BLOQUEAR-CUIDADO INTERMEDIO ADULTO', 'BLOQUEAR-UNIDAD POLIVALENTE', 'CAMAS MAL CREADAS EN EL SISTEMA', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'POLIVALENTE', 'QUIROFANO', 'UNIDAD NEUROCARDIOVASCULAR', 'URGENCIAS')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_TIEMPOS_EGRESO»).
