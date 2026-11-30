---
tablero: TABLERO CONTROL GINECO
pagina: UCI OBSTETRICA
nombre_funcional: UCI obstétrica: pacientes en camas de cuidado crítico y horas de estancia
bloque: Día
tablas: [ESTADOS_HIST, ESTADO_ACTUAL]
actualizado: 2026-11-30
version: 2
id_pagina: d1e24239c50a5db4b04c
---

# UCI OBSTETRICA

## Propósito
Lista las pacientes que ocupan camas de cuidado crítico (código CRIT) con las horas desde su ingreso a la cama, y las estancias de cuidado crítico que terminaron hoy, con semáforo de oportunidad de 0-60, 61-120 y 120 o más horas. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **ESTADOS_HIST**: Estancias en camas del subgrupo 12 con ingreso a la cama desde el 01/01/2025, con estado según el código de cama, horas de estancia en la cama y FECHA = fecha de salida de la cama. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CAST(HESFECING AS DATE) BETWEEN '2025-01-01' AND CAST(GETDATE() AS DATE); B.HPNSUBGRU=12.
- **ESTADO_ACTUAL**: Camas del subgrupo 12 ocupadas ahora, con paciente, cama, estado según el código de cama (TP: TRABAJO DE PARTO; CRIT: CUIDADO CRITICO; otras: SALA GENERAL) y horas desde el ingreso a la cama. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: A.HPNSUBGRU=12; A.ADNINGRESO IS NOT NULL.

## Indicadores
- **TIEMPO EN CUIDADO CRITICO**: Suma de las horas desde el ingreso a la cama hasta ahora de las pacientes que ocupan una cama del subgrupo 12; en las tablas es el valor de cada paciente. Unidad: horas. Cálculo: SUM(ESTADO_ACTUAL[TIEMPO_EST])
- **TIEMPO EN CUIDADO CRÍTICO (2)**: Suma de las horas de estancia en la cama (del ingreso a la salida de la cama); en las tablas es el valor de cada paciente. Unidad: horas. Cálculo: SUM(ESTADOS_HIST[TIEMPO])

## Visuales
- **Cuadro de texto OPORTUNIDAD EN LA ATENCIÓN | 0-60 HORAS / 61-120 HORAS / 12…**: Texto: «OPORTUNIDAD EN LA ATENCIÓN | 0-60 HORAS / 61-120 HORAS / 120 HORAS O MÁS»
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (ESTADO_ACTUAL[PACNUMDOC]), PACIENTE (ESTADO_ACTUAL[GPANOMCOM]), CAMA (ESTADO_ACTUAL[HCACODIGO]), TIEMPO EN CUIDADO CRITICO (SUM(ESTADO_ACTUAL[TIEMPO_EST])). Filtros: ESTADO_ACTUAL[ESTADO] = 'CUIDADO CRITICO'; ESTADO_ACTUAL[HESFECSAL] = vacío. Con semáforo en TIEMPO EN CUIDADO CRITICO.
- **Tabla DOCUMENTO (2)**: Campos: DOCUMENTO (ESTADOS_HIST[PACNUMDOC]), PACIENTE (ESTADOS_HIST[GPANOMCOM]), CAMA (ESTADOS_HIST[HCACODIGO]), TIEMPO EN CUIDADO CRÍTICO (SUM(ESTADOS_HIST[TIEMPO])). Filtros: ESTADOS_HIST[ESTADO] = 'CUIDADO CRITICO'; ESTADOS_HIST[FECHA] es hoy. Con semáforo en TIEMPO EN CUIDADO CRÍTICO. La tabla DOCUMENTO (2) muestra las estancias del estado cuya salida de la cama fue hoy (ESTADOS_HIST, FECHA = hoy).
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Semáforo TIEMPO EN CUIDADO CRITICO**: Verde desde 0 y menos de 60, amarillo más de 60 y hasta 120 y rojo más de 120. Unidad: horas. Se aplica en Tabla DOCUMENTO.
- **Semáforo TIEMPO EN CUIDADO CRÍTICO (2)**: Verde de 0 a 60, amarillo más de 60 y hasta 120 y rojo más de 120. Unidad: horas. Se aplica en Tabla DOCUMENTO.

## Observaciones
- **Huecos en el semáforo TIEMPO EN CUIDADO CRITICO**: Los valores 60 quedan sin color. Por confirmar si es intencional.
- **Bloque deducido**: Se asignó el bloque Día porque la página muestra tablas del día (filtradas a la fecha de hoy en su consulta).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Control Gineco - Inicio.docx» / PBIP).
