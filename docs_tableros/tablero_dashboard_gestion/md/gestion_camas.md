---
tablero: DASHBOARD GESTION
pagina: GESTIÓN CAMAS
nombre_funcional: Por confirmar
bloque: Día
tablas: [CALENDARIO, DIM_CAMAS, DIM_ESTADOS_ACEPTACION, DIM_ESTADO_REMISION, FACT_CIRUGIAS_PROGRAMADAS, GESTION_CAMAS]
actualizado: 2026-11-30
version: 2
id_pagina: 67a7808e618152092bc2
---

# GESTIÓN CAMAS

## Propósito
Muestra los visuales Gráfico de áreas TIEMPO PROMEDIO DE CIERRE HISTORIA CLINICA, Gráfico circular TIEMPOS POR CARGO, Gráfico de áreas TIEMPO PROMEDIO DE RECAMBIO DE CAMA, Gráfico de áreas TIEMPO PROMEDIO DE SALIDA POR ENFERMERIA, Gráfico de áreas apiladas Date Año, Gráfico de áreas apiladas Date Año (2). Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde DETALLE RECAMBIO DE CAMA, GESTIÓN CAMAS DIA, MAPA DE CALOR INGRESOS, MAPA DE CALOR EGRESOS, PENDIENTES DIA GESTION CAMAS y GESTION DE CAMAS DIA.

## Fuentes de datos
- **CALENDARIO**: Origen: tabla calculada con DAX `CALENDAR("2023-01-01",TODAY())` (Import). Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_ESTADOS_ACEPTACION**: Origen: consulta SQL sobre DIM_ESTADOS_ACEPTACION en la base DWSES (Import).
- **DIM_ESTADO_REMISION**: Origen: consulta SQL sobre dim_estado_remision en la base DWSES (Import).
- **FACT_CIRUGIAS_PROGRAMADAS**: Origen: consulta SQL sobre FACT_CIRUGIAS_PROGRAMADAS en la base DWSES (Import).
- **GESTION_CAMAS**: Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.Et_HistorialCama, PLANILLAUSUARIO.DBO.ET_ORDENCAMAS, DGEMPRES10.DBO.ADNINGRESO, PLANILLAUSUARIO.DBO.DnSoliServicio_new, PLANILLAUSUARIO.DBO.USUARIO en la base DWSES (DirectQuery). Condiciones SQL: I.OID=J.TFACTURACION; TFTIPPERFIL IN (1); A.ADNINGRESO IS NOT NULL; ….

## Indicadores
- **TIEMPO DE CIERRE HISTORIA CLINICA**: Calcula el promedio de la columna TIEMPO_CIERRE_HC de GESTION_CAMAS. Unidad: minutos (la columna se calcula en la consulta SQL con DATEDIFF). Cálculo: AVERAGE(GESTION_CAMAS[TIEMPO_CIERRE_HC]).
- **ORIENTADOR**: Calcula el promedio de la columna TIEMPO_ORIENTADOR_C de GESTION_CAMAS. Unidad: minutos (la columna se calcula en la consulta SQL con DATEDIFF). Cálculo: AVERAGE(GESTION_CAMAS[TIEMPO_ORIENTADOR_C]).
- **FUNCIONARIO SAMYL**: Calcula el promedio de la columna TIEMPO_SAMYL_C de GESTION_CAMAS. Unidad: minutos (la columna se calcula en la consulta SQL con DATEDIFF). Cálculo: AVERAGE(GESTION_CAMAS[TIEMPO_SAMYL_C]).
- **RECAMBIO DE CAMA**: Calcula el promedio de la columna RECAMBIO_CAMA de GESTION_CAMAS. Unidad: horas. Cálculo: AVERAGE(GESTION_CAMAS[RECAMBIO_CAMA]); GESTION_CAMAS[RECAMBIO_CAMA] es una columna calculada: DATEDIFF(GESTION_CAMAS[FEC_EPICRI],GESTION_CAMAS[LLEGADA_PACIENTE],HOUR).
- **TIEMPO SALIDA ENFERMERIA**: Calcula el promedio de la columna TIEMPO_SALIDA_ENFERMERIA de GESTION_CAMAS. Unidad: minutos. Cálculo: AVERAGE(GESTION_CAMAS[TIEMPO_SALIDA_ENFERMERIA]); GESTION_CAMAS[TIEMPO_SALIDA_ENFERMERIA] es una columna calculada: DATEDIFF(GESTION_CAMAS[FECHA_SALIDA_FACT],GESTION_CAMAS[FechaCambio],MINUTE).

## Visuales
- **Gráfico de áreas TIEMPO PROMEDIO DE CIERRE HISTORIA CLINICA**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO DE CIERRE HISTORIA CLINICA (AVERAGE(GESTION_CAMAS[TIEMPO_CIERRE_HC])). Filtros: GESTION_CAMAS[TIEMPO_CIERRE_HC] >= 0 y GESTION_CAMAS[TIEMPO_CIERRE_HC] ≠ vacío.
- **Gráfico circular TIEMPOS POR CARGO**: Campos: CARGO (GESTION_CAMAS[carnombre]), ORIENTADOR (AVERAGE(GESTION_CAMAS[TIEMPO_ORIENTADOR_C])), FUNCIONARIO SAMYL (AVERAGE(GESTION_CAMAS[TIEMPO_SAMYL_C]))
- **Gráfico de áreas TIEMPO PROMEDIO DE RECAMBIO DE CAMA**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), RECAMBIO DE CAMA (AVERAGE(GESTION_CAMAS[RECAMBIO_CAMA])). Filtros: AVERAGE(GESTION_CAMAS[TIEMPO_ASIGNACION]) >= 0 y AVERAGE(GESTION_CAMAS[TIEMPO_ASIGNACION]) ≠ vacío.
- **Gráfico de áreas TIEMPO PROMEDIO DE SALIDA POR ENFERMERIA**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO SALIDA ENFERMERIA (AVERAGE(GESTION_CAMAS[TIEMPO_SALIDA_ENFERMERIA])). Filtros: GESTION_CAMAS[TIEMPO_SALIDA_ENFERMERIA] >= 0 y GESTION_CAMAS[TIEMPO_SALIDA_ENFERMERIA] ≠ vacío.
- **Gráfico de áreas apiladas Date Año**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), Date Día (CALENDARIO[Date] (Día)), TIEMPO ORIENTADOR (AVERAGE(GESTION_CAMAS[TIEMPO_ORIENTADOR_C])). Filtros: SUM(GESTION_CAMAS[TIEMPO_ORIENTADOR]) >= 0 y SUM(GESTION_CAMAS[TIEMPO_ORIENTADOR]) ≠ vacío.
- **Gráfico de áreas apiladas Date Año (2)**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), Date Día (CALENDARIO[Date] (Día)), TIEMPO SAMYL (AVERAGE(GESTION_CAMAS[TIEMPO_SAMYL_C])). Filtros: AVERAGE(GESTION_CAMAS[TIEMPO_SAMYL_C]) >= 0 y AVERAGE(GESTION_CAMAS[TIEMPO_SAMYL_C]) ≠ vacío.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año), CALENDARIO[Date] (Mes), GESTION_CAMAS[carnombre] y GESTION_CAMAS[NOMBRE_COMPLETO].
- **Botones de navegación**: Un botón lleva a INICIO, «MAPA DE CALOR INGRESOS» lleva a MAPA DE CALOR INGRESOS, «MAPA DE CALOR EGRESOS» lleva a MAPA DE CALOR EGRESOS, «GESTIÓN DE CAMAS ACTUAL» lleva a GESTIÓN CAMAS DIA, «CAMAS DISPONIBLES» lleva a CAMAS DISPONIBLES DIRECT y «DETALLE» lleva a DETALLE RECAMBIO DE CAMA.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día según el modo de las tablas de la página (DirectQuery, Import). Antes figuraba como Histórico.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
