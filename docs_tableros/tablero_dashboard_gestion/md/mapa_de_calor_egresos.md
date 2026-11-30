---
tablero: DASHBOARD GESTION
pagina: MAPA DE CALOR EGRESOS
nombre_funcional: Por confirmar
bloque: Día
tablas: [CALENDARIO, DIM_INGRESOS, GESTION_CAMAS]
actualizado: 2026-11-30
version: 2
id_pagina: 34731797b9e2972af339
---

# MAPA DE CALOR EGRESOS

## Propósito
Muestra los visuales Cuadro de texto MAPA DE CALOR EGRESOS, Matriz HSUNOMBRE. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde GESTIÓN CAMAS y MAPA DE CALOR INGRESOS.

## Fuentes de datos
- **CALENDARIO**: Origen: tabla calculada con DAX `CALENDAR("2023-01-01",TODAY())` (Import). Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **DIM_INGRESOS**: Origen: consulta SQL sobre DIM_INGRESO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: CAST(AINFECING AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); C.OID<>'16'.
- **GESTION_CAMAS**: Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.Et_HistorialCama, PLANILLAUSUARIO.DBO.ET_ORDENCAMAS, DGEMPRES10.DBO.ADNINGRESO, PLANILLAUSUARIO.DBO.DnSoliServicio_new, PLANILLAUSUARIO.DBO.USUARIO en la base DWSES (DirectQuery). Condiciones SQL: I.OID=J.TFACTURACION; TFTIPPERFIL IN (1); A.ADNINGRESO IS NOT NULL; ….

## Indicadores
- **Recuento de ADNINGRESO**: Calcula el conteo de valores distintos de la columna ADNINGRESO de GESTION_CAMAS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(GESTION_CAMAS[ADNINGRESO]).

## Visuales
- **Cuadro de texto MAPA DE CALOR EGRESOS**: Texto: «MAPA DE CALOR EGRESOS»
- **Matriz HSUNOMBRE**: Campos: HSUNOMBRE (GESTION_CAMAS[HSUNOMBRE]), TRAMO HORARIO EGRESO (GESTION_CAMAS[TramoHorario_EGRESO]), Recuento de ADNINGRESO (DISTINCTCOUNT(GESTION_CAMAS[ADNINGRESO])). Filtros: GESTION_CAMAS[TramoHorario_EGRESO] no está vacío; GESTION_CAMAS[HSUNOMBRE] ≠ 'HOSPITALIZACION PARCIAL'. Con semáforo en Recuento de ADNINGRESO.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año) y CALENDARIO[Date] (Mes)
- **Botones de navegación**: Un botón lleva a GESTIÓN CAMAS y «INGRESOS» lleva a MAPA DE CALOR INGRESOS.

## Reglas de negocio
- **Semáforo Recuento de ADNINGRESO**: Degradado de color: verde en el mínimo, amarillo en el medio, rojo en el máximo. Unidad por confirmar. Se aplica en Matriz HSUNOMBRE.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día según el modo de las tablas de la página (DirectQuery, Import). Antes figuraba como Histórico.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
