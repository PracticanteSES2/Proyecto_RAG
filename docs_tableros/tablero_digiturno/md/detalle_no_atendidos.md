---
tablero: TABLERO DIGITURNO
pagina: DETALLE NO ATENDIDOS
nombre_funcional: Turnos asignados no atendidos
bloque: Histórico
tablas: [HISTORICO]
actualizado: 2026-11-30
version: 2
id_pagina: 45466d142be536c2e06c
---

# DETALLE NO ATENDIDOS

## Propósito
Turnos asignados que no fueron atendidos, con la fecha de creación del turno y la persona asociada al turno, y la proporción de no atendidos por tipo de turno. Página oculta; se llega con el botón «NO ATENDIDOS» de HISTORICO.

## Fuentes de datos
- **HISTORICO**: Consulta SQL en Import a la base DWSES con los turnos del digiturno desde 2025-01-01 hasta hoy (DIM_HCNCONTRDT, HCNCONCOTRI_DW, DIM_INGRESO, DIM_GENUSUARIO, DIM_PACIENTES, SLNFACTUR_DW): tipo de llamado, colaborador, facturador, día de la semana, tramo horario y valores facturados del ingreso (consulta ambulatoria, laboratorio, imágenes). Solo prefijos PPE, PPV, EPSE, EPSV, SOAT, LPE, LPV, FMG, PCDL, PCDF, PPL, PL, COT y SOAT - C.

## Indicadores
- **TIPO TURNO**: Número de turnos no atendidos. Unidad: turnos. Cálculo: COUNT(HISTORICO[DIGITURNO]) con FECATENCIONTUR vacía.

## Visuales
- **Tabla DIGITURNO**: Turnos no atendidos. Campos: DIGITURNO, FECHA TURNO (HISTORICO[FECTURNO]), FECHA ATENCIÓN (HISTORICO[FECATENCIONTUR]) y FACTURADOR TURNO (HISTORICO[FACTUTURNO]); filtro: FECATENCIONTUR vacía.
- **Gráfico circular NO ATENDIDOS**: Proporción de turnos no atendidos por tipo de turno. Campos: HISTORICO[TURNO] y COUNT(HISTORICO[DIGITURNO]); filtro: FECATENCIONTUR vacía.
- **Botones de navegación**: Un botón lleva a HISTORICO.

## Reglas de negocio
- **Filtro de página**: HISTORICO[LLAMADOTIPO] ≠ 'Triage'.
- **Turno no atendido**: Turno sin fecha de atención (HISTORICO[FECATENCIONTUR] vacía).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, indicador, visuales, filtros y navegación (fuente: Word «2 Documentacion Tablero Historico.docx» / PBIP).
