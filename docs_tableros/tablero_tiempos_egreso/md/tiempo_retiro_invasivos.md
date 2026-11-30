---
tablero: TABLERO TIEMPOS EGRESO
pagina: TIEMPO RETIRO INVASIVOS
nombre_funcional: Tiempo de retiro de invasivos (histórico)
bloque: Histórico
tablas: [CALENDARIO, HISTORICO, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: 70761b614c5af107f352
---

# TIEMPO RETIRO INVASIVOS

## Propósito
Muestra el promedio de HISTORICO[TIEMPO_RETIRO] (filas entre 0 y 480 minutos), el total [VT_RETIRO] y su tendencia por año y mes, con segmentadores de año, mes y servicio. Página oculta en el informe; se llega desde DATOS HISTORICOS.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX: CALENDAR("2025-01-01",TODAY()).
- **HISTORICO**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: IM.HCITIPIND = 5; F.HCFECFOL >= '2025-01-01'; F.HCFECFOL < DATEADD(DAY, 1, CAST(GETDATE() AS DATE)); ….
- **SERVICIOS**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **TIEMPO PROMEDIO**: Promedio de HISTORICO[TIEMPO_RETIRO]. Unidad: minutos. Cálculo: AVERAGE(HISTORICO[TIEMPO_RETIRO]).
- **TOTAL**: Medida [VT_RETIRO]: cuenta las filas de HISTORICO con HISTORICO[TIEMPO_RETIRO] no vacío. Unidad: conteo de filas. Cálculo: CALENDARIO[VT_RETIRO]; medida: COUNTROWS( FILTER( HISTORICO, NOT ISBLANK(HISTORICO[TIEMPO_RETIRO]) ) ).

## Visuales
- **Tarjeta TIEMPO PROMEDIO**: Campos: TIEMPO PROMEDIO (AVERAGE(HISTORICO[TIEMPO_RETIRO])). Filtros: HISTORICO[TIEMPO_RETIRO] >= 0 y HISTORICO[TIEMPO_RETIRO] <= 480.
- **Tarjeta TOTAL**: Campos: TOTAL (CALENDARIO[VT_RETIRO])
- **Gráfico de áreas Date Año**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO RETIRO DE INVASIVOS (AVERAGE(HISTORICO[TIEMPO_RETIRO])). Filtros: CALENDARIO[Date] (Año) no está vacío; HISTORICO[TIEMPO_RETIRO] >= 0 y HISTORICO[TIEMPO_RETIRO] <= 480.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y SERVICIOS[HSUNOMBRE].
- **Botones de navegación**: Un botón lleva a DATOS HISTORICOS.

## Reglas de negocio
- **Filtro de página**: SERVICIOS[HSUNOMBRE] no en ('ATENCION DOMICILIARIA', 'BLOQUEAR', 'BLOQUEAR - AISLAMIENTO NEONATAL', 'BLOQUEAR - CUIDADO BASICO NEONATAL', 'BLOQUEAR - CUIDADO INTENSIVO NEONATAL', 'BLOQUEAR - CUIDADO INTERMEDIO NEONATAL', 'BLOQUEAR - MEDICINA PREPAGADA NORTE', 'BLOQUEAR - UNIDAD DE CUIDADOS INTENSIVOS', 'BLOQUEAR - URGENCIAS OBS SALA 2', 'BLOQUEAR - URGENCIAS OBS SALA 3', 'BLOQUEAR - URGENCIAS OBS SALA 4', 'BLOQUEAR-CUIDADO INTERMEDIO ADULTO', 'BLOQUEAR-UNIDAD POLIVALENTE', 'CAMAS MAL CREADAS EN EL SISTEMA', 'CUIDADO ESPECIAL', 'CUIDADO INTERMEDIO NORTE', 'CUIDADO INTERMEDIO SUR', 'HOSPITALIZACION NEONATOS', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'OBSTETRICIA', 'QUIROFANO', 'SALA AZUL 3 PISO', 'SALA TUCAN', 'UNIDAD NEUROCARDIOVASCULAR', 'URGENCIAS', 'POLIVALENTE', 'URGENCIAS 2 PISO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_TIEMPOS_EGRESO»).
