---
tablero: TABLERO DIGITURNO
pagina: COMPARATIVO MESES
nombre_funcional: Comparativo mensual de turnos asignados y tiempo promedio de atención
bloque: Histórico
tablas: [HISTORICO]
actualizado: 2026-11-30
version: 2
id_pagina: 3c88a8a5dcb04b0805a4
---

# COMPARATIVO MESES

## Propósito
Compara por año y mes la cantidad de turnos asignados con el tiempo promedio de atención de esos turnos; se puede segmentar por año, mes, colaborador y tipo de turno. Página oculta; se llega con el botón «COMPARATIVO POR MES» de HISTORICO.

## Fuentes de datos
- **HISTORICO**: Consulta SQL en Import a la base DWSES con los turnos del digiturno desde 2025-01-01 hasta hoy (DIM_HCNCONTRDT, HCNCONCOTRI_DW, DIM_INGRESO, DIM_GENUSUARIO, DIM_PACIENTES, SLNFACTUR_DW): tipo de llamado, colaborador, facturador, día de la semana, tramo horario y valores facturados del ingreso (consulta ambulatoria, laboratorio, imágenes). Solo prefijos PPE, PPV, EPSE, EPSV, SOAT, LPE, LPV, FMG, PCDL, PCDF, PPL, PL, COT y SOAT - C.

## Indicadores
- **CANTIDAD DE TURNOS**: Número de turnos asignados. Unidad: turnos. Cálculo: COUNT(HISTORICO[TURNO]).
- **TIEMPO PROMEDIO ATENCIÓN**: Tiempo promedio, en minutos, entre la toma del turno (FECTURNO) y su atención (FECATENCIONTUR); solo turnos atendidos. Medida [TIEMPO_REAL_ATENCION].

## Visuales
- **Gráfico combinado de líneas y columnas TIEMPO PROMEDIO DE ATENCION POR AÑO**: Columnas con la cantidad de turnos y línea con el tiempo promedio de atención, por año y mes de HISTORICO[FECTURNO].
- **Segmentaciones**: Año y Mes de HISTORICO[FECTURNO], colaborador (HISTORICO[COLABORADOR]) y tipo de turno (HISTORICO[TURNO]).
- **Botones de navegación**: Un botón lleva a HISTORICO.

## Reglas de negocio
- **Filtro de página**: HISTORICO[LLAMADOTIPO] ≠ 'Triage'.
- **Filtro de página (2)**: HISTORICO[PREFTURNO] ≠ 'FMG'.

## Observaciones
- **Tipo de gráfico**: El Word lo llama gráfico de barras; en el PBIP es un gráfico combinado de líneas y columnas.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, indicadores, visual, segmentaciones y filtros (fuente: Word «2 Documentacion Tablero Historico.docx» / PBIP).
