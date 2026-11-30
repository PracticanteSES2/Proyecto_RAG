---
tablero: TABLERO TIEMPOS EGRESO
pagina: TIEMPO ENTRE DOCUMENTACION E ENVASIVOS
nombre_funcional: Tiempo entre entrega de documentación y retiro de invasivos
bloque: Histórico
tablas: [CALENDARIO, QR_CAMAS, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: d20f80bdfe24cd37f980
---

# TIEMPO ENTRE DOCUMENTACION E ENVASIVOS

## Propósito
Muestra el promedio de QR_CAMAS[TIEMPO_SALIDA_ENFERMERIA], el porcentaje de válidos [%SINVASIVOS], el total [VT_SINVASIVOS] y la tendencia por año y mes, con segmentadores de año, mes y servicio. Página oculta en el informe.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX: CALENDAR("2025-01-01",TODAY()).
- **QR_CAMAS**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: I.OID=J.TFACTURACION; TFTIPPERFIL IN (1); A.ADNINGRESO IS NOT NULL; ….
- **SERVICIOS**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **TIEMPO PROMEDIO**: Promedio de QR_CAMAS[TIEMPO_SALIDA_ENFERMERIA]. Unidad: minutos. Cálculo: AVERAGE(QR_CAMAS[TIEMPO_SALIDA_ENFERMERIA]); QR_CAMAS[TIEMPO_SALIDA_ENFERMERIA] es una columna calculada: DATEDIFF(QR_CAMAS[FECHA_SALIDA_FACT],QR_CAMAS[FechaCambio],MINUTE).
- **% VALIDOS**: Medida [%SINVASIVOS]: calcula la división de la medida VT_SINVASIVOS entre el conteo de valores distintos de la columna ADNINGRESO de QR_CAMAS (0 si el divisor es cero o vacío). Unidad: porcentaje. Cálculo: CALENDARIO[%SINVASIVOS]; medida: DIVIDE( [VT_SINVASIVOS], DISTINCTCOUNT(QR_CAMAS[ADNINGRESO]), 0 ).
- **TOTAL**: Medida [VT_SINVASIVOS]: calcula el número de filas de QR_CAMAS, con los filtros de la fórmula. Unidad: conteo de filas. Cálculo: CALENDARIO[VT_SINVASIVOS]; medida: CALCULATE( COUNTROWS(QR_CAMAS), FILTER( QR_CAMAS, NOT ISBLANK(QR_CAMAS[TIEMPO_SALIDA_ENFERMERIA]) && QR_CAMAS[TIEMPO_SALIDA_ENFERMERIA] >= 0 ) ).

## Visuales
- **Tarjeta TIEMPO PROMEDIO**: Campos: TIEMPO PROMEDIO (AVERAGE(QR_CAMAS[TIEMPO_SALIDA_ENFERMERIA])). Filtros: QR_CAMAS[TIEMPO_SALIDA_ENFERMERIA] >= 0; QR_CAMAS[TIEMPO_SALIDA_ENFERMERIA] >= 0.
- **Tarjeta % VALIDOS**: Campos: % VALIDOS (CALENDARIO[%SINVASIVOS])
- **Tarjeta TOTAL**: Campos: TOTAL (CALENDARIO[VT_SINVASIVOS])
- **Gráfico de áreas TIEMPO ENTREGA DE DOCUMENTACIÓN Y RETIRO DE INVASIVOS POR A…**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO ENTREGA DE DOCUMENTACIÓN Y RETIRO DE INVASIVOS (AVERAGE(QR_CAMAS[TIEMPO_SALIDA_ENFERMERIA])). Filtros: CALENDARIO[Date] (Año) no está vacío; QR_CAMAS[TIEMPO_SALIDA_ENFERMERIA] >= 0.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y SERVICIOS[HSUNOMBRE].
- **Botones de navegación**: Un botón lleva a DATOS HISTORICOS.

## Reglas de negocio
- **Filtro de página**: SERVICIOS[HSUNOMBRE] no en ('ATENCION DOMICILIARIA', 'BLOQUEAR', 'BLOQUEAR - AISLAMIENTO NEONATAL', 'BLOQUEAR - CUIDADO BASICO NEONATAL', 'BLOQUEAR - CUIDADO INTENSIVO NEONATAL', 'BLOQUEAR - CUIDADO INTERMEDIO NEONATAL', 'BLOQUEAR - MEDICINA PREPAGADA NORTE', 'BLOQUEAR - UNIDAD DE CUIDADOS INTENSIVOS', 'BLOQUEAR - URGENCIAS OBS SALA 2', 'BLOQUEAR - URGENCIAS OBS SALA 3', 'BLOQUEAR - URGENCIAS OBS SALA 4', 'BLOQUEAR-CUIDADO INTERMEDIO ADULTO', 'BLOQUEAR-UNIDAD POLIVALENTE', 'CAMAS MAL CREADAS EN EL SISTEMA', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'POLIVALENTE', 'QUIROFANO', 'UNIDAD NEUROCARDIOVASCULAR', 'URGENCIAS')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_TIEMPOS_EGRESO»).
