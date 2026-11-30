---
tablero: DASHBOARD GESTION
pagina: PORCENTAJES OCUPACIONAL
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [PRUEBA_ESTADOS_CAMA]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection4d0c22e68821b083a171
---

# PORCENTAJES OCUPACIONAL

## Propósito
Muestra los visuales Medidor %OCUPACIONAL, Gráfico de anillos SERVICIO. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde %OCUPACIONAL_ES.

## Fuentes de datos
- **PRUEBA_ESTADOS_CAMA**: Origen: consulta SQL sobre [dwses].[dbo].[estados_camas], [dwses].[dbo].[camas_ocupadas] en la base DWSES (Import).

## Indicadores
- **%OCUPACIONAL**: Muestra la medida [%OCUPACIONALC]. Calcula la división de la suma de la columna OCUPADA de PRUEBA_ESTADOS_CAMA entre la suma de la columna DISPONIBLE de PRUEBA_ESTADOS_CAMA. Unidad: porcentaje (formato 0.00 %). Cálculo: PRUEBA_ESTADOS_CAMA[%OCUPACIONALC]; medida: SUM(PRUEBA_ESTADOS_CAMA[OCUPADA])/SUM(PRUEBA_ESTADOS_CAMA[DISPONIBLE]).

## Visuales
- **Medidor %OCUPACIONAL**: Campos: %OCUPACIONAL (PRUEBA_ESTADOS_CAMA[%OCUPACIONALC]). Filtros: no (PRUEBA_ESTADOS_CAMA[codcama] contiene 'EXP')
- **Gráfico de anillos SERVICIO**: Campos: SERVICIO (PRUEBA_ESTADOS_CAMA[SERVICIO]), %OCUPACIONAL (PRUEBA_ESTADOS_CAMA[%OCUPACIONALC])
- **Segmentaciones**: Filtran la página por PRUEBA_ESTADOS_CAMA[fecha].
- **Botones de navegación**: Un botón lleva a INICIO, «GENERAL» lleva a el marcador «PORC_OCUP_GEN» (PORCENTAJES OCUPACIONAL), «HOSPITALIZACIÓN» lleva a el marcador «PORC_OCUP_HOS» (PORCENTAJES OCUPACIONAL), «SEXTO PISO» lleva a el marcador «PORC_OCUP_URG» (PORCENTAJES OCUPACIONAL), «OBSTETRICIA» lleva a el marcador «PORC_OCUP_OBS» (PORCENTAJES OCUPACIONAL) y «CUIDADO INTENSIVO» lleva a el marcador «PORC_OCUP_UCI» (PORCENTAJES OCUPACIONAL)

## Reglas de negocio
- **Filtro de página**: PRUEBA_ESTADOS_CAMA[codcama] no en ('321', '322')
- **Filtro de página (2)**: PRUEBA_ESTADOS_CAMA[SERVICIO] no en ('ATENCION DOMICILIARIA', 'HOSPITALIZACION PARCIAL', 'IMAGENES', 'QUIROFANO', 'UNIDAD NEUROCARDIOVASCULAR', 'URGENCIAS')
- **Filtro de página (3)**: no (PRUEBA_ESTADOS_CAMA[codcama] contiene 'EXP')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
