---
tablero: DASHBOARD GESTION
pagina: CAMAS DISPONIBLES DIRECT
nombre_funcional: Por confirmar
bloque: Día
tablas: [DIM_CAMAS, DIM_CAMAS_DIR, DIM_CAMAS_DIRECT, DIM_UNIDAD, DIM_UNIDAD_DIRECT, ESTADOS_CAMA_DIRECT, SERVICIO_DIR]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection59a6748705edb76baa0d
---

# CAMAS DISPONIBLES DIRECT

## Propósito
Muestra los visuales Tarjeta TOTAL CAMAS, Tarjeta CAMAS OCUPADAS, Tarjeta CAMAS DISPONIBLES, Tarjeta EN TRANSICIÓN, Tarjeta %OCUPACION, Tabla SERVICIO, Gráfico de anillos SERVICIO, Gráfico de anillos ESTADOS DE CAMA. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde GESTIÓN CAMAS y GESTIÓN CAMAS DIA.

## Fuentes de datos
- **DIM_CAMAS**: Origen: consulta SQL sobre DIM_CAMAS, DIM_UNIDAD en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_CAMAS_DIR**: Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.DNSOLISERVICIO_NEW, DGEMPRES10.DBO.HPNDEFCAM, [DGempres10].[dbo].HPNSUBGRU, [DGempres10].[dbo].HPNDEFCAM, PLANILLAUSUARIO.DBO.ET_ORDENCAMAS en la base DWSES (DirectQuery). Condiciones SQL: S.oidcatservicio IN ('188'); S.estadooid IN (2, 3, 4, 5, 8); S.ssfechac > DATEADD(hour, -24, GETDATE()); ….
- **DIM_CAMAS_DIRECT**: Origen: consulta SQL sobre [DGempres10].[dbo].HPNDEFCAM, [DGempres10].[dbo].HPNSUBGRU en la base DWSES (Import). Condiciones SQL: HCAESTADO NOT IN (6)
- **DIM_UNIDAD**: Origen: consulta SQL sobre DIM_UNIDAD en la base DWSES (Import).
- **DIM_UNIDAD_DIRECT**: Origen: consulta SQL sobre [DGempres10].[dbo].HPNSUBGRU en la base DWSES (Import).
- **ESTADOS_CAMA_DIRECT**: Origen: consulta SQL sobre [planillaUsuario].[dbo].[Cd_CensoGlobal_2] en la base DWSES (Import).
- **SERVICIO_DIR**: Origen: consulta SQL sobre DGEMPRES10.DBO.HPNSUBGRU en la base DWSES (DirectQuery).

## Indicadores
- **TOTAL CAMAS**: Calcula el conteo de valores distintos de la columna HCACODIGO de DIM_CAMAS_DIR. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(DIM_CAMAS_DIR[HCACODIGO]).
- **%OCUPACION**: Muestra la medida [%OCUPACION]. Calcula la división de la suma de la columna OCUPADAS de DIM_CAMAS_DIR entre el conteo de valores de la columna HCACODIGO de DIM_CAMAS_DIR. Unidad: porcentaje (formato 0.00 %). Cálculo: DIM_CAMAS_DIR[%OCUPACION]; medida: SUM(DIM_CAMAS_DIR[OCUPADAS])/COUNT(DIM_CAMAS_DIR[HCACODIGO]).
- **TOTAL CAMAS (2)**: Calcula el conteo de valores de la columna HCACODIGO de DIM_CAMAS_DIR. Unidad: cantidad (conteo). Cálculo: COUNT(DIM_CAMAS_DIR[HCACODIGO]).
- **CANTIDAD**: Calcula el conteo de valores de la columna ESTADOS_CAM de DIM_CAMAS_DIR. Unidad: cantidad (conteo). Cálculo: COUNT(DIM_CAMAS_DIR[ESTADOS_CAM]); DIM_CAMAS_DIR[ESTADOS_CAM] es una columna calculada: IF(DIM_CAMAS_DIR[ESTADO]=1,"DISPONIBLE",IF(DIM_CAMAS_DIR[ESTADO]=2,"OCUPADA",IF(DIM_CAMAS_DIR[ESTADO]=3,"BLOQUEADA",IF(DIM_CAMAS_DIR[ESTADO]=5,"EN TRANSICIÓN",IF(DIM_CAMAS_DIR[ESTADO]=100,"CAMA SOLIC….

## Visuales
- **Tarjeta TOTAL CAMAS**: Campos: TOTAL CAMAS (DISTINCTCOUNT(DIM_CAMAS_DIR[HCACODIGO])). Filtros: no (DIM_CAMAS_DIR[HCACODIGO] contiene 'EXP')
- **Tarjeta CAMAS OCUPADAS**: Campos: CAMAS OCUPADAS (DISTINCTCOUNT(DIM_CAMAS_DIR[HCACODIGO])). Filtros: DIM_CAMAS_DIR[ESTADOS_CAM] en ('OCUPADA', 'CAMA SOLICITADA'); no (DIM_CAMAS_DIR[HCACODIGO] contiene 'EXP')
- **Tarjeta CAMAS DISPONIBLES**: Campos: CAMAS DISPONIBLES (DISTINCTCOUNT(DIM_CAMAS_DIR[HCACODIGO])). Filtros: DIM_CAMAS_DIR[HCAESTADO] = 1; DIM_CAMAS_DIR[ESTADOS_CAM] = 'DISPONIBLE'; no (DIM_CAMAS_DIR[HCACODIGO] contiene 'EXP'); SERVICIO_DIR[HSUNOMBRE] en ('CUARTO PISO NORTE ', 'CUARTO PISO SUR ', 'CUIDADO ESPECIAL', 'HOSPITALIZACION NEONATOS', 'OBSTETRICIA ', 'QUINTO PISO NORTE ', 'QUINTO PISO SUR', 'SALA AZUL 3 PISO', 'SEGUNDO PISO SUR', 'SEXTO PISO', 'UCI NORTE', 'UNIDAD DE CUIDADO CRITICO', 'URGENCIAS')
- **Tarjeta EN TRANSICIÓN**: Campos: EN TRANSICIÓN (DISTINCTCOUNT(DIM_CAMAS_DIR[HCACODIGO])). Filtros: DIM_CAMAS_DIR[HCAESTADO] = 5; no (DIM_CAMAS_DIR[HCACODIGO] contiene 'EXP')
- **Tarjeta %OCUPACION**: Campos: %OCUPACION (DIM_CAMAS_DIR[%OCUPACION]). Filtros: no (DIM_CAMAS_DIR[HCACODIGO] contiene 'EXP')
- **Tabla SERVICIO**: Campos: SERVICIO (SERVICIO_DIR[NOM_SERV]), CAMA (DIM_CAMAS_DIR[HCACODIGO]), (DIM_CAMAS_DIR[Orden]). Filtros: DIM_CAMAS_DIR[MOSTRAR] = 'MOSTRAR'. Con semáforo en CAMA.
- **Gráfico de anillos SERVICIO**: Campos: SERVICIO (SERVICIO_DIR[NOM_SERV]), TOTAL CAMAS (COUNT(DIM_CAMAS_DIR[HCACODIGO])). Filtros: no (DIM_CAMAS_DIR[HCACODIGO] contiene 'EXP')
- **Gráfico de anillos ESTADOS DE CAMA**: Campos: ESTADOS (DIM_CAMAS_DIR[ESTADOS_CAM]), CANTIDAD (COUNT(DIM_CAMAS_DIR[ESTADOS_CAM])). Filtros: no (DIM_CAMAS_DIR[HCACODIGO] contiene 'EXP')
- **Segmentaciones**: Filtran la página por SERVICIO_DIR[HSUNOMBRE] y ESTADOS_CAMA_DIRECT[EstadoNombre].
- **Botones de navegación**: Un botón lleva a INICIO, «GENERAL» lleva a el marcador «CAM_DISPO_GEN» (CAMAS DISPONIBLES DIRECT), «HOSPITALIZACIÓN» lleva a el marcador «CAM_DISPO_HOS» (CAMAS DISPONIBLES DIRECT), «URGENCIAS» lleva a el marcador «CAM_DISPO_URG» (CAMAS DISPONIBLES DIRECT), «GINECOBSTETRICIA» lleva a el marcador «CAM_DISPO_OBS» (CAMAS DISPONIBLES DIRECT), «NEONATOS» lleva a el marcador «CAM_DISPO_NEO» (CAMAS DISPONIBLES DIRECT), «CUIDADO INTENSIVO» lleva a el marcador «CAM_DISPO_UCI» (CAMAS DISPONIBLES DIRECT), «EXPANSION» lleva a el marcador «CAM DISPO_EXP» (CAMAS DISPONIBLES DIRECT) y «ATENCIÓN DOMICILIARIA» lleva a el marcador «CAM DISPO_EXP» (CAMAS DISPONIBLES DIRECT)

## Reglas de negocio
- **Semáforo CAMA**: Verde igual a 1, rojo igual a 2, rosado igual a 5 y naranja igual a 100. Unidad por confirmar. Se aplica en Tabla SERVICIO.
- **Filtro de página**: SERVICIO_DIR[HSUNOMBRE] en ('ATENCION DOMICILIARIA', 'CUARTO PISO NORTE ', 'CUARTO PISO SUR ', 'CUIDADO INTERMEDIO NORTE', 'CUIDADO INTERMEDIO SUR', 'HOSPITALIZACION NEONATOS', 'OBSTETRICIA ', 'QUINTO PISO NORTE ', 'QUINTO PISO SUR', 'SALA AZUL 3 PISO', 'SEGUNDO PISO SUR', 'UNIDAD DE CUIDADO INTENSIVO', 'URGENCIAS', 'SEXTO PISO')
- **Filtro de página (2)**: DIM_CAMAS_DIR[MOSTRAR_6TO] = 1.
- **Filtro de página (3)**: no (DIM_CAMAS_DIR[HCACODIGO] contiene '321') y no (DIM_CAMAS_DIR[HCACODIGO] contiene '322')
- **Filtro de página (4)**: SERVICIO_DIR[NOM_SERV] ≠ 'SEXTO PISO'.

## Observaciones
- **Huecos en el semáforo CAMA**: Los valores 3 a 4 y 6 a 99 quedan sin color. Por confirmar si es intencional.
- **Bloque deducido**: Se asignó el bloque Día según el modo de las tablas de la página (DirectQuery, Import). Antes figuraba como Histórico.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
