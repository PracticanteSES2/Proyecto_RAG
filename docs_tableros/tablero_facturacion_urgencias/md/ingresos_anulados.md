---
tablero: TABLERO FACTURACION URGENCIAS
pagina: INGRESOS ANULADOS
nombre_funcional: Ingresos anulados por consulta prioritaria y su motivo
bloque: Histórico
tablas: [CALENDARIO, INGRESOS_ANULADOS]
actualizado: 2026-11-30
version: 2
id_pagina: a7fb3b7477b848d6b936
---

# INGRESOS ANULADOS

## Propósito
Muestra el conteo de ingresos anulados y el detalle de cada uno con su motivo de anulación. Solo incluye anulaciones cuyo motivo menciona la consulta prioritaria; en INICIO se presentan como ingresos diferidos de consulta prioritaria. Página oculta; se llega con el botón «INGRESOS ANULADOS» de INICIO.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX `CALENDAR("2024-01-01",TODAY())`: un día por fila desde 2024-01-01 hasta hoy; filtra las demás tablas por su fecha.
- **INGRESOS_ANULADOS**: Consulta SQL en Import a la base DWSES: anulaciones de ingreso cuyo motivo contiene «PRIORI» (consulta prioritaria), desde 2024-01-01 hasta hoy.

## Indicadores
- **INGRESOS ANULADOS**: Número de ingresos anulados distintos. Unidad: ingresos. Cálculo: DISTINCTCOUNT(INGRESOS_ANULADOS[INGRESO]).

## Visuales
- **Tarjeta INGRESOS ANULADOS**: DISTINCTCOUNT(INGRESOS_ANULADOS[INGRESO]).
- **Tabla INGRESO**: INGRESO, DOCUMENTO, FECHA, PACIENTE (NOMBRE_COMPLETO) y MOTIVO.
- **Segmentaciones**: Año, Mes y Día de CALENDARIO[Date].
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Motivo prioritaria**: La consulta SQL solo carga anulaciones con motivo que contiene «PRIORI», desde 2024-01-01.

## Observaciones
- **Datos personales**: La tabla muestra documento y nombre del paciente; sus valores no se documentan ni se consultan.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, filtros y navegación (fuente: Word «1 Documentacion Tablero Facturación Urgencias - Inicio.docx» / PBIP).
