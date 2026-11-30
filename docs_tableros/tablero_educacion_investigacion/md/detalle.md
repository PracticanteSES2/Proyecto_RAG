---
tablero: TABLERO EDUCACION INVESTIGACION
pagina: DETALLE
nombre_funcional: Detalle de estudiantes y sus rotaciones
bloque: Histórico
tablas: [ESTUDIANTES, HISTORIAL_ROTACION]
actualizado: 2026-11-30
version: 2
id_pagina: 4884eab062262002c450
---

# DETALLE

## Propósito
Lista cada estudiante con su documento, fechas de inicio y fin de rotación, universidad, nivel formativo y especialidad, con segmentadores de año y mes de fin, rotación activa, universidad, especialidad y documento. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **ESTUDIANTES**: Tabla en Import con consulta SQL a la base DWSES.
- **HISTORIAL_ROTACION**: Tabla en Import con consulta SQL a la base DWSES.

## Visuales
- **Tabla Documento**: Campos: Documento (ESTUDIANTES[Documento]), Nombre (ESTUDIANTES[NOMBRE COMPLETO]), FechaInicio (HISTORIAL_ROTACION[FechaInicio]), FechaFin (HISTORIAL_ROTACION[FechaFin]), Universidad (ESTUDIANTES[UNIVERSIDAD]), Nivel Formativo (ESTUDIANTES[Nombre]), Especialidad (HISTORIAL_ROTACION[Nombre])
- **Segmentaciones**: Filtran la página por HISTORIAL_ROTACION[FechaFin] (Año), HISTORIAL_ROTACION[FechaFin] (Mes), HISTORIAL_ROTACION[Activos], ESTUDIANTES[UNIVERSIDAD], HISTORIAL_ROTACION[Nombre] y ESTUDIANTES[Documento].
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_EDUCACION_INVESTIGACION»).
