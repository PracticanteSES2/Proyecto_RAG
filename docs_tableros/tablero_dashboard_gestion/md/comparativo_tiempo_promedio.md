---
tablero: DASHBOARD GESTION
pagina: COMPARATIVO TIEMPO PROMEDIO
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [RECAMBIO_CAMA]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection5a9f0775457527c35ccc
---

# COMPARATIVO TIEMPO PROMEDIO

## Propósito
Muestra los visuales Tarjeta CANTIDAD DE RECAMBIOS, Tarjeta TIEMPO PROMEDIO RECAMBIO (HORAS), Embudo SERVICIO. Página oculta en el informe; se llega desde RECAMBIO DE CAMA.

## Fuentes de datos
- **RECAMBIO_CAMA**: Origen: consulta SQL sobre FACT_CAMBIOS_SERVICIO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: cast(HESFECING as date) between '2023-01-01' and cast(getdate() as date)

## Indicadores
- **CANTIDAD DE RECAMBIOS**: Calcula el conteo de valores de la columna OID_CAMA de RECAMBIO_CAMA. Unidad: cantidad (conteo). Cálculo: COUNT(RECAMBIO_CAMA[OID_CAMA]).
- **TIEMPO PROMEDIO RECAMBIO (HORAS)**: Calcula el promedio de la columna TIEMPO_RECAMBIO de RECAMBIO_CAMA. Unidad: horas. Cálculo: AVERAGE(RECAMBIO_CAMA[TIEMPO_RECAMBIO]); RECAMBIO_CAMA[TIEMPO_RECAMBIO] es una columna calculada: DATEDIFF(RECAMBIO_CAMA[HESFECSAL],RECAMBIO_CAMA[fecha_cambio],HOUR).

## Visuales
- **Tarjeta CANTIDAD DE RECAMBIOS**: Campos: CANTIDAD DE RECAMBIOS (COUNT(RECAMBIO_CAMA[OID_CAMA]))
- **Tarjeta TIEMPO PROMEDIO RECAMBIO (HORAS)**: Campos: TIEMPO PROMEDIO RECAMBIO (HORAS) (AVERAGE(RECAMBIO_CAMA[TIEMPO_RECAMBIO]))
- **Embudo SERVICIO**: Campos: SERVICIO (RECAMBIO_CAMA[HSUNOMBRE]), TIEMPO PROMEDIO DE RECAMBIO (HORAS) (AVERAGE(RECAMBIO_CAMA[TIEMPO_RECAMBIO]))
- **Botones de navegación**: Un botón lleva a RECAMBIO DE CAMA, «GENERAL» lleva a el marcador «COMP_REC_GEN» (COMPARATIVO TIEMPO PROMEDIO), «HOSPITALIZACIÓN» lleva a el marcador «COMP_REC_HOS» (COMPARATIVO TIEMPO PROMEDIO), «URGENCIAS Y SEXTO PISO» lleva a el marcador «COMP_REC_URG» (COMPARATIVO TIEMPO PROMEDIO), «OBSTETRICIA» lleva a el marcador «COMP_REC_OBS» (COMPARATIVO TIEMPO PROMEDIO) y «CUIDADO INTENSIVO» lleva a el marcador «COMP_REC_UCI» (COMPARATIVO TIEMPO PROMEDIO)

## Reglas de negocio
- **Filtro de página**: RECAMBIO_CAMA[HSUNOMBRE] no en ('ATENCION DOMICILIARIA', 'HOSPITALIZACION PARCIAL', 'QUIROFANO')
- **Filtro de página (2)**: no (RECAMBIO_CAMA[HCACODIGO] contiene 'EXP')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
