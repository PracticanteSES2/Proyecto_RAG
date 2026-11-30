---
tablero: TABLERO DE ATENCIONES INSTITUCIONALES
pagina: CONSULTAS SIN TRIAGE
nombre_funcional: Ingresos de urgencias atendidos sin triage
bloque: Histórico
tablas: [CONSULTAS SIN TRIAGE, Calendario]
actualizado: 2026-11-30
version: 3
---

# CONSULTAS SIN TRIAGE

## Propósito
Muestra los ingresos de urgencias que se atienden sin clasificación de triage, mes a mes y comparando años, con su promedio mensual y su porcentaje. Se llega con el botón CONSULTAS SIN TRIAGE de la página URGENCIAS.

## Fuentes de datos
- **CONSULTAS SIN TRIAGE**: Ingresos por urgencias (AINURGCON = 0) del área 2 (urgencias) desde 2024-01-01 hasta hoy, con su triage si existe, hora de llegada, admisión, primer folio y clasificación; CLASIFICACION_TRIAGE vale SIN TRIAGE cuando el ingreso no tiene triage. Se une al Calendario por FECHA (fecha de admisión).

## Indicadores
- **Promedio mensual**: Ingresos sin triage del año en curso divididos entre el número del mes actual. Tarjeta «PROMEDIO MENSUAL» con [PROM_SIN_TRIAGE] = DIVIDE(CALCULATE(COUNT('CONSULTAS SIN TRIAGE'[AINCONSEC]), YEAR('CONSULTAS SIN TRIAGE'[FECHA]) = YEAR(TODAY())), MONTH(TODAY())) y filtro de visual CLASIFICACION_TRIAGE = 'SIN TRIAGE' (PBIP).
- **Porcentaje sin triage**: Ingresos con clasificación SIN TRIAGE sobre el total de ingresos de la tabla. Tarjeta «%CONSULTAS SIN TRIAGE» con [%SIN_TR] (PBIP).
- **Consultas por mes**: Número de ingresos sin triage por mes. El gráfico y la matriz usan DISTINCTCOUNT('CONSULTAS SIN TRIAGE'[AINCONSEC]) con filtro CLASIFICACION_TRIAGE = 'SIN TRIAGE'; el gráfico excluye además 2023 (PBIP).

## Visuales
- **Segmentadores**: ASEGURADOR, Año y Mes.
- **Gráfico de consultas sin triage**: Líneas «CONSULTAS SIN TRIAGE» con el número por mes, una línea por año.
- **Tabla de detalle anual**: Matriz por año (filas) y mes (columnas).
- **Tarjetas**: «PROMEDIO MENSUAL» y «%CONSULTAS SIN TRIAGE».
- **Botón de regreso**: Flecha que vuelve a URGENCIAS.

## Reglas de negocio
- **Consulta sin triage**: Ingreso de urgencias sin registro de triage (CLASIFICACION_TRIAGE = SIN TRIAGE).
- **Ingresos excluidos**: No entran las cirugías programadas (causa de ingreso 11) ni los ingresos con AINESTADO 2 o 4.

## Observaciones
- **Nombre de página**: Coincide con la página CONSULTAS SIN TRIAGE del PBIP.
- **Medidas no documentadas**: Ninguno de los dos documentos lista las medidas; las de las tarjetas salen del catálogo del modelo.
- **Gráfico frente a porcentaje**: En la captura el promedio mensual coincide con la suma del año del gráfico dividida entre los meses transcurridos, mientras el porcentaje sin triage es 17,59 %; según el PBIP el gráfico y la tarjeta de promedio se filtran ambos a CLASIFICACION_TRIAGE = 'SIN TRIAGE' y el porcentaje se calcula sobre todos los ingresos de la tabla. La diferencia de la captura sigue sin explicación; por confirmar con el propietario.
- **Descripción distinta**: Un documento describe la página como consultas «con cita previa o en orden de llegada» sin revisión de gravedad; la consulta solo trae ingresos de urgencias.
- **Columna PRUEBA**: La fecha del primer folio se carga con el nombre PRUEBA.

## Historial de cambios
- **2026-10-20 · v1**: Documentación inicial a partir de la documentación del propietario.
- **2026-10-28 · v2**: Diccionario y revisión contra el modelo y el informe.
- **2026-11-30 · v3**: Medidas de las tarjetas y del gráfico confirmadas en el PBIP (fuente: PBIP «TABLERO DE ATENCIONES INSTITUCIONALES»).
