---
tablero: TABLERO DIGITURNO
pagina: HISTORICO
nombre_funcional: Histórico de atenciones del digiturno por tipo, turno y colaborador
bloque: Histórico
tablas: [HISTORICO, TURNOS_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: 0a312d200509b8687625
---

# HISTORICO

## Propósito
Histórico de la atención al usuario con el digiturno desde 2025: atenciones por tipo de llamado y por turno, tiempo promedio de atención y detalle por colaborador con su tiempo promedio de atención y de facturación. Página oculta; se llega desde ATENCIONES DIA y sus botones llevan a DETALLE NO ATENDIDOS, COMPARATIVO MESES y PROMEDIO TIEMPO POR TRAMO HORARIO (mapa de calor).

## Fuentes de datos
- **HISTORICO**: Consulta SQL en Import a la base DWSES con los turnos del digiturno desde 2025-01-01 hasta hoy (DIM_HCNCONTRDT, HCNCONCOTRI_DW, DIM_INGRESO, DIM_GENUSUARIO, DIM_PACIENTES, SLNFACTUR_DW): tipo de llamado, colaborador, facturador, día de la semana, tramo horario y valores facturados del ingreso (consulta ambulatoria, laboratorio, imágenes). Solo prefijos PPE, PPV, EPSE, EPSV, SOAT, LPE, LPV, FMG, PCDL, PCDF, PPL, PL, COT y SOAT - C.
- **TURNOS_DIA**: Consulta SQL en DirectQuery a la base DWSES sobre los turnos del digiturno de hoy (HCNCONTRDT, HCNCONCOTRI, ADNINGRESO, GENUSUARIO): prefijo y tipo de turno, número de digiturno, fechas de turno, de atención y de ingreso, minutos hasta el ingreso, colaborador y tiempo de espera. Solo prefijos PPE, PPV, EPSE, EPSV, SOAT, LPE, LPV, FMG, PCDL, PCDF, PPL, PL, COT y SOAT - C.

## Indicadores
- **CANTIDAD**: Número de atenciones (turnos). Unidad: turnos. Cálculo: COUNT(HISTORICO[DIGITURNO]).
- **TIEMPO PROMEDIO ATENCION**: Tiempo promedio, en minutos, entre la toma del turno (FECTURNO) y su atención (FECATENCIONTUR); solo turnos atendidos. Medida [TIEMPO_REAL_ATENCION].
- **TIEMPO PROMEDIO FACTURADOR**: Tiempo promedio, en minutos, desde la toma del turno hasta el ingreso (columna MINUTOS); el propietario lo llama tiempo promedio para facturación. Cálculo: AVERAGE(HISTORICO[MINUTOS]).

## Visuales
- **Tarjeta TIEMPO PROMEDIO ATENCION**: Tiempo promedio de atención a usuarios. Campo: [TIEMPO_REAL_ATENCION].
- **Tabla TIPO**: Conteo de atenciones por tipo de llamado. Campos: TIPO (HISTORICO[LLAMADOTIPO]) y CANTIDAD (COUNT(HISTORICO[DIGITURNO])).
- **Tabla TURNO1**: Conteo de atenciones por turno y su tiempo promedio de atención. Campos: HISTORICO[TURNO], ATENDIDOS (COUNT(HISTORICO[DIGITURNO])) y [TIEMPO_REAL_ATENCION]; filtro: AVERAGE(TURNOS_DIA[MINUTOS]) no vacío.
- **Matriz COLABORADOR1**: Atenciones por colaborador con tiempo promedio de atención y tiempo promedio facturado. Campos: HISTORICO[COLABORADOR], ATENDIDOS (COUNT(HISTORICO[DIGITURNO])), [TIEMPO_REAL_ATENCION] y TIEMPO PROMEDIO FACTURADOR (AVERAGE(HISTORICO[MINUTOS])); filtros: LLAMADOTIPO distinto de Triage y FECATENCIONTUR no vacía.
- **Gráfico circular TIPO TURNO**: Porcentaje de atenciones de cada tipo de turno. Campos: HISTORICO[TURNO] y COUNT(HISTORICO[DIGITURNO]).
- **Segmentaciones**: Año, Mes y Día de HISTORICO[FECTURNO] y colaborador (HISTORICO[COLABORADOR]).
- **Botones de navegación**: Un botón lleva a ATENCIONES DIA, «NO ATENDIDOS» a DETALLE NO ATENDIDOS, «COMPARATIVO POR MES» a COMPARATIVO MESES y «MAPA DE CALOR» a PROMEDIO TIEMPO POR TRAMO HORARIO.

## Reglas de negocio
- **Filtro de página**: HISTORICO[LLAMADOTIPO] ≠ 'Triage'.
- **Filtro de página (2)**: HISTORICO[PREFTURNO] ≠ 'FMG'.
- **Periodo cargado**: HISTORICO trae turnos desde 2025-01-01 hasta hoy con los prefijos PPE, PPV, EPSE, EPSV, SOAT, LPE, LPV, FMG, PCDL, PCDF, PPL, PL, COT y SOAT - C.

## Observaciones
- **Filtro con tabla sin relación**: La tabla TURNO1 filtra por AVERAGE(TURNOS_DIA[MINUTOS]) no vacío; TURNOS_DIA no tiene relación con HISTORICO (el modelo no tiene relaciones). Por confirmar si es intencional.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, filtros y navegación (fuente: Word «2 Documentacion Tablero Historico.docx» / PBIP).
