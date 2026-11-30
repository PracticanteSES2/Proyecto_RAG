---
tablero: DASHBOARD GESTION
pagina: OCUPACION
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, DIM_UNIDAD]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection0c80e9be2f6a55023cbb
---

# OCUPACION

## Propósito
Muestra los visuales Tarjeta TOTAL CAMAS, Tarjeta CAMAS OCUPADAS, Tarjeta CAMAS DISPONIBLES, Tarjeta CAMAS EXPANSION, Tarjeta OCUPADAS EXPANSION, Medidor %OCUPACIÓN, Gráfico combinado de líneas y columnas SERVICIO. Página oculta en el informe; se llega desde INICIO y PORCENTAJES OCUPACION.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_UNIDAD**: Origen: consulta SQL sobre DIM_UNIDAD en la base DWSES (Import).

## Indicadores
- **TOTAL CAMAS**: Calcula la suma de la columna CAMAS NO EXP de DIM_CAMAS. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(DIM_CAMAS[CAMAS NO EXP]); DIM_CAMAS[CAMAS NO EXP] es una columna calculada: IF(SEARCH("EXP",DIM_CAMAS[HCACODIGO],1,0)=0,1,0).
- **CAMAS DISPONIBLES**: Calcula el conteo de valores distintos de la columna HCACODIGO de DIM_CAMAS. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(DIM_CAMAS[HCACODIGO]).
- **CAMAS EXPANSION**: Calcula la suma de la columna CAMAS EXP de DIM_CAMAS. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(DIM_CAMAS[CAMAS EXP]); DIM_CAMAS[CAMAS EXP] es una columna calculada: IF(SEARCH("EXP",DIM_CAMAS[HCACODIGO],1,0)<>0,1,0).
- **%OCUPACIÓN**: Muestra la medida [%OCUPACIONHOS]. Calcula la división de la medida TOTAL_OCUPADAS entre la suma de la columna CAMAS NO EXP de DIM_CAMAS. Unidad: porcentaje (formato 0.00 %). Cálculo: DIM_CAMAS[%OCUPACIONHOS]; medida: DIM_CAMAS[TOTAL_OCUPADAS]/SUM(DIM_CAMAS[CAMAS NO EXP]).
- **CAMAS OCUPADAS**: Calcula la suma de la columna OCUPADA de DIM_CAMAS. Unidad: cantidad (suma de marcas 1/0). Cálculo: SUM(DIM_CAMAS[OCUPADA]); DIM_CAMAS[OCUPADA] es una columna calculada: IF(DIM_CAMAS[HCAESTADO]=2,1,0).

## Visuales
- **Tarjeta TOTAL CAMAS**: Campos: TOTAL CAMAS (SUM(DIM_CAMAS[CAMAS NO EXP])). Filtros: no (DIM_CAMAS[HCACODIGO] contiene 'EXP')
- **Tarjeta CAMAS OCUPADAS**: Campos: CAMAS OCUPADAS (SUM(DIM_CAMAS[CAMAS NO EXP])). Filtros: no (DIM_CAMAS[HCACODIGO] contiene 'exp'); DIM_CAMAS[HCAESTADO] = 2.
- **Tarjeta CAMAS DISPONIBLES**: Campos: CAMAS DISPONIBLES (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO])). Filtros: DIM_CAMAS[HCAESTADO] = 1; no (DIM_CAMAS[HCACODIGO] contiene 'EXP')
- **Tarjeta CAMAS EXPANSION**: Campos: CAMAS EXPANSION (SUM(DIM_CAMAS[CAMAS EXP]))
- **Tarjeta OCUPADAS EXPANSION**: Campos: OCUPADAS EXPANSION (DISTINCTCOUNT(DIM_CAMAS[HCACODIGO])). Filtros: DIM_CAMAS[HCACODIGO] contiene 'EXP'; DIM_CAMAS[HCAESTADO] = 2.
- **Medidor %OCUPACIÓN**: Campos: %OCUPACIÓN (DIM_CAMAS[%OCUPACIONHOS]). Con semáforo en %OCUPACIÓN.
- **Gráfico combinado de líneas y columnas SERVICIO**: Campos: SERVICIO (DIM_UNIDAD[HSUNOMBRE]), CAMAS OCUPADAS (SUM(DIM_CAMAS[OCUPADA])), %OCUPACION (DIM_CAMAS[%OCUPACIONHOS]). Filtros: DIM_UNIDAD[HSUNOMBRE] no en (vacío, 'ATENCION DOMICILIARIA', 'BLOQUEAR - AISLAMIENTO NEONATAL', 'BLOQUEAR - CUIDADO BASICO NEONATAL', 'BLOQUEAR - CUIDADO INTENSIVO NEONATAL', 'BLOQUEAR - CUIDADO INTERMEDIO NEONATAL', 'BLOQUEAR - MEDICINA PREPAGADA NORTE', 'BLOQUEAR - UNIDAD DE CUIDADOS INTENSIVOS', 'BLOQUEAR - URGENCIAS OBS SALA 2', 'BLOQUEAR - URGENCIAS OBS SALA 3', 'BLOQUEAR - URGENCIAS OBS SALA 4', 'CAMAS MAL CREADAS EN EL SISTEMA', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'UNIDAD NEUROCARDIOVASCULAR', 'QUIROFANO')
- **Botones de navegación**: Un botón lleva a INICIO, «PORCENTAJES POR SERVICIO» lleva a PORCENTAJES OCUPACION, «GENERAL» lleva a el marcador «OCUP_GENERAL» (OCUPACION), «HOSPITALIZACIÓN» lleva a el marcador «OCUP_HOS» (OCUPACION), «URGENCIAS Y SEXTO PISO» lleva a el marcador «OCUP_URG» (OCUPACION), «OBSTETRICIA» lleva a el marcador «OCUP_OBSTETRICIA» (OCUPACION) y «CUIDADO INTENSIVO» lleva a el marcador «OCUP_UCI» (OCUPACION)

## Reglas de negocio
- **Semáforo %OCUPACIÓN**: Verde de 0 a 0.6, amarillo más de 0.6 y hasta 1, naranja más de 1 y hasta 1.4 y rojo más de 1.4 y menos de 1.8. Valores en proporción (1 = 100 %), porque el campo tiene formato de porcentaje. Se aplica en Medidor %OCUPACIÓN.
- **Filtro de página**: DIM_UNIDAD[HSUNOMBRE] en ('CUARTO PISO NORTE', 'CUARTO PISO SUR', 'CUIDADO ESPECIAL', 'HOSPITALIZACION NEONATOS', 'OBSTETRICIA', 'QUINTO PISO NORTE', 'QUINTO PISO SUR', 'SEGUNDO PISO SUR', 'UCI NORTE', 'UNIDAD DE CUIDADO CRITICO', 'SEXTO PISO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
