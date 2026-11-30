---
tablero: DASHBOARD GESTION
pagina: PENDIENTES DIA GESTION CAMAS
nombre_funcional: Por confirmar
bloque: Día
tablas: [PENDIENTES_GESTIÓN_CAMAS]
actualizado: 2026-11-30
version: 2
id_pagina: a761009e37dd44e1d39f
---

# PENDIENTES DIA GESTION CAMAS

## Propósito
Muestra los visuales Tabla EN ESPERA ORIENTADOR, Tabla CAMA ASEADA, Tabla PENDIENTE DE ASEO, Tabla CAMAS OCUPADAS. Página oculta en el informe.

## Fuentes de datos
- **PENDIENTES_GESTIÓN_CAMAS**: Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.ET_HISTORIALCAMA, DGEMPRES10.DBO.ADNINGRESO, DGEMPRES10.DBO.GENPACIEN, PLANILLAUSUARIO.DBO.USUARIO, PLANILLAUSUARIO.DBO.GECARGO en la base DWSES (DirectQuery). Condiciones SQL: CAST(A.FechaCambio AS DATE)=CAST(GETDATE() AS DATE)

## Indicadores
- **TIEMPO ESPERA**: Calcula la suma de la columna TIEMPO_ESPERA de PENDIENTES_GESTIÓN_CAMAS. Unidad: minutos (la columna se calcula en la consulta SQL con DATEDIFF). Cálculo: SUM(PENDIENTES_GESTIÓN_CAMAS[TIEMPO_ESPERA]).

## Visuales
- **Tabla EN ESPERA ORIENTADOR**: Campos: DOCUMENTO (PENDIENTES_GESTIÓN_CAMAS[DOCUMENTO_PACIENTE]), PACIENTE (PENDIENTES_GESTIÓN_CAMAS[NOMBRE_PACIENTE]), CAMA (PENDIENTES_GESTIÓN_CAMAS[CAMA]), SERVICIO (PENDIENTES_GESTIÓN_CAMAS[HSUNOMBRE]), TIEMPO ESPERA (SUM(PENDIENTES_GESTIÓN_CAMAS[TIEMPO_ESPERA])), FECHA (PENDIENTES_GESTIÓN_CAMAS[FechaCambio]). Filtros: PENDIENTES_GESTIÓN_CAMAS[NOMBRE_PACIENTE] no está vacío; PENDIENTES_GESTIÓN_CAMAS[PENDIENTE_ORIENTADOR] = 'ORIENTADOR SOLICITADO POR ENFERMERA'. Con semáforo en TIEMPO ESPERA.
- **Tabla CAMA ASEADA**: Campos: CAMA (PENDIENTES_GESTIÓN_CAMAS[CAMA]), SERVICIO (PENDIENTES_GESTIÓN_CAMAS[HSUNOMBRE]), TIEMPO DESDE ASEO (SUM(PENDIENTES_GESTIÓN_CAMAS[TIEMPO_ESPERA])), FECHA (PENDIENTES_GESTIÓN_CAMAS[FechaCambio]). Filtros: PENDIENTES_GESTIÓN_CAMAS[NOMBRE_PACIENTE] no está vacío; PENDIENTES_GESTIÓN_CAMAS[CAMA_DISPONIBLE] no está vacío.
- **Tabla PENDIENTE DE ASEO**: Campos: DOCUMENTO (PENDIENTES_GESTIÓN_CAMAS[DOCUMENTO_PACIENTE]), PACIENTE (PENDIENTES_GESTIÓN_CAMAS[NOMBRE_PACIENTE]), CAMA (PENDIENTES_GESTIÓN_CAMAS[CAMA]), SERVICIO (PENDIENTES_GESTIÓN_CAMAS[HSUNOMBRE]), TIEMPO ESPERA (SUM(PENDIENTES_GESTIÓN_CAMAS[TIEMPO_ESPERA])), FECHA (PENDIENTES_GESTIÓN_CAMAS[FechaCambio]). Filtros: PENDIENTES_GESTIÓN_CAMAS[NOMBRE_PACIENTE] no está vacío; PENDIENTES_GESTIÓN_CAMAS[PENDIENTE_ASEO] = 'ASEO SOLICITADO'. Con semáforo en TIEMPO ESPERA.
- **Tabla CAMAS OCUPADAS**: Campos: DOCUMENTO (PENDIENTES_GESTIÓN_CAMAS[DOCUMENTO_PACIENTE]), PACIENTE (PENDIENTES_GESTIÓN_CAMAS[NOMBRE_PACIENTE]), CAMA (PENDIENTES_GESTIÓN_CAMAS[CAMA]), SERVICIO (PENDIENTES_GESTIÓN_CAMAS[HSUNOMBRE]), FECHA (PENDIENTES_GESTIÓN_CAMAS[FechaCambio]). Filtros: PENDIENTES_GESTIÓN_CAMAS[NOMBRE_PACIENTE] no está vacío; PENDIENTES_GESTIÓN_CAMAS[CAMA_OCUPADA] = 'CAMA OCUPADA'.
- **Botones de navegación**: Un botón lleva a GESTIÓN CAMAS.

## Reglas de negocio
- **Semáforo TIEMPO ESPERA**: Verde desde 0 y menos de 20, amarillo de 20 a 29 y rojo de 30 o más. Unidad por confirmar. Se aplica en Tabla EN ESPERA ORIENTADOR.
- **Semáforo TIEMPO ESPERA (2)**: Verde desde 0 y menos de 20, amarillo desde 20 y menos de 29 y rojo desde un umbral relativo al rango de los datos (RangePercent de Power BI) hasta el tope del formato. Unidad: minutos, porque PENDIENTES_GESTIÓN_CAMAS[TIEMPO_ESPERA] se calcula en la consulta SQL con DATEDIFF en minutos. Se aplica en Tabla PENDIENTE DE ASEO.
- **Filtro de página**: DIM_CAMAS_DIR[MOSTRAR_6TO] = 1.
- **Filtro de página (2)**: DIM_CAMAS_DIR[HCACODIGO] no en ('321', '322')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día según el modo de las tablas de la página (DirectQuery).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
