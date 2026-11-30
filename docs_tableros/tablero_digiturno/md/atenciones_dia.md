---
tablero: TABLERO DIGITURNO
pagina: ATENCIONES DIA
nombre_funcional: Turnos del día: atención, turnos por atender y productividad por colaborador
bloque: Día
tablas: [TURNOS_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: 2e0cdbcf6b55b7998616
---

# ATENCIONES DIA

## Propósito
Seguimiento en tiempo real de la atención al usuario con el digiturno de hoy: tiempo promedio de atención, turnos pendientes con su tiempo de espera, turnos por tipo y turnos atendidos por colaborador con sus tiempos promedio en sala y para facturación. Es la página visible del tablero; su botón lleva a HISTORICO.

## Fuentes de datos
- **TURNOS_DIA**: Consulta SQL en DirectQuery a la base DWSES sobre los turnos del digiturno de hoy (HCNCONTRDT, HCNCONCOTRI, ADNINGRESO, GENUSUARIO): prefijo y tipo de turno, número de digiturno, fechas de turno, de atención y de ingreso, minutos hasta el ingreso, colaborador y tiempo de espera. Solo prefijos PPE, PPV, EPSE, EPSV, SOAT, LPE, LPV, FMG, PCDL, PCDF, PPL, PL, COT y SOAT - C.

## Indicadores
- **TIEMPO PROMEDIO ATENCION**: Tiempo promedio, en minutos, entre la toma del turno (FECTURNO) y su atención (FECATENCIONTUR); solo turnos atendidos. Medida [TIEMPO_REAL_MAYOR].
- **DIGITURNOS**: Número de turnos. Unidad: turnos. Cálculo: COUNT(TURNOS_DIA[DIGITURNO]).
- **TIEMPO ESPERA**: Minutos que lleva esperando un turno no atendido (desde la toma del turno hasta ahora). Cálculo: SUM(TURNOS_DIA[TIEMPO_ESPERA]).
- **TURNOS ATENDIDOS**: Número de turnos distintos atendidos por el colaborador. Unidad: turnos. Cálculo: DISTINCTCOUNT(TURNOS_DIA[DIGITURNO]).
- **TIEMPO PROMEDIO FACTURADOR**: Tiempo promedio, en minutos, desde la toma del turno hasta el ingreso (columna MINUTOS); el propietario lo llama tiempo promedio para facturación. Cálculo: AVERAGE(TURNOS_DIA[MINUTOS]).

## Visuales
- **Tarjeta TIEMPO PROMEDIO ATENCION**: Tiempo promedio de atención de hoy. Campo: [TIEMPO_REAL_MAYOR].
- **Tabla TURNO**: Asignación de turnos por tipo con su tiempo promedio de atención. Campos: TURNOS_DIA[TURNO], DIGITURNOS (COUNT(TURNOS_DIA[DIGITURNO])) y TIEMPO PROMEDIO ATENCION ([TIEMPO_REAL_MAYOR]); filtro: AVERAGE(TURNOS_DIA[MINUTOS]) no vacío.
- **Tabla TURNOS POR ATENDER**: Turnos aún no atendidos con su clasificación y tiempo de espera. Campos: DIGITURNO, CLASIFICACIÓN (TURNOS_DIA[PREFTURNO]) y TIEMPO ESPERA (SUM(TURNOS_DIA[TIEMPO_ESPERA])); filtro: TURNOS_DIA[FECATENCIONTUR] vacío.
- **Matriz COLABORADOR**: Turnos asignados a cada colaborador con su tiempo promedio en sala de espera y para facturación. Campos: COLABORADOR, TURNOS ATENDIDOS (DISTINCTCOUNT(TURNOS_DIA[DIGITURNO])), TIEMPO PROMEDIO EN SALA ([TIEMPO_REAL_MAYOR]) y TIEMPO PROMEDIO FACTURADOR (AVERAGE(TURNOS_DIA[MINUTOS])).
- **Gráfico circular CANTIDAD ATENCIONES POR TIPO TURNO**: Cantidad de atenciones por tipo de turno. Campos: TURNOS_DIA[TURNO] y COUNT(TURNOS_DIA[DIGITURNO]).
- **Segmentaciones**: Colaborador (TURNOS_DIA[COLABORADOR]).
- **Botones de navegación**: «HISTORICO» lleva a HISTORICO.

## Reglas de negocio
- **Semáforo TIEMPO ESPERA**: Verde de 0 a 10 minutos, amarillo más de 10 y hasta 15 minutos y rojo más de 15 minutos. Se aplica en la tabla TURNOS POR ATENDER.
- **Turnos de hoy**: TURNOS_DIA solo trae los turnos tomados hoy con los prefijos PPE, PPV, EPSE, EPSV, SOAT, LPE, LPV, FMG, PCDL, PCDF, PPL, PL, COT y SOAT - C.
- **Turno por atender**: Un turno está por atender si no tiene fecha de atención (FECATENCIONTUR vacía).

## Observaciones
- **Gráfico circular**: El Word dice que muestra el promedio de la cantidad de atenciones por tipo de turno; en el PBIP es un conteo (COUNT de DIGITURNO).
- **Colaborador**: En TURNOS_DIA el colaborador es el usuario asociado al turno (HCNCONTRDT.GENUSUARIO); en HISTORICO es el usuario del ingreso (ADNINGRESO.GEENUSUARIO).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, semáforo y navegación (fuente: Word «1 Documentacion Tablero Digiturno - Inicio.docx» / PBIP).
