---
tablero: TABLERO COSTOS ABC
pagina: Página 1
nombre_funcional: Panel de gestión de costos por actividad clínica (CUPS)
bloque: Histórico
tablas: [INFORME_COSTOS]
actualizado: 2026-11-30
version: 3
id_pagina: fdbf0b8abb516308d03a
---

# Página 1

## Propósito
Única página del informe TABLERO COSTOS ABC. Analiza el costo real de los procedimientos, consultas y ayudas diagnósticas que presta la institución, con los códigos CUPS como referencia. Muestra el conteo de actividades registradas, su detalle de costos y su comportamiento mensual.

## Fuentes de datos
- **INFORME_COSTOS**: Resultado de la consulta `SELECT * FROM planillaUsuario.dbo.VALOR_COSTO_ACTIVIDADES(NULL)`, según el Word del propietario. Columnas usadas en los visuales: %VAR, ACTIVIDAD, AREASERVICIOACTIV, AREASERVICIOIPS, CODACTI, CODSERVIPS, COSTOEVITPRODUC, COSTOHIST, COSTOPRODUCESTI, COSTOPRODUCSES, COSTOVARIACION, CUPS, DELTASESCUPS, NOM_CUPS, FECHA.

## Indicadores
- **ACTIVIDADES REGISTRADAS**: Conteo de las actividades registradas que realiza el hospital, en número de actividades distintas. Cálculo: DISTINCTCOUNT(INFORME_COSTOS[CODACTI]).

## Visuales
- **Tarjeta ACTIVIDADES REGISTRADAS**: Muestra el conteo de las actividades registradas que se realizan en el hospital. Campos: ACTIVIDADES REGISTRADAS (DISTINCTCOUNT(INFORME_COSTOS[CODACTI])).
- **Tabla ACTIVIDAD1**: Detalle de las actividades o servicios que presta el hospital con sus costos, ordenada por actividad ascendente. Campos: ACTIVIDAD1 (INFORME_COSTOS[ACTIVIDAD]), SERVICIO IPS (INFORME_COSTOS[CODSERVIPS]), CUPS (INFORME_COSTOS[CUPS]), COSTO VARIABLE (INFORME_COSTOS[COSTOVARIACION]), COSTO (INFORME_COSTOS[COSTOHIST]), DELTA SES CUPS (INFORME_COSTOS[DELTASESCUPS]), COSTO APROV. PROD. (INFORME_COSTOS[COSTOPRODUCESTI]), COSTO PRODUCTO SES (INFORME_COSTOS[COSTOPRODUCSES]), AHORRO REUSO SES (INFORME_COSTOS[COSTOEVITPRODUC]), VAR. COMPRAS M/M (INFORME_COSTOS[%VAR]).
- **Gráfico de líneas ACTIVIDADES REGISTRADAS POR MES**: Comportamiento mensual del registro de actividades, con una línea por año. Campos: FECHA Mes en el eje (INFORME_COSTOS[FECHA] (Mes)), FECHA Año como serie (INFORME_COSTOS[FECHA] (Año)), Recuento de CODACTI1 (DISTINCTCOUNT(INFORME_COSTOS[CODACTI])).
- **Segmentaciones**: Cuatro listas desplegables que filtran la página: CENTRO DE COSTOS (INFORME_COSTOS[AREASERVICIOACTIV]), AREA SERVICIO IPS (INFORME_COSTOS[AREASERVICIOIPS]), ACTIVIDAD (INFORME_COSTOS[ACTIVIDAD]) y CUPS (INFORME_COSTOS[NOM_CUPS]).

## Reglas de negocio
- **Exclusión de áreas bloqueadas**: La segmentación AREA SERVICIO IPS no ofrece las áreas cuyo nombre contiene «BLOQUEADO».

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el nombre de la página. Por confirmar.
- **Últimos 3 años**: El Word dice que el gráfico de líneas muestra cada mes de los últimos 3 años. Ni el visual, ni la página, ni el informe, ni el modelo filtran años: la tabla se carga con `VALOR_COSTO_ACTIVIDADES(NULL)` sin condición de fecha. Si el límite existe, lo aplica esa función SQL, cuyo código no está en el PBIP. Por confirmar con quien mantiene la función.
- **Página sin nombre propio**: «Página 1» es el nombre por defecto de Power BI; el informe no le puso un nombre de negocio.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Indicadores, visuales, segmentaciones y fuente completados (fuente: Word «1 Documentacion Tablero Costos ABC.docx» / PBIP «TABLERO COSTOS ABC.pbix»).
- **2026-11-30 · v3**: Revisado el límite de 3 años contra el modelo (fuente: PBIP «TABLERO COSTOS ABC.pbip», con modelo).
