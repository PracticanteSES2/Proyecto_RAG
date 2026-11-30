---
tablero: TABLERO BRIEFING URGENCIAS
pagina: DATOS
nombre_funcional: Pacientes en camas de urgencias por sexo, plan, edad y EPS
bloque: Día
tablas: [CAMAS_URGENCIAS, ORDENES_HOSPITALIZACION, ORDENES_SALIDA]
actualizado: 2026-11-30
version: 2
id_pagina: 5e22e73c2443a61cb4a6
---

# DATOS

## Propósito
Muestra los pacientes que ocupan cama en urgencias (subgrupo 16) por sexo y tipo de plan, las órdenes de salida y de hospitalización, la distribución por rango de edad y por EPS, y la lista de pacientes con edad, cama, EPS, tiempo en urgencias, autorización y acompañante. Se filtra por sexo, tipo de plan, EPS y copago. Página visible del informe.

## Fuentes de datos
- **CAMAS_URGENCIAS**: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: HPNSUBGRU IN (16); HCAESTADO NOT IN (6); A.ADNINGRESO IS NOT NULL; ….
- **ORDENES_HOSPITALIZACION**: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: AA.ADNINGRESO=B.OID; AA.GENARESER IN (2); AA.GENESPECI IS NOT NULL; ….
- **ORDENES_SALIDA**: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: hcitipind in (5,6); fol.genareser=2; OIDSERVICIO = 16; ….

## Indicadores
- **MUJERES**: Conteo de valores distintos de CAMAS_URGENCIAS[ADNINGRESO]. Unidad: conteo. Cálculo: DISTINCTCOUNT(CAMAS_URGENCIAS[ADNINGRESO]).
- **ORDENES SALIDA**: Conteo de valores distintos de ORDENES_SALIDA[OID]. Unidad: conteo. Cálculo: DISTINCTCOUNT(ORDENES_SALIDA[OID]).
- **ORDENES DE HOSPITALIZACIÓN**: Conteo de ORDENES_HOSPITALIZACION[GENPACIEN]. Unidad: conteo. Cálculo: COUNT(ORDENES_HOSPITALIZACION[GENPACIEN]).

## Visuales
- **Tarjeta MUJERES**: Campos: MUJERES (DISTINCTCOUNT(CAMAS_URGENCIAS[ADNINGRESO])). Filtros: CAMAS_URGENCIAS[SEXO] = 'MUJER'.
- **Tarjeta HOMBRES**: Campos: HOMBRES (DISTINCTCOUNT(CAMAS_URGENCIAS[ADNINGRESO])). Filtros: CAMAS_URGENCIAS[SEXO] = 'HOMBRE'.
- **Tarjeta CONTRIBUTIVO**: Campos: CONTRIBUTIVO (DISTINCTCOUNT(CAMAS_URGENCIAS[ADNINGRESO])). Filtros: CAMAS_URGENCIAS[TIPO_PLAN] ≠ 'SUBSIDIADO'.
- **Tarjeta SUBSIDIADO**: Campos: SUBSIDIADO (DISTINCTCOUNT(CAMAS_URGENCIAS[ADNINGRESO])). Filtros: CAMAS_URGENCIAS[TIPO_PLAN] ≠ 'CONTRIBUTIVO'.
- **Tarjeta ORDENES SALIDA**: Campos: ORDENES SALIDA (DISTINCTCOUNT(ORDENES_SALIDA[OID]))
- **Tarjeta ORDENES DE HOSPITALIZACIÓN**: Campos: ORDENES DE HOSPITALIZACIÓN (COUNT(ORDENES_HOSPITALIZACION[GENPACIEN]))
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (CAMAS_URGENCIAS[PACNUMDOC]), PACIENTE (CAMAS_URGENCIAS[PACIENTE]), EDAD (CAMAS_URGENCIAS[EDAD]), CAMA OCUPADA (CAMAS_URGENCIAS[CAMA]), EPS (CAMAS_URGENCIAS[GDENOMBRE]), TIEMPO EN URGENCIAS (CAMAS_URGENCIAS[TIEMPO_URGENCIAS]), AUTORIZACION (CAMAS_URGENCIAS[AUTORIZACION]), ACOMPAÑANTE (CAMAS_URGENCIAS[ACOMPANANTE]), OBSERVACIONES (CAMAS_URGENCIAS[AINOBSERV])
- **Gráfico circular RANGO EDAD**: Campos: RANGO EDAD (CAMAS_URGENCIAS[RANGO_EDAD]), PACIENTES (DISTINCTCOUNT(CAMAS_URGENCIAS[ADNINGRESO]))
- **Gráfico circular EPS**: Campos: EPS (CAMAS_URGENCIAS[GDENOMBRE]), PACIENTES (DISTINCTCOUNT(CAMAS_URGENCIAS[ADNINGRESO]))
- **Segmentaciones**: Filtran la página por CAMAS_URGENCIAS[SEXO], CAMAS_URGENCIAS[TIPO_PLAN], CAMAS_URGENCIAS[GDENOMBRE] y CAMAS_URGENCIAS[COPAGO].

## Observaciones
- **Bloque deducido**: Se asignó el bloque Día según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO BRIEFING URGENCIAS»).
