---
tablero: DASHBOARD GESTION
pagina: CAMAS DISPONIBLES
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [DIM_CAMAS, DIM_CAMAS_DIRECT, DIM_UNIDAD, DIM_UNIDAD_DIRECT, ESTADOS_CAMA_DIRECT]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection4bb50d525010b79bbee6
---

# CAMAS DISPONIBLES

## Propósito
Muestra los visuales Tarjeta TOTAL CAMAS, Tarjeta CAMAS OCUPADAS, Tarjeta CAMAS DISPONIBLES, Tarjeta MANTENIMIENTO, Tabla SERVICIO, Gráfico de anillos ESTADOS DE CAMA. Tiene segmentaciones para filtrar la página. Página oculta en el informe.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_CAMAS_DIRECT**: Origen: consulta SQL sobre [DGempres10].[dbo].HPNDEFCAM, [DGempres10].[dbo].HPNSUBGRU en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_UNIDAD**: Origen: consulta SQL sobre DIM_UNIDAD en la base DWSES (Import).
- **DIM_UNIDAD_DIRECT**: Origen: consulta SQL sobre [DGempres10].[dbo].HPNSUBGRU en la base DWSES (Import).
- **ESTADOS_CAMA_DIRECT**: Origen: consulta SQL sobre [planillaUsuario].[dbo].[Cd_CensoGlobal_2] en la base DWSES (Import).

## Indicadores
- **TOTAL CAMAS**: Calcula el conteo de valores distintos de la columna HCACODIGO de DIM_CAMAS_DIRECT. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(DIM_CAMAS_DIRECT[HCACODIGO]).
- **CANTIDAD**: Calcula el conteo de valores de la columna ESTADO_DIR de DIM_CAMAS_DIRECT. Unidad: cantidad (conteo). Cálculo: COUNT(DIM_CAMAS_DIRECT[ESTADO_DIR]); DIM_CAMAS_DIRECT[ESTADO_DIR] es una columna calculada: IF(DIM_CAMAS_DIRECT[HCAESTADO]=1,"DISPONIBLE",IF(DIM_CAMAS_DIRECT[HCAESTADO]=2,"OCUPADA",IF(DIM_CAMAS_DIRECT[HCAESTADO]=3,"BLOQUEADA",IF(DIM_CAMAS_DIRECT[HCAESTADO]=5,"EN MANTENIMIENTO")))).

## Visuales
- **Tarjeta TOTAL CAMAS**: Campos: TOTAL CAMAS (DISTINCTCOUNT(DIM_CAMAS_DIRECT[HCACODIGO]))
- **Tarjeta CAMAS OCUPADAS**: Campos: CAMAS OCUPADAS (DISTINCTCOUNT(DIM_CAMAS_DIRECT[HCACODIGO])). Filtros: DIM_CAMAS_DIRECT[HCAESTADO] = 2.
- **Tarjeta CAMAS DISPONIBLES**: Campos: CAMAS DISPONIBLES (DISTINCTCOUNT(DIM_CAMAS_DIRECT[HCACODIGO])). Filtros: DIM_CAMAS_DIRECT[HCAESTADO] = 1.
- **Tarjeta MANTENIMIENTO**: Campos: MANTENIMIENTO (DISTINCTCOUNT(DIM_CAMAS_DIRECT[HCACODIGO])). Filtros: DIM_CAMAS_DIRECT[HCAESTADO] = 5.
- **Tabla SERVICIO**: Campos: SERVICIO (DIM_UNIDAD_DIRECT[HSUNOMBRE]), CAMA (DIM_CAMAS_DIRECT[HCACODIGO]). Con semáforo en CAMA.
- **Gráfico de anillos ESTADOS DE CAMA**: Campos: ESTADO (DIM_CAMAS_DIRECT[ESTADO_DIR]), CANTIDAD (COUNT(DIM_CAMAS_DIRECT[ESTADO_DIR]))
- **Segmentaciones**: Filtran la página por DIM_UNIDAD_DIRECT[HSUNOMBRE] y ESTADOS_CAMA_DIRECT[EstadoNombre].
- **Botones de navegación**: Un botón lleva a INICIO, «GENERAL» lleva a el marcador «CAM_DISPO_GEN» (CAMAS DISPONIBLES DIRECT), «HOSPITALIZACIÓN» lleva a el marcador «CAM_DISPO_HOS» (CAMAS DISPONIBLES DIRECT), «URGENCIAS» lleva a el marcador «CAM_DISPO_URG» (CAMAS DISPONIBLES DIRECT), «SEXTO PISO» lleva a el marcador «CAM_DISPO_SEXTO» (CAMAS DISPONIBLES DIRECT), «OBSTETRICIA» lleva a el marcador «CAM_DISPO_OBS» (CAMAS DISPONIBLES DIRECT) y «CUIDADO INTENSIVO» lleva a el marcador «CAM_DISPO_UCI» (CAMAS DISPONIBLES DIRECT)

## Reglas de negocio
- **Semáforo CAMA**: Verde igual a 1, rojo igual a 2 y rosado igual a 5. Unidad por confirmar. Se aplica en Tabla SERVICIO.
- **Filtro de página**: DIM_UNIDAD_DIRECT[HSUNOMBRE] en ('CUARTO PISO NORTE ', 'CUARTO PISO SUR ', 'CUIDADO ESPECIAL', 'HOSPITALIZACION NEONATOS', 'OBSTETRICIA ', 'QUINTO PISO NORTE ', 'QUINTO PISO SUR', 'SEGUNDO PISO SUR', 'SEXTO PISO', 'UCI NORTE', 'UNIDAD DE CUIDADO CRITICO')

## Observaciones
- **Huecos en el semáforo CAMA**: Los valores 3 a 4 quedan sin color. Por confirmar si es intencional.
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
