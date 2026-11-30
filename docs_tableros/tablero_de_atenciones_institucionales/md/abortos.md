---
tablero: TABLERO DE ATENCIONES INSTITUCIONALES
pagina: ABORTOS
nombre_funcional: Abortos e IVE registrados por mes
bloque: Histórico
tablas: [PARTOS_DRIVE, Calendario]
actualizado: 2026-11-30
version: 4
---

# ABORTOS

## Propósito
Muestra cuántos abortos se registran cada mes en los últimos tres años, separando la interrupción voluntaria del embarazo (IVE) del aborto no seguro. Se llega desde el botón ABORTOS de TRIAGES OBSTÉTRICOS y se vuelve con la flecha.

## Fuentes de datos
- **PARTOS_DRIVE**: El mismo archivo Excel de gestantes (partos MSPS) de epidemiología que usa la página PARTOS; los abortos son las filas cuyo tipo es ABORTO o IVE. Es la tabla de los filtros de esta página en el PBIR (PARTOS_DRIVE[Tipo de parto] y [FECHA_REAL]).

## Indicadores
- **Total abortos**: Abortos del año elegido o, sin año elegido, del año cerrado (año anterior al actual). Tarjeta «TOTAL ABORTOS» con [Total_Partos_Dinamico] = CALCULATE(COUNTROWS(PARTOS_DRIVE), REMOVEFILTERS('Calendario'), 'Calendario'[Año] = año elegido o cerrado); el filtro de la página la limita a los tipos ABORTO e IVE.
- **Promedio mensual de abortos**: Promedio de abortos por mes del año elegido o del año cerrado. Tarjeta «PROMEDIO MENSUAL ABORTOS» con [Promedio_Partos_Dinamico]: AVERAGEX por mes de COUNTROWS(PARTOS_DRIVE) en ese año, con el mismo filtro de página.

## Visuales
- **Selector tipo de aborto**: Botones «TIPO DE PARTO» con las opciones ABORTO e IVE que filtran la página.
- **Gráfico de abortos**: Líneas «ABORTOS» con el conteo (recuento de Documento) por mes, una línea por año.
- **Tabla de conteo de abortos**: Matriz de abortos por año (filas) y mes (columnas).
- **Tarjetas de abortos**: «TOTAL ABORTOS» y «PROMEDIO MENSUAL ABORTOS».
- **Botón de regreso**: Flecha que vuelve a TRIAGES OBSTÉTRICOS.

## Reglas de negocio
- **Tipos de aborto**: IVE es interrupción voluntaria del embarazo; ABORTO corresponde al aborto no seguro.

## Observaciones
- **Nombre de página**: Coincide con la página ABORTOS del PBIP.
- **Medidas no documentadas**: La documentación no lista medidas para esta página; según el PBIP las tarjetas usan las mismas medidas que PARTOS ([Total_Partos_Dinamico] y [Promedio_Partos_Dinamico]) y el gráfico y la matriz cuentan documentos distintos (DISTINCTCOUNT(PARTOS_DRIVE[Documento])).
- **Visuales rotos**: En la captura tres visuales de la parte superior muestran «Corregir esto» (error de campo). Por confirmar cuáles son.

## Historial de cambios
- **2026-10-20 · v1**: Documentación inicial a partir de la documentación del propietario.
- **2026-10-28 · v2**: Diccionario y revisión contra el modelo y el informe.
- **2026-11-03 · v3**: Tabla confirmada con los filtros de página del PBIR. Autor: agente dic-pendientes.
- **2026-11-30 · v4**: Medidas de las tarjetas confirmadas en el PBIP (fuente: PBIP «TABLERO DE ATENCIONES INSTITUCIONALES»).
