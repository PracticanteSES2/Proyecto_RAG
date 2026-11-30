---
tablero: TABLERO TIEMPOS EGRESO
pagina: ENFERMERIA
nombre_funcional: Ingresos del día con y sin recepción en facturación y su tiempo en espera
bloque: Día
tablas: [EGRESOS_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: 7e1db8f628e7a371e7a2
---

# ENFERMERIA

## Propósito
Lista los ingresos del día de EGRESOS_DIA con servicio, cama, fecha de solicitud de salida y tiempo en espera (EGRESOS_DIA[MINUTOS_DIF]): una tabla con los que aún no tienen FECENTHIS y otra con los que ya tienen fecha de recepción en facturación. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **EGRESOS_DIA**: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: IM.HCITIPIND = 5; CAST(F.HCFECFOL AS DATE) = CAST(GETDATE() AS DATE); F.HCNTIPHIS IN (80); ….

## Indicadores
- **TIEMPO EN ESPERA**: Suma de EGRESOS_DIA[MINUTOS_DIF]. Unidad: minutos. Cálculo: SUM(EGRESOS_DIA[MINUTOS_DIF]).

## Visuales
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (EGRESOS_DIA[PACNUMDOC]), PACIENTE (EGRESOS_DIA[GPANOMCOM]), SERVICIO (EGRESOS_DIA[HSUNOMBRE]), CAMA (EGRESOS_DIA[HCACODIGO]), FECHA SOLICITUD SALIDA (EGRESOS_DIA[FECHASALIDA]), TIEMPO EN ESPERA (SUM(EGRESOS_DIA[MINUTOS_DIF])). Filtros: EGRESOS_DIA[FECENTHIS] está vacío.
- **Tabla DOCUMENTO (2)**: Campos: DOCUMENTO (EGRESOS_DIA[PACNUMDOC]), PACIENTE (EGRESOS_DIA[GPANOMCOM]), SERVICIO (EGRESOS_DIA[HSUNOMBRE]), CAMA (EGRESOS_DIA[HCACODIGO]), FECHA SOLICITUD SALIDA (EGRESOS_DIA[FECHASALIDA]), FECHA RECEPCIÓN FACTURACIÓN (EGRESOS_DIA[FECENTHIS]), TIEMPO EN ESPERA (SUM(EGRESOS_DIA[MINUTOS_DIF])). Filtros: EGRESOS_DIA[FECENTHIS] ≠ vacío.
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Filtro de página**: SERVICIOS[HSUNOMBRE] en ('CUARTO PISO NORTE', 'CUARTO PISO SUR', 'QUINTO PISO NORTE', 'QUINTO PISO SUR', 'SEGUNDO PISO SUR', 'SEXTO PISO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_TIEMPOS_EGRESO»).
