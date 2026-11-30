---
tablero: TABLERO TIEMPOS EGRESO
pagina: FACTURACIÓN
nombre_funcional: Ingresos del día con y sin egreso y su tiempo para egreso por facturación
bloque: Día
tablas: [FACTURACION_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: fa625f08a82aa3736550
---

# FACTURACIÓN

## Propósito
Lista los ingresos del día de FACTURACION_DIA con servicio, cama y salida de enfermería: una tabla de los que aún no tienen egreso (FECEGRESO vacía) con su tiempo en espera y otra de los que ya tienen egreso con la orden de salida y el tiempo para egreso por facturación. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **FACTURACION_DIA**: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….

## Indicadores
- **TIEMPO EN ESPERA**: Suma de FACTURACION_DIA[TIEMPO_EN_ESPERA]. Unidad: por confirmar. Cálculo: SUM(FACTURACION_DIA[TIEMPO_EN_ESPERA]).
- **TIEMPO PARA EGRESO POR FACTURACIÓN**: Suma de FACTURACION_DIA[TIEMPO_FACTURACION]. Unidad: minutos. Cálculo: SUM(FACTURACION_DIA[TIEMPO_FACTURACION]).

## Visuales
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (FACTURACION_DIA[PACNUMDOC]), PACIENTE (FACTURACION_DIA[GPANOMCOM]), SERVICIO (FACTURACION_DIA[HSUNOMBRE]), CAMA (FACTURACION_DIA[HCACODIGO]), SALIDA ENFERMERIA (FACTURACION_DIA[HCFECFOL]), TIEMPO EN ESPERA (SUM(FACTURACION_DIA[TIEMPO_EN_ESPERA])). Filtros: FACTURACION_DIA[FECEGRESO] está vacío.
- **Tabla DOCUMENTO (2)**: Campos: DOCUMENTO (FACTURACION_DIA[PACNUMDOC]), PACIENTE (FACTURACION_DIA[GPANOMCOM]), SERVICIO (FACTURACION_DIA[HSUNOMBRE]), CAMA (FACTURACION_DIA[HCACODIGO]), SALIDA ENFERMERIA (FACTURACION_DIA[HCFECFOL]), ORDEN DE SALIDA (FACTURACION_DIA[FECORDENSALIDADGH]), TIEMPO PARA EGRESO POR FACTURACIÓN (SUM(FACTURACION_DIA[TIEMPO_FACTURACION])). Filtros: SUM(FACTURACION_DIA[TIEMPO_FACTURACION]) >= 0; FACTURACION_DIA[FECEGRESO] no está vacío.
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Filtro de página**: SERVICIOS[HSUNOMBRE] no en ('ATENCION DOMICILIARIA', 'BLOQUEAR', 'BLOQUEAR - AISLAMIENTO NEONATAL', 'BLOQUEAR - CUIDADO BASICO NEONATAL', 'BLOQUEAR - CUIDADO INTENSIVO NEONATAL', 'BLOQUEAR - CUIDADO INTERMEDIO NEONATAL', 'BLOQUEAR - MEDICINA PREPAGADA NORTE', 'BLOQUEAR - UNIDAD DE CUIDADOS INTENSIVOS', 'BLOQUEAR - URGENCIAS OBS SALA 2', 'BLOQUEAR - URGENCIAS OBS SALA 3', 'BLOQUEAR - URGENCIAS OBS SALA 4', 'BLOQUEAR-CUIDADO INTERMEDIO ADULTO', 'BLOQUEAR-UNIDAD POLIVALENTE', 'CAMAS MAL CREADAS EN EL SISTEMA', 'CUIDADO ESPECIAL', 'CUIDADO INTERMEDIO NORTE', 'CUIDADO INTERMEDIO SUR', 'HOSPITALIZACION NEONATOS', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'OBSTETRICIA', 'QUIROFANO', 'SALA AZUL 3 PISO', 'SALA TUCAN', 'UNIDAD NEUROCARDIOVASCULAR', 'URGENCIAS', 'URGENCIAS 2 PISO', 'POLIVALENTE', 'UNIDAD DE CUIDADO INTENSIVO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_TIEMPOS_EGRESO»).
