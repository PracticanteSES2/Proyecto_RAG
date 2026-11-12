---
tablero: TABLERO COSTOS ABC
pagina: GENERAL
nombre_funcional: Costos por actividad (por confirmar)
bloque: General
tablas: [INFORME_COSTOS]
actualizado: 2026-11-12
version: 1
---

# GENERAL

## Propósito
Por el nombre del informe y la tabla INFORME_COSTOS, presenta costos por actividad (costeo ABC, por confirmar); sus dos medidas cuentan actividades distintas de 2024 y de 2025.

El informe TABLERO COSTOS ABC del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO COSTOS ABC» y tiene 1 página en Power BI: Página 1. El modelo tiene 1 tabla, 2 medidas, 6 columnas calculadas y 0 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **INFORME_COSTOS**: Tabla del modelo en modo Import, con 24 columnas visibles: CODACTI, NOMACTIVIDAD, AREASERVICIOACTIV, CODSERVIPS, CUPS, AREASERVICIOIPS, AÑOCREA, MESCREA, FECHA, ACTIVIDAD, DELTASESCUPS, %DIF, validacion, COSTOVARIACION, ESTIMADOACT, ESTIMADOHIST, COSTOHIST, COSTOPRODUCESTI, COSTOPRODUCSES, COSTOEVITPRODUC, PORCENVARIACOMPRAS, COSTOACTUAL, %VAR, NOM_CUPS. Columnas calculadas: FECHA, ACTIVIDAD, %DIF, validacion, %VAR, NOM_CUPS. Guarda las medidas COSTOS_2024, COSTOS_2025. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 1 tabla hay 1 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Definiciones
- **Medida COSTOS_2024**: Calcula el conteo de valores distintos de la columna CODACTI de INFORME_COSTOS, con los filtros de la fórmula. Significado de negocio por confirmar. Medida [COSTOS_2024] de la tabla INFORME_COSTOS; la fórmula DAX literal está en el diccionario.
- **Medida COSTOS_2025**: Calcula el conteo de valores distintos de la columna CODACTI de INFORME_COSTOS, con los filtros de la fórmula. Significado de negocio por confirmar. Medida [COSTOS_2025] de la tabla INFORME_COSTOS; la fórmula DAX literal está en el diccionario.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Qué se puede consultar**: Constan las 2 medidas del modelo con su fórmula (Definiciones y diccionario) y las tablas, columnas y relaciones. No consta qué medida o columna muestra cada página: por confirmar.
- **Página sin nombre propio**: «Página 1» es el nombre por defecto de Power BI; el informe no le puso un nombre de negocio.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
