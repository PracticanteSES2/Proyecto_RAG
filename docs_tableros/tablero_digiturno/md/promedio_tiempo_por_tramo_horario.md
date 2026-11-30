---
tablero: TABLERO DIGITURNO
pagina: PROMEDIO TIEMPO POR TRAMO HORARIO
nombre_funcional: Mapa de calor del tiempo de atención y de turnos por día y tramo horario
bloque: Histórico
tablas: [HISTORICO]
actualizado: 2026-11-30
version: 2
id_pagina: dcf45a633121ebf470d8
---

# PROMEDIO TIEMPO POR TRAMO HORARIO

## Propósito
Mapa de calor por día de la semana y tramo horario: tiempo promedio de atención y cantidad de turnos. Se puede segmentar por año, mes, colaborador y tipo de turno. Página oculta; se llega con el botón «MAPA DE CALOR» de HISTORICO.

## Fuentes de datos
- **HISTORICO**: Consulta SQL en Import a la base DWSES con los turnos del digiturno desde 2025-01-01 hasta hoy (DIM_HCNCONTRDT, HCNCONCOTRI_DW, DIM_INGRESO, DIM_GENUSUARIO, DIM_PACIENTES, SLNFACTUR_DW): tipo de llamado, colaborador, facturador, día de la semana, tramo horario y valores facturados del ingreso (consulta ambulatoria, laboratorio, imágenes). Solo prefijos PPE, PPV, EPSE, EPSV, SOAT, LPE, LPV, FMG, PCDL, PCDF, PPL, PL, COT y SOAT - C.

## Indicadores
- **TIEMPO_REAL_ATENCION**: Tiempo promedio, en minutos, entre la toma del turno (FECTURNO) y su atención (FECATENCIONTUR); solo turnos atendidos. Medida [TIEMPO_REAL_ATENCION].
- **Recuento de DIGITURNO1**: Número de turnos. Unidad: turnos. Cálculo: COUNT(HISTORICO[DIGITURNO]).

## Visuales
- **Matriz TIEMPO PROMEDIO HISTORICO DE ATENCIONES POR TRAMO HORARIO**: Tiempo promedio de atención por día de la semana (HISTORICO[DIA_SEMANA]) y tramo horario (HISTORICO[TRAMO_HORA]), con degradado de color.
- **Matriz HISTÓRICO DE CANTIDAD DE TURNOS POR TRAMO HORARIO**: Cantidad de turnos por día de la semana y tramo horario, con degradado de color.
- **Segmentaciones**: Año y Mes de HISTORICO[FECTURNO], colaborador (HISTORICO[COLABORADOR]) y tipo de turno (HISTORICO[TURNO]).
- **Botones de navegación**: Un botón lleva a HISTORICO.

## Reglas de negocio
- **Semáforo TIEMPO_REAL_ATENCION**: Degradado de color: verde en el mínimo, amarillo en el medio y rojo en el máximo del tiempo promedio (minutos). Se aplica en la matriz de tiempo promedio por tramo horario.
- **Semáforo Recuento de DIGITURNO1**: Degradado de color: verde en el mínimo, amarillo en el medio y rojo en el máximo de la cantidad de turnos. Se aplica en la matriz de cantidad de turnos por tramo horario.
- **Filtro de página**: HISTORICO[LLAMADOTIPO] ≠ 'Triage'.

## Observaciones
- **Indicadores del Word**: El Word habla del «promedio del total de atenciones» y del «promedio de la cantidad de turnos»; en el PBIP una matriz muestra el tiempo promedio de atención y la otra el conteo de turnos.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, indicadores, matrices, semáforos y filtros (fuente: Word «2 Documentacion Tablero Historico.docx» / PBIP).
