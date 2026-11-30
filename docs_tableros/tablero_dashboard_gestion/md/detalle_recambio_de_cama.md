---
tablero: DASHBOARD GESTION
pagina: DETALLE RECAMBIO DE CAMA
nombre_funcional: Por confirmar
bloque: Día
tablas: [CALENDARIO, GESTION_CAMAS]
actualizado: 2026-11-30
version: 2
id_pagina: f108c433da38bb56a624
---

# DETALLE RECAMBIO DE CAMA

## Propósito
Muestra los visuales Gráfico de áreas TIEMPO PROMEDIO DE RECAMBIO DE CAMA (HORAS). Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde GESTIÓN CAMAS.

## Fuentes de datos
- **CALENDARIO**: Origen: tabla calculada con DAX `CALENDAR("2023-01-01",TODAY())` (Import). Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **GESTION_CAMAS**: Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.Et_HistorialCama, PLANILLAUSUARIO.DBO.ET_ORDENCAMAS, DGEMPRES10.DBO.ADNINGRESO, PLANILLAUSUARIO.DBO.DnSoliServicio_new, PLANILLAUSUARIO.DBO.USUARIO en la base DWSES (DirectQuery). Condiciones SQL: I.OID=J.TFACTURACION; TFTIPPERFIL IN (1); A.ADNINGRESO IS NOT NULL; ….

## Indicadores
- **TIEMPO ENTRE ASEO Y OCUPACIÓN**: Calcula el promedio de la columna ASEO_LLEGADA de GESTION_CAMAS. Unidad: horas. Cálculo: AVERAGE(GESTION_CAMAS[ASEO_LLEGADA]); GESTION_CAMAS[ASEO_LLEGADA] es una columna calculada: DATEDIFF(GESTION_CAMAS[FEC_SAMYL],GESTION_CAMAS[LLEGADA_PACIENTE],HOUR).
- **TIEMPO ENTRE SOLICITUD EN SIGI Y ASIGNACIÓN POR APH**: Calcula el promedio de la columna TIEMPO_SOLICITUD de GESTION_CAMAS. Unidad: horas. Cálculo: AVERAGE(GESTION_CAMAS[TIEMPO_SOLICITUD]); GESTION_CAMAS[TIEMPO_SOLICITUD] es una columna calculada: DATEDIFF(GESTION_CAMAS[FECHA_SOLICITA_CAMA],GESTION_CAMAS[FECHA_ASIGNA_CAMA],HOUR).
- **TIEMPO ENTRE ASIGNACIÓN POR APH Y LLEGADA DEL PACIENTE**: Calcula el promedio de la columna TIEMPO_LLEGADA de GESTION_CAMAS. Unidad: horas. Cálculo: AVERAGE(GESTION_CAMAS[TIEMPO_LLEGADA]); GESTION_CAMAS[TIEMPO_LLEGADA] es una columna calculada: DATEDIFF(GESTION_CAMAS[FECHA_ASIGNA_CAMA],GESTION_CAMAS[LLEGADA_PACIENTE],HOUR).

## Visuales
- **Gráfico de áreas TIEMPO PROMEDIO DE RECAMBIO DE CAMA (HORAS)**: Campos: Date Año (CALENDARIO[Date] (Año)), Date Mes (CALENDARIO[Date] (Mes)), TIEMPO ENTRE ASEO Y OCUPACIÓN (AVERAGE(GESTION_CAMAS[ASEO_LLEGADA])), TIEMPO ENTRE SOLICITUD EN SIGI Y ASIGNACIÓN POR APH (AVERAGE(GESTION_CAMAS[TIEMPO_SOLICITUD])), TIEMPO ENTRE ASIGNACIÓN POR APH Y LLEGADA DEL PACIENTE (AVERAGE(GESTION_CAMAS[TIEMPO_LLEGADA])). Filtros: AVERAGE(GESTION_CAMAS[TIEMPO_ASIGNACION]) >= 0 y AVERAGE(GESTION_CAMAS[TIEMPO_ASIGNACION]) ≠ vacío; GESTION_CAMAS[TIEMPO_LLEGADA] >= 0.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año) y CALENDARIO[Date] (Mes)
- **Botones de navegación**: Un botón lleva a GESTIÓN CAMAS.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día según el modo de las tablas de la página (DirectQuery, Import). Antes figuraba como Histórico.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
