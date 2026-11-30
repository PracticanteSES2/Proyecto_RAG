---
tablero: DASHBOARD GESTION
pagina: RECAMBIO DE CAMA
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [RECAMBIO_CAMA]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionedfff6e5d96ce9b63544
---

# RECAMBIO DE CAMA

## Propósito
Muestra los visuales Tarjeta RECAMBIOS, Tarjeta TIEMPO PROMEDIO RECAMBIO (HORAS), Gráfico combinado de líneas y columnas SERVICIO. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO y COMPARATIVO TIEMPO PROMEDIO.

## Fuentes de datos
- **RECAMBIO_CAMA**: Origen: consulta SQL sobre FACT_CAMBIOS_SERVICIO, DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: cast(HESFECING as date) between '2023-01-01' and cast(getdate() as date)

## Indicadores
- **RECAMBIOS**: Calcula el conteo de valores de la columna OID_INGRESO de RECAMBIO_CAMA. Unidad: cantidad (conteo). Cálculo: COUNT(RECAMBIO_CAMA[OID_INGRESO]).
- **TIEMPO PROMEDIO RECAMBIO (HORAS)**: Calcula el promedio de la columna TIEMPO_RECAMBIO de RECAMBIO_CAMA. Unidad: horas. Cálculo: AVERAGE(RECAMBIO_CAMA[TIEMPO_RECAMBIO]); RECAMBIO_CAMA[TIEMPO_RECAMBIO] es una columna calculada: DATEDIFF(RECAMBIO_CAMA[HESFECSAL],RECAMBIO_CAMA[fecha_cambio],HOUR).

## Visuales
- **Tarjeta RECAMBIOS**: Campos: RECAMBIOS (COUNT(RECAMBIO_CAMA[OID_INGRESO]))
- **Tarjeta TIEMPO PROMEDIO RECAMBIO (HORAS)**: Campos: TIEMPO PROMEDIO RECAMBIO (HORAS) (AVERAGE(RECAMBIO_CAMA[TIEMPO_RECAMBIO]))
- **Gráfico combinado de líneas y columnas SERVICIO**: Campos: SERVICIO (RECAMBIO_CAMA[HSUNOMBRE]), CANTIDAD DE RECAMBIOS (COUNT(RECAMBIO_CAMA[OID_INGRESO])), TIEMPO PROMEDIO RECAMBIO (HORAS) (AVERAGE(RECAMBIO_CAMA[TIEMPO_RECAMBIO]))
- **Segmentaciones**: Filtran la página por RECAMBIO_CAMA[fecha_cambio] (Año) y RECAMBIO_CAMA[fecha_cambio] (Mes)
- **Botones de navegación**: Un botón lleva a INICIO, «COMPARATIVO» lleva a COMPARATIVO TIEMPO PROMEDIO, «GENERAL» lleva a el marcador «RECAMBIO_GEN» (RECAMBIO DE CAMA), «HOSPITALIZACIÓN» lleva a el marcador «RECAMBIO_HOSP» (RECAMBIO DE CAMA), «URGENCIAS Y SEXTO PISO» lleva a el marcador «RECAMBIO_SEXTO» (RECAMBIO DE CAMA), «OBSTETRICIA» lleva a el marcador «RECAMBIO_OBS» (RECAMBIO DE CAMA) y «CUIDADO INTENSIVO» lleva a el marcador «RECAMBIO_UCI» (RECAMBIO DE CAMA)

## Reglas de negocio
- **Filtro de página**: RECAMBIO_CAMA[HSUNOMBRE] no en ('ATENCION DOMICILIARIA', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'QUIROFANO', 'UNIDAD NEUROCARDIOVASCULAR')
- **Filtro de página (2)**: no (RECAMBIO_CAMA[HCACODIGO] contiene 'EXP')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
