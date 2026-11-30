---
tablero: TABLERO TIEMPOS EGRESO
pagina: RETIRO INVASIVOS
nombre_funcional: Ingresos del día con y sin retiro de invasivos
bloque: Día
tablas: [QR_CAMAS_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: ead2d71b5a3dbc20de16
---

# RETIRO INVASIVOS

## Propósito
Lista los ingresos del día de QR_CAMAS_DIA con servicio, cama y orden de salida: una tabla de los que no tienen tiempo para retiro de invasivos y otra de los que sí lo tienen, con la fecha de retiro y el tiempo (QR_CAMAS_DIA[TIEMPO_DESDE_AUTORIZACION_SALIDA]). Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **QR_CAMAS_DIA**: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: I.OID=J.TFACTURACION; TFTIPPERFIL IN (1); A.ADNINGRESO IS NOT NULL; ….

## Indicadores
- **TIEMPO PARA RETIRO DE INVASIVOS**: Suma de QR_CAMAS_DIA[TIEMPO_DESDE_AUTORIZACION_SALIDA]. Unidad: minutos. Cálculo: SUM(QR_CAMAS_DIA[TIEMPO_DESDE_AUTORIZACION_SALIDA]).

## Visuales
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (QR_CAMAS_DIA[PACNUMDOC]), PACIENTE (QR_CAMAS_DIA[GPANOMCOM]), SERVICIO (QR_CAMAS_DIA[HSUNOMBRE]), CAMA (QR_CAMAS_DIA[HCACODIGO]), ORDEN SALIDA (QR_CAMAS_DIA[FECENTHIS]), TIEMPO PARA RETIRO DE INVASIVOS (SUM(QR_CAMAS_DIA[TIEMPO_DESDE_AUTORIZACION_SALIDA])). Filtros: SUM(QR_CAMAS_DIA[TIEMPO_DESDE_AUTORIZACION_SALIDA]) = vacío.
- **Tabla DOCUMENTO (2)**: Campos: DOCUMENTO (QR_CAMAS_DIA[PACNUMDOC]), PACIENTE (QR_CAMAS_DIA[GPANOMCOM]), SERVICIO (QR_CAMAS_DIA[HSUNOMBRE]), CAMA (QR_CAMAS_DIA[HCACODIGO]), ORDEN SALIDA (QR_CAMAS_DIA[FECENTHIS]), FECHA_RETIRO_INVASIVOS (QR_CAMAS_DIA[FECHA_RETIRO_INVASIVOS]), TIEMPO PARA RETIRO DE INVASIVOS (SUM(QR_CAMAS_DIA[TIEMPO_DESDE_AUTORIZACION_SALIDA])). Filtros: SUM(QR_CAMAS_DIA[TIEMPO_DESDE_AUTORIZACION_SALIDA]) ≠ vacío.
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Filtro de página**: SERVICIOS[HSUNOMBRE] en ('CUARTO PISO NORTE', 'CUARTO PISO SUR', 'CUIDADO INTERMEDIO NORTE', 'CUIDADO INTERMEDIO SUR', 'HOSPITALIZACION NEONATOS', 'QUINTO PISO NORTE', 'QUINTO PISO SUR', 'SALA AZUL 3 PISO', 'SEGUNDO PISO SUR', 'SEXTO PISO', 'UNIDAD DE CUIDADO INTENSIVO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO_TIEMPOS_EGRESO»).
