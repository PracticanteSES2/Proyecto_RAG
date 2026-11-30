---
tablero: TABLERO CONTROL GINECO
pagina: PARTOS
nombre_funcional: Trabajo de parto histórico: pacientes atendidas y horas promedio de estancia por mes
bloque: Histórico
tablas: [CALENDARIO, ESTADOS_HIST]
actualizado: 2026-11-30
version: 2
id_pagina: 0cd236178ad4e7e63d88
---

# PARTOS

## Propósito
Página histórica a la que lleva el botón «TRABAJO DE PARTO» de DATOS HISTORICOS: muestra por mes y año las pacientes atendidas y el promedio de horas de estancia en la cama. Página oculta en el informe; se llega desde DATOS HISTORICOS.

## Fuentes de datos
- **CALENDARIO**: Calendario diario del 01/01/2024 a hoy; filtra las tablas históricas por su FECHA. Tabla calculada con DAX: CALENDAR("2024-01-01",TODAY())
- **ESTADOS_HIST**: Estancias en camas del subgrupo 12 con ingreso a la cama desde el 01/01/2025, con estado según el código de cama, horas de estancia en la cama y FECHA = fecha de salida de la cama. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CAST(HESFECING AS DATE) BETWEEN '2025-01-01' AND CAST(GETDATE() AS DATE); B.HPNSUBGRU=12.

## Indicadores
- **PACIENTES ATENDIDAS**: Pacientes atendidas: ingresos distintos con estancia en camas del estado filtrado. Unidad: pacientes. Cálculo: DISTINCTCOUNT(ESTADOS_HIST[ADNINGRES])
- **TIEMPO PROMEDIO**: Promedio de las horas de estancia en la cama (del ingreso a la salida de la cama). Unidad: horas. Cálculo: AVERAGE(ESTADOS_HIST[TIEMPO])

## Visuales
- **Gráfico combinado de líneas y columnas Date Mes**: Campos: Date Mes (CALENDARIO[Date] (Mes)), Date Año (CALENDARIO[Date] (Año)), PACIENTES ATENDIDAS (DISTINCTCOUNT(ESTADOS_HIST[ADNINGRES])), TIEMPO PROMEDIO (AVERAGE(ESTADOS_HIST[TIEMPO])). Filtros: ESTADOS_HIST[ESTADO] = 'CUIDADO CRITICO'.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes) y CALENDARIO[Date] (Día)
- **Botones de navegación**: Un botón lleva a DATOS HISTORICOS.

## Reglas de negocio
- **Filtro de página**: HISTORICO_ESTADOS[ESTADO] = 'TRABAJO DE PARTO'.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).
- **Filtro de estado contradictorio**: El gráfico filtra ESTADOS_HIST[ESTADO] = 'CUIDADO CRITICO' (igual que CUIDADO CRITICO HISTORICO), mientras el filtro de página es HISTORICO_ESTADOS[ESTADO] = 'TRABAJO DE PARTO' y el botón que lleva aquí dice TRABAJO DE PARTO. Por confirmar si el gráfico debería filtrar TRABAJO DE PARTO.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
