---
tablero: TABLERO FACTURACION URGENCIAS
pagina: INGRESOS PENDIENTES DE FACTURACION
nombre_funcional: Ingresos de urgencias pendientes de facturar y días de espera
bloque: Día
tablas: [FACTURAS_PENDIENTES]
actualizado: 2026-11-30
version: 2
id_pagina: 960a5e6465fb4d0e9d1e
---

# INGRESOS PENDIENTES DE FACTURACION

## Propósito
Muestra los pacientes ingresados en urgencias que están pendientes de facturar, con los días que llevan en ese estado y el promedio de días de espera para la facturación. Página oculta; se llega con el botón «FACTURACION PENDIENTE» de INICIO.

## Fuentes de datos
- **FACTURAS_PENDIENTES**: Consulta SQL en DirectQuery a la base DWSES: ingresos de la unidad de urgencias (URG01, subgrupo de camas 16, AINURGCON = 0) en estado registrado (AINESTADO = 0), es decir, pendientes de facturar; sin filtro de fecha.

## Indicadores
- **INGRESOS PENDIENTES DE FACTURAR**: Ingresos pendientes con 30 días o menos en ese estado. Unidad: ingresos. Cálculo: COUNT(FACTURAS_PENDIENTES[INGRESO]) con TIEMPO_PENDIENTE de 30 o menos.
- **DIAS DE ESPERA FACTURACIÓN PROMEDIO**: Días promedio que llevan pendientes de facturar. Unidad: días. Cálculo: AVERAGE(FACTURAS_PENDIENTES[TIEMPO_PENDIENTE]).
- **DIAS EN ESTADO PENDIENTE**: Días que lleva pendiente cada ingreso: desde el egreso hasta hoy o, si no ha egresado, desde el ingreso. Unidad: días. Cálculo: SUM(FACTURAS_PENDIENTES[TIEMPO_PENDIENTE]).

## Visuales
- **Tarjeta INGRESOS PENDIENTES DE FACTURAR**: COUNT(FACTURAS_PENDIENTES[INGRESO]); filtro: TIEMPO_PENDIENTE de 30 o menos.
- **Tarjeta DIAS DE ESPERA FACTURACIÓN PROMEDIO**: AVERAGE(FACTURAS_PENDIENTES[TIEMPO_PENDIENTE]).
- **Tabla INGRESO**: INGRESO, FECHA INGRESO (AINFECING), FECHA EGRESO, PACIENTE (GPANOMCOM), CAMA (HCACODIGO) y DIAS EN ESTADO PENDIENTE; filtro: 30 días o menos.
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Semáforo DIAS EN ESTADO PENDIENTE**: Verde de 0 a 5 días, amarillo más de 5 y hasta 10 días y rojo más de 10 días. Se aplica en la tabla INGRESO.
- **Pendiente de facturar**: Ingreso de urgencias en estado registrado (AINESTADO = 0).
- **Ventana de 30 días**: La tarjeta de conteo y la tabla solo muestran ingresos con 30 días o menos pendientes; la tarjeta de promedio no tiene ese filtro.

## Observaciones
- **Datos personales**: La tabla muestra el nombre del paciente; sus valores no se documentan ni se consultan.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, filtros y navegación (fuente: Word «1 Documentacion Tablero Facturación Urgencias - Inicio.docx» / PBIP).
