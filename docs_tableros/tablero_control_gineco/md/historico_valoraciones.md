---
tablero: TABLERO CONTROL GINECO
pagina: HISTORICO VALORACIONES
nombre_funcional: Valoraciones históricas: cantidad mensual y tiempo promedio de admisión a consulta
bloque: Histórico
tablas: [CALENDARIO, HISTORICO_CONSULTAS]
actualizado: 2026-11-30
version: 2
id_pagina: dfc960b5ebd8ebe3e6d0
---

# HISTORICO VALORACIONES

## Propósito
Muestra por mes y año la cantidad de valoraciones y el tiempo promedio de espera de la admisión a la consulta (en minutos), con segmentador de clasificación de triage. Página oculta en el informe; se llega desde DATOS HISTORICOS.

## Fuentes de datos
- **CALENDARIO**: Calendario diario del 01/01/2024 a hoy; filtra las tablas históricas por su FECHA. Tabla calculada con DAX: CALENDAR("2024-01-01",TODAY())
- **HISTORICO_CONSULTAS**: Triages desde el 01/01/2024 de las clasificaciones de triage 17 a 21 (sin UA) con admisión no anulada y su folio de consulta: horas de admisión y consulta y minutos entre ambas. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2024-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….

## Indicadores
- **Recuento de OID_TRIAGE**: Valoraciones: triages distintos con admisión y folio de consulta. Unidad: valoraciones. Cálculo: DISTINCTCOUNT(HISTORICO_CONSULTAS[OID_TRIAGE])
- **TIEMPO ESPERA**: Promedio de los minutos entre la admisión y el folio de consulta (valoración). Unidad: minutos. Cálculo: AVERAGE(HISTORICO_CONSULTAS[TIEMPO_ESPERA_CONS])

## Visuales
- **Gráfico combinado de líneas y columnas Date Mes**: Campos: Date Mes (CALENDARIO[Date] (Mes)), Date Año (CALENDARIO[Date] (Año)), Recuento de OID_TRIAGE (DISTINCTCOUNT(HISTORICO_CONSULTAS[OID_TRIAGE])), TIEMPO ESPERA (AVERAGE(HISTORICO_CONSULTAS[TIEMPO_ESPERA_CONS]))
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes), CALENDARIO[Date] (Día) y HISTORICO_CONSULTAS[HCCODIGO].
- **Botones de navegación**: Un botón lleva a DATOS HISTORICOS.

## Reglas de negocio
- **Filtro de página**: HISTORICO_ESTADOS[ESTADO] = 'TRABAJO DE PARTO'.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).
- **Filtro de página de otra tabla**: El filtro de página HISTORICO_ESTADOS[ESTADO] = 'TRABAJO DE PARTO' es de una tabla que solo se relaciona con HISTORICO_CONSULTAS a través de CALENDARIO. Por confirmar su efecto.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
