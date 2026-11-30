---
tablero: TABLERO DE ATENCIONES INSTITUCIONALES
pagina: OBSERVACIONES OBSTETRICAS
nombre_funcional: Pacientes obstétricas en observación por mes
bloque: Histórico
tablas: [OBSERVADOS, Calendario, TERCERO]
actualizado: 2026-11-30
version: 3
---

# OBSERVACIONES OBSTETRICAS

## Propósito
Muestra cuántas pacientes obstétricas quedan en observación cada mes y compara los años. Se llega desde el botón PACIENTES OBSERVADAS de TRIAGES OBSTÉTRICOS y se vuelve con la flecha. Es distinta de la página PACIENTES OBSERVADOS general de urgencias.

## Fuentes de datos
- **OBSERVADOS**: Ingresos de urgencias (AINTIPING = 1) que no son de consulta (AINURGCON = 0), de las áreas de servicio 2 (urgencias) y 42 (gineco-obstetricia), desde 2022-01-01 hasta hoy; trae asegurador, área, grupo de edad y el triage del ingreso (HCENTRIAGE).

## Indicadores
- **Observados por año**: Ingresos en observación de un año fijo. Cálculo: OBSERVADOS_2025 = CALCULATE(COUNT(OBSERVADOS[HCENTRIAGE]), YEAR(OBSERVADOS[fecha]) = 2025); igual para 2024.
- **Promedio pacientes observados**: Total del año dividido por los meses con datos hasta hoy. Medida Promedio_OBS_Dinamico: usa el año seleccionado o, si no hay, el año anterior cerrado, y solo cuenta meses con actividad.
- **Observados año actual**: Pacientes en observación. Tarjeta «OBSERVADOS AÑO ACTUAL» con [TOTAL_OBS]: triages distintos (HCENTRIAGE) del año elegido o, sin año elegido, del año cerrado; no del año en curso como dice su rótulo.

## Visuales
- **Segmentadores**: ASEGURADOR, Año, Mes y casillas MAYORES DE EDAD / MENORES DE EDAD.
- **Gráfico de observados por mes**: Líneas «PACIENTES OBSERVADOS POR MES» con el conteo mensual, una línea por año.
- **Tarjetas de observados**: «OBSERVADOS AÑO ACTUAL» y «PROMEDIO PACIENTES OBSERVADOS».
- **Tabla de detalle anual**: Matriz de pacientes observados por año (filas) y mes (columnas).
- **Botón de regreso**: Flecha que vuelve a TRIAGES OBSTÉTRICOS.

## Reglas de negocio
- **Paciente observado**: Ingreso por urgencias que no es consulta (AINURGCON = 0) en urgencias o gineco-obstetricia.
- **Grupo de edad**: MENORES DE EDAD si la edad al ingreso es menor de 18 años; si no, MAYORES DE EDAD.
- **Agrupación de aseguradoras**: NUEVA EPS, SURA, SANITAS y MALLAMAS se agrupan por nombre igual que en los triages; el resto conserva su nombre.

## Observaciones
- **Nombre de página**: En Power BI la página se llama OBSERVACIONES OBSTETRICAS; la documentación del propietario la titula «PACIENTES OBSERVADOS OBSTETRICIA».
- **Filtro obstétrico no documentado**: Según el PBIP la página filtra OPORTUNIDAD_TRIAGE[DESCRI_TRIGE] a CONSULTA EXTERNA OBSTETRICA, EMERGENCIA OBSTETRICA, NO URGENTE OBSTETRICA, URGENCIA MEDICA OBSTETRICA y URGENCIA OBSTETRICA.
- **Columna MENORES repetida**: La consulta calcula dos veces la columna MENORES; en el modelo quedan MENORES y MENORES2.
- **Tarjeta año actual**: Según el PBIP la tarjeta usa [TOTAL_OBS], que sin año elegido muestra el año cerrado; el rótulo «AÑO ACTUAL» no coincide con el cálculo.

## Historial de cambios
- **2026-10-20 · v1**: Documentación inicial a partir de la documentación del propietario.
- **2026-10-28 · v2**: Diccionario y revisión contra el modelo y el informe.
- **2026-11-30 · v3**: Medida de la tarjeta y filtro de página confirmados en el PBIP (fuente: PBIP «TABLERO DE ATENCIONES INSTITUCIONALES»).
