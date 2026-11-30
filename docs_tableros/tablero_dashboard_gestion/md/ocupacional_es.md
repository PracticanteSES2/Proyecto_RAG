---
tablero: DASHBOARD GESTION
pagina: %OCUPACIONAL_ES
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [%OCUPACIONAL, PRUEBA_ESTADOS_CAMA]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionb31c048ee3b70d364db8
---

# %OCUPACIONAL_ES

## Propósito
Muestra los visuales Medidor %OCUPACIONAL, Gráfico combinado de líneas y columnas SERVICIO. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **%OCUPACIONAL**: Por confirmar. La tabla no está en el modelo semántico.
- **PRUEBA_ESTADOS_CAMA**: Origen: consulta SQL sobre [dwses].[dbo].[estados_camas], [dwses].[dbo].[camas_ocupadas] en la base DWSES (Import).

## Indicadores
- **%OCUPACIONAL**: Muestra la medida [%OCUPACIONALC]. Calcula la división de la suma de la columna OCUPADA de PRUEBA_ESTADOS_CAMA entre la suma de la columna DISPONIBLE de PRUEBA_ESTADOS_CAMA. Unidad: porcentaje (formato 0.00 %). Cálculo: PRUEBA_ESTADOS_CAMA[%OCUPACIONALC]; medida: SUM(PRUEBA_ESTADOS_CAMA[OCUPADA])/SUM(PRUEBA_ESTADOS_CAMA[DISPONIBLE]).
- **CAMAS**: Calcula el conteo de valores distintos de la columna codcama de PRUEBA_ESTADOS_CAMA. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(PRUEBA_ESTADOS_CAMA[codcama]).

## Visuales
- **Medidor %OCUPACIONAL**: Campos: %OCUPACIONAL (PRUEBA_ESTADOS_CAMA[%OCUPACIONALC]). Filtros: no (PRUEBA_ESTADOS_CAMA[codcama] contiene 'EXP')
- **Gráfico combinado de líneas y columnas SERVICIO**: Campos: SERVICIO (PRUEBA_ESTADOS_CAMA[SERVICIO]), CAMAS (DISTINCTCOUNT(PRUEBA_ESTADOS_CAMA[codcama])), %OCUPACIONAL (PRUEBA_ESTADOS_CAMA[%OCUPACIONALC])
- **Segmentaciones**: Filtran la página por PRUEBA_ESTADOS_CAMA[fecha].
- **Botones de navegación**: Un botón lleva a INICIO, «PORCENTAJES POR SERVICIO» lleva a PORCENTAJES OCUPACIONAL, «GENERAL» lleva a el marcador «%OCUPACIONAL_GEN» (%OCUPACIONAL_ES), «HOSPITALIZACIÓN» lleva a el marcador «%OCUPACIONALHOS» (%OCUPACIONAL_ES), «SEXTO PISO» lleva a el marcador «%OCUPACIONALURG» (%OCUPACIONAL_ES), «OBSTETRICIA» lleva a el marcador «%OCUPACIONALOBS» (%OCUPACIONAL_ES) y «CUIDADO INTENSIVO» lleva a el marcador «%OCUPACIONALUCI» (%OCUPACIONAL_ES)

## Reglas de negocio
- **Filtro de página**: no (PRUEBA_ESTADOS_CAMA[codcama] contiene 'exp')
- **Filtro de página (2)**: PRUEBA_ESTADOS_CAMA[SERVICIO] no en ('ATENCION DOMICILIARIA', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'QUIROFANO', 'UNIDAD NEUROCARDIOVASCULAR', 'URGENCIAS')
- **Filtro de página (3)**: PRUEBA_ESTADOS_CAMA[codcama] no en ('321', '322')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (?, Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
