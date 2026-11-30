---
tablero: TABLERO EDUCACION INVESTIGACION
pagina: INICIO
nombre_funcional: Estudiantes por universidad, programa, especialidad y nivel de formación
bloque: Histórico
tablas: [ESTUDIANTES, HISTORIAL_ROTACION]
actualizado: 2026-11-30
version: 2
id_pagina: 042e8da753040a1901eb
---

# INICIO

## Propósito
Muestra el total de estudiantes y su distribución por universidad, programa, especialidad de rotación y nivel de formación, con segmentadores de año y mes de fin de rotación y de rotación activa o inactiva. Un botón lleva a DETALLE. Página visible del informe; se llega desde DETALLE.

## Fuentes de datos
- **ESTUDIANTES**: Tabla en Import con consulta SQL a la base DWSES.
- **HISTORIAL_ROTACION**: Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **TOTAL ESTUDIANTES**: Conteo de valores distintos de ESTUDIANTES[Oid]. Unidad: conteo. Cálculo: DISTINCTCOUNT(ESTUDIANTES[Oid]).
- **ESTUDIANTES**: Conteo de valores distintos de ESTUDIANTES[Documento]. Unidad: conteo. Cálculo: DISTINCTCOUNT(ESTUDIANTES[Documento]).

## Visuales
- **Tarjeta TOTAL ESTUDIANTES**: Campos: TOTAL ESTUDIANTES (DISTINCTCOUNT(ESTUDIANTES[Oid]))
- **Gráfico circular UNIVERSIDAD**: Campos: UNIVERSIDAD (ESTUDIANTES[UNIVERSIDAD]), ESTUDIANTES (DISTINCTCOUNT(ESTUDIANTES[Documento]))
- **Gráfico circular PROGRAMA**: Campos: PROGRAMA (ESTUDIANTES[PROGRAMA]), ESTUDIANTES (DISTINCTCOUNT(ESTUDIANTES[Documento]))
- **Gráfico de barras agrupadas ESPECIALIDAD**: Campos: ESPECIALIDAD (HISTORIAL_ROTACION[Nombre]), ESTUDIANTES (DISTINCTCOUNT(ESTUDIANTES[Documento]))
- **Gráfico circular NIVEL DE FORMACION**: Campos: NIVEL DE FORMACION (ESTUDIANTES[Nombre]), ESTUDIANTES (DISTINCTCOUNT(ESTUDIANTES[Documento]))
- **Segmentaciones**: Filtran la página por HISTORIAL_ROTACION[FechaFin] (Año), HISTORIAL_ROTACION[FechaFin] (Mes) y HISTORIAL_ROTACION[Activos].
- **Botones de navegación**: «DETALLE ESTUDIANTES» lleva a DETALLE.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_EDUCACION_INVESTIGACION»).
