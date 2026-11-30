---
tablero: TABLERO FACTURACION URGENCIAS
pagina: PACIENTES EN URGENCIAS
nombre_funcional: Pacientes que ocupan hoy una cama de urgencias
bloque: Día
tablas: [PACIENTES_URGENCIAS]
actualizado: 2026-11-30
version: 2
id_pagina: b00a6dc50e339e5d5522
---

# PACIENTES EN URGENCIAS

## Propósito
Muestra los pacientes que ocupan en este momento una cama de urgencias, con su información de ingreso (edad, cama, EPS, tiempo en urgencias, autorización) y las observaciones del ingreso. Página oculta; se llega con el botón «PACIENTES EN URGENCIAS» de INICIO.

## Fuentes de datos
- **PACIENTES_URGENCIAS**: Consulta SQL en DirectQuery a la base DWSES: camas del subgrupo 16 ocupadas (HCAESTADO = 2) con su ingreso, paciente, plan, autorización, cuota moderadora, copago, acompañante y observaciones.

## Indicadores
- **TIEMPO EN URGENCIAS**: Minutos desde el ingreso hasta ahora. Unidad: minutos. Columna PACIENTES_URGENCIAS[TIEMPO_URGENCIAS].

## Visuales
- **Tabla DOCUMENTO**: DOCUMENTO, PACIENTE, EDAD, CAMA, EPS (GDENOMBRE), TIEMPO EN URGENCIAS, AUTORIZACIÓN y OBSERVACIONES (AINOBSERV) de PACIENTES_URGENCIAS.
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Cama ocupada**: Solo camas del subgrupo 16 con estado 2 (HCAESTADO = 2) y un ingreso asociado; el Word las describe como camas de urgencias ocupadas.

## Observaciones
- **Datos personales**: La tabla muestra documento, nombre y observaciones del paciente; sus valores no se documentan ni se consultan.
- **Tabla en la página**: El PBIP lista también FACTURAS_PENDIENTES entre las tablas de la página, pero ningún visual la usa.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, filtros y navegación (fuente: Word «1 Documentacion Tablero Facturación Urgencias - Inicio.docx» / PBIP).
