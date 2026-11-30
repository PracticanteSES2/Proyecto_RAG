---
tablero: DASHBOARD GESTION
pagina: GESTION DE CAMAS DIA
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [GESTIONES_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: 530b21d8b142efe523d3
---

# GESTION DE CAMAS DIA

## Propósito
Muestra los visuales Tabla TIEMPO EN ESPERA ORIENTADOR, Tabla CAMAS OCUPADAS, Tabla TIEMPO EN ESPERA ASEO, Tabla TIEMPO DESDE ASEO CAMA. Página oculta en el informe.

## Fuentes de datos
- **GESTIONES_DIA**: Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.ET_HISTORIALCAMA, DGEMPRES10.DBO.ADNINGRESO, DGEMPRES10.DBO.GENPACIEN, PLANILLAUSUARIO.DBO.USUARIO, PLANILLAUSUARIO.DBO.GECARGO en la base DWSES (Import). Condiciones SQL: CAST(A.FechaCambio AS DATE)=CAST(GETDATE() AS DATE)

## Visuales
- **Tabla TIEMPO EN ESPERA ORIENTADOR**: Campos: DOCUMENTO (GESTIONES_DIA[DOCUMENTO_PACIENTE]), PACIENTE (GESTIONES_DIA[NOMBRE_PACIENTE]), CAMA1 (GESTIONES_DIA[CAMA]), SERVICIO (GESTIONES_DIA[HSUNOMBRE]), TIEMPO ESPERA ORIENTADOR (GESTIONES_DIA[TIEMPO_ESPERA_ORIENTADOR]). Filtros: GESTIONES_DIA[NOMBRE_PACIENTE] no está vacío; GESTIONES_DIA[TIEMPO_ESPERA_ORIENTADOR] no está vacío. Con semáforo en TIEMPO ESPERA ORIENTADOR.
- **Tabla CAMAS OCUPADAS**: Campos: DOCUMENTO (GESTIONES_DIA[DOCUMENTO_PACIENTE]), PACIENTE (GESTIONES_DIA[NOMBRE_PACIENTE]), CAMA1 (GESTIONES_DIA[CAMA]), SERVICIO (GESTIONES_DIA[HSUNOMBRE]). Filtros: GESTIONES_DIA[NOMBRE_PACIENTE] no está vacío; GESTIONES_DIA[Estado] = 4.
- **Tabla TIEMPO EN ESPERA ASEO**: Campos: DOCUMENTO (GESTIONES_DIA[DOCUMENTO_PACIENTE]), PACIENTE (GESTIONES_DIA[NOMBRE_PACIENTE]), CAMA1 (GESTIONES_DIA[CAMA]), SERVICIO (GESTIONES_DIA[HSUNOMBRE]), TIEMPO ESPERA ASEO (GESTIONES_DIA[TIEMPO_ESPERA_ASEO]). Filtros: GESTIONES_DIA[NOMBRE_PACIENTE] no está vacío; GESTIONES_DIA[TIEMPO_ESPERA_ASEO] no está vacío. Con semáforo en TIEMPO ESPERA ASEO.
- **Tabla TIEMPO DESDE ASEO CAMA**: Campos: DOCUMENTO (GESTIONES_DIA[DOCUMENTO_PACIENTE]), PACIENTE (GESTIONES_DIA[NOMBRE_PACIENTE]), CAMA1 (GESTIONES_DIA[CAMA]), SERVICIO (GESTIONES_DIA[HSUNOMBRE]), TIEMPO DESDE ASEO (GESTIONES_DIA[TIEMPO_DESDE_ASEO_CAMA]). Filtros: GESTIONES_DIA[NOMBRE_PACIENTE] no está vacío; GESTIONES_DIA[TIEMPO_DESDE_ASEO_CAMA] no está vacío.
- **Botones de navegación**: Un botón lleva a GESTIÓN CAMAS.

## Reglas de negocio
- **Semáforo TIEMPO ESPERA ORIENTADOR**: Verde desde 0 y menos de 20, amarillo de 20 a 29 y rojo de 30 o más. Unidad por confirmar. Se aplica en Tabla TIEMPO EN ESPERA ORIENTADOR.
- **Semáforo TIEMPO ESPERA ASEO**: Verde desde 0 y menos de 20, amarillo de 20 a 29 y rojo de 30 o más. Unidad por confirmar. Se aplica en Tabla TIEMPO EN ESPERA ASEO.
- **Filtro de página**: DIM_CAMAS_DIR[MOSTRAR_6TO] = 1.
- **Filtro de página (2)**: DIM_CAMAS_DIR[HCACODIGO] no en ('321', '322')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import). Antes figuraba como Día.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
