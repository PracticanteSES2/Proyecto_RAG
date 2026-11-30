---
tablero: TABLERO TIEMPOS EGRESO
pagina: TIEMPO EGRESO  ENFERMERIA
nombre_funcional: Tiempo de egreso de enfermería: promedio, total y tendencia mensual
bloque: Histórico
tablas: [CALENDARIO, HISTORICO, SALIDA_ENFERMERIA, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: 4b67ee56b362262828db
---

# TIEMPO EGRESO  ENFERMERIA

## Propósito
Muestra el promedio de HISTORICO[TIEMPO_ENFERMERIA], el total de ingresos con ese tiempo [VT_ENFERMERIA] y su tendencia por año y mes, con segmentadores de año, mes y servicio. Página oculta en el informe; se llega desde DATOS HISTORICOS.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX: CALENDAR("2025-01-01",TODAY()).
- **HISTORICO**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: IM.HCITIPIND = 5; F.HCFECFOL >= '2025-01-01'; F.HCFECFOL < DATEADD(DAY, 1, CAST(GETDATE() AS DATE)); ….
- **SALIDA_ENFERMERIA**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: IM.HCITIPIND = 5; F.HCFECFOL >= '2025-01-01'; F.HCFECFOL < DATEADD(DAY, 1, CAST(GETDATE() AS DATE)); ….
- **SERVICIOS**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **TIEMPO PROMEDIO**: Promedio de HISTORICO[TIEMPO_ENFERMERIA]. Unidad: horas. Cálculo: AVERAGE(HISTORICO[TIEMPO_ENFERMERIA]).
- **TOTAL**: Medida [VT_ENFERMERIA]: calcula el conteo de valores distintos de la columna AINCONSEC de HISTORICO, con los filtros de la fórmula. Unidad: conteo de ingresos distintos (AINCONSEC). Cálculo: CALENDARIO[VT_ENFERMERIA]; medida: CALCULATE( DISTINCTCOUNT(HISTORICO[AINCONSEC]), FILTER( HISTORICO, NOT ISBLANK(HISTORICO[TIEMPO_ENFERMERIA]) && HISTORICO[TIEMPO_ENFERMERIA] >= 0 ) ).

## Visuales
- **Tarjeta TIEMPO PROMEDIO**: Campos: TIEMPO PROMEDIO (AVERAGE(HISTORICO[TIEMPO_ENFERMERIA])). Filtros: HISTORICO[TIEMPO_ENFERMERIA] >= 0.
- **Tarjeta TOTAL**: Campos: TOTAL (CALENDARIO[VT_ENFERMERIA])
- **Gráfico de áreas TIEMPO EGRESO ENFERMERIA POR AÑO Y MES**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO EGRESO ENFERMERIA (AVERAGE(HISTORICO[TIEMPO_ENFERMERIA])). Filtros: AVERAGE(SALIDA_ENFERMERIA[MINUTOS_DIF]) >= 0; HISTORICO[TIEMPO_ENFERMERIA] >= 0.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y SERVICIOS[HSUNOMBRE].
- **Botones de navegación**: Un botón lleva a DATOS HISTORICOS.

## Reglas de negocio
- **Filtro de página**: SERVICIOS[HSUNOMBRE] no en ('ATENCION DOMICILIARIA', 'BLOQUEAR', 'BLOQUEAR - AISLAMIENTO NEONATAL', 'BLOQUEAR - CUIDADO BASICO NEONATAL', 'BLOQUEAR - CUIDADO INTENSIVO NEONATAL', 'BLOQUEAR - CUIDADO INTERMEDIO NEONATAL', 'BLOQUEAR - MEDICINA PREPAGADA NORTE', 'BLOQUEAR - UNIDAD DE CUIDADOS INTENSIVOS', 'BLOQUEAR - URGENCIAS OBS SALA 2', 'BLOQUEAR - URGENCIAS OBS SALA 3', 'BLOQUEAR - URGENCIAS OBS SALA 4', 'BLOQUEAR-CUIDADO INTERMEDIO ADULTO', 'BLOQUEAR-UNIDAD POLIVALENTE', 'CAMAS MAL CREADAS EN EL SISTEMA', 'CUIDADO ESPECIAL', 'CUIDADO INTERMEDIO NORTE', 'CUIDADO INTERMEDIO SUR', 'HOSPITALIZACION NEONATOS', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'OBSTETRICIA', 'QUIROFANO', 'SALA AZUL 3 PISO', 'SALA TUCAN', 'UNIDAD DE CUIDADO INTENSIVO', 'UNIDAD NEUROCARDIOVASCULAR', 'URGENCIAS', 'POLIVALENTE', 'URGENCIAS 2 PISO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_TIEMPOS_EGRESO»).
