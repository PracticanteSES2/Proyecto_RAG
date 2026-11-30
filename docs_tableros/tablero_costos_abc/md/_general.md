---
tablero: TABLERO COSTOS ABC
pagina: GENERAL
nombre_funcional: Panel de gestión de costos por actividad clínica (CUPS)
bloque: General
tablas: [INFORME_COSTOS]
actualizado: 2026-11-30
version: 3
---

# GENERAL

## Propósito
Panel de gestión de costos por actividad clínica: analiza el costo real de los procedimientos, consultas y ayudas diagnósticas que presta la institución, con los códigos CUPS (Clasificación Única de Procedimientos en Salud) como referencia. Sus dos medidas cuentan actividades distintas de 2024 y de 2025.

El informe TABLERO COSTOS ABC del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO COSTOS ABC» y tiene 1 página en Power BI: Página 1. El modelo tiene 1 tabla, 2 medidas, 6 columnas calculadas y 0 relaciones. Los visuales y filtros de la página constan en el .pbix local (tableros/TABLERO COSTOS ABC).

## Fuentes de datos
- **INFORME_COSTOS**: Tabla del modelo en modo Import, con 24 columnas visibles: CODACTI, NOMACTIVIDAD, AREASERVICIOACTIV, CODSERVIPS, CUPS, AREASERVICIOIPS, AÑOCREA, MESCREA, FECHA, ACTIVIDAD, DELTASESCUPS, %DIF, validacion, COSTOVARIACION, ESTIMADOACT, ESTIMADOHIST, COSTOHIST, COSTOPRODUCESTI, COSTOPRODUCSES, COSTOEVITPRODUC, PORCENVARIACOMPRAS, COSTOACTUAL, %VAR, NOM_CUPS. Columnas calculadas: FECHA, ACTIVIDAD, %DIF, validacion, %VAR, NOM_CUPS. Guarda las medidas COSTOS_2024, COSTOS_2025. Sale de la consulta `SELECT * FROM planillaUsuario.dbo.VALOR_COSTO_ACTIVIDADES(NULL)`. Qué representa cada fila: por confirmar (el Word habla de actividades con su detalle de costo, sin decir si hay una fila por actividad y mes).
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 1 tabla hay 1 en modo Import. Según el Word del propietario, la tabla se carga con la función `planillaUsuario.dbo.VALOR_COSTO_ACTIVIDADES(NULL)` de la base de datos institucional.

## Definiciones
- **Medida COSTOS_2024**: Cuenta las actividades registradas (CODACTI distintos) con fecha en 2024; pese al nombre, no suma costos. Medida [COSTOS_2024] de la tabla INFORME_COSTOS; la fórmula DAX literal está en el diccionario.
- **Medida COSTOS_2025**: Cuenta las actividades registradas (CODACTI distintos) con fecha en 2025; pese al nombre, no suma costos. Medida [COSTOS_2025] de la tabla INFORME_COSTOS; la fórmula DAX literal está en el diccionario.

## Observaciones
- **Informe PBIP**: El informe está guardado como PBIP (informe y modelo semántico) en tableros/TABLERO COSTOS ABC. La tabla INFORME_COSTOS se carga en modo Import con `SELECT * FROM planillaUsuario.dbo.VALOR_COSTO_ACTIVIDADES(NULL)` (base DWSES), sin filtros en Power BI.
- **Qué se puede consultar**: Constan las 2 medidas del modelo con su fórmula (Definiciones y diccionario) y las tablas, columnas y relaciones. Las medidas [COSTOS_2024] y [COSTOS_2025] no las usa ningún visual del informe; la página cuenta actividades con DISTINCTCOUNT(INFORME_COSTOS[CODACTI]).
- **Página sin nombre propio**: «Página 1» es el nombre por defecto de Power BI; el informe no le puso un nombre de negocio.
- **Documentación del propietario**: El Word describe el propósito, la consulta de origen y los visuales; no define cada columna de costo ni las medidas. Lo pendiente debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-30 · v2**: Propósito, origen de datos y observaciones completados (fuente: Word «1 Documentacion Tablero Costos ABC.docx» / PBIP «TABLERO COSTOS ABC.pbix»).
- **2026-11-30 · v3**: Observación del .pbix reemplazada por el origen leído del modelo (fuente: PBIP «TABLERO COSTOS ABC.pbip», con modelo).
