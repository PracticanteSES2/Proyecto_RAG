---
tablero: TABLERO DE ATENCIONES INSTITUCIONALES
pagina: TRIAGES OBSTÉTRICOS
nombre_funcional: Volumen y clasificación de triages obstétricos
bloque: Histórico
tablas: [OPORTUNIDAD_TRIAGE, Calendario, TERCERO]
actualizado: 2026-11-30
version: 3
---

# TRIAGES OBSTÉTRICOS

## Propósito
Muestra cuántos triages obstétricos se hacen cada mes, compara los años y su distribución por clasificación. Es la entrada al grupo de páginas de obstetricia: desde aquí se llega a OPORTUNIDAD TRIAGE OBSTÉTRICO, CONSULTAS OBSTÉTRICAS, OBSERVACIONES OBSTETRICAS, PARTOS y ABORTOS.

## Fuentes de datos
- **OPORTUNIDAD_TRIAGE**: Triages desde 2023-01-01 hasta hoy con clasificación, asegurador, fecha, hora, día de la semana, grupo de edad y minutos de espera; excluye el código UA. Es la misma tabla de la página TRIAGE general.

## Indicadores
- **Total triages**: Número de triages obstétricos del año en curso. Tarjeta «TOTAL TRIAGES» con DISTINCTCOUNT(OPORTUNIDAD_TRIAGE[OID_TRIAGE]) y filtro de visual Calendario[Date] en el año actual (PBIP).
- **Triages por año**: Triages de un año fijo. Cálculo: TRIAGES_2025 = CALCULATE(COUNT(OPORTUNIDAD_TRIAGE[OID_TRIAGE]), YEAR(OPORTUNIDAD_TRIAGE[FECHA]) = 2025); igual para 2024 y 2026.
- **Promedio mensual triages**: Triages del periodo divididos entre el número del mes actual. Tarjeta «PROMEDIO MENSUAL TRIAGES» con [PROM_TRIAGE] = DISTINCTCOUNT(OPORTUNIDAD_TRIAGE[OID_TRIAGE])/MONTH(TODAY()) y filtro de visual en el año actual (PBIP).

## Visuales
- **Segmentadores**: ASEGURADOR, Año, Mes y casillas MAYORES DE EDAD / MENORES DE EDAD.
- **Gráfico de triages por mes**: Líneas «TRIAGES POR MES» con el número de triages por mes, una línea por año.
- **Tarjetas de triages**: «TOTAL TRIAGES» y «PROMEDIO MENSUAL TRIAGES».
- **Gráfico por clasificación**: Torta «TRIAGES por CLASIFICACIÓN» con la proporción de cada código obstétrico (I-G, II-G, III-G, IV-G y V-G).
- **Tabla de detalle anual**: Matriz de triages por año (filas) y mes (columnas).
- **Botones de navegación**: OPORTUNIDAD TRIAGE, CONSULTAS URGENCIAS, PACIENTES OBSERVADAS, PARTOS y ABORTOS; el botón de casa vuelve a INDICADORES.

## Reglas de negocio
- **Triage obstétrico**: Son los códigos con sufijo -G: I-G emergencia obstétrica, II-G urgencia médica obstétrica, III-G urgencia obstétrica, IV-G no urgente obstétrica y V-G consulta externa obstétrica.
- **Grupo de edad**: MENORES DE EDAD si la edad registrada en el triage es menor de 18 años; si no, MAYORES DE EDAD.
- **Agrupación de aseguradoras**: Nombres con NUEVA se agrupan como NUEVA EPS; SURA (sin seguros de vida ni Suramericana) como SURA; SANITAS (sin Colsanitas ni Medisanitas) como SANITAS; MALLAMAS como MALLAMAS; el resto conserva su nombre.

## Observaciones
- **Nombre de página**: Coincide con la página TRIAGES OBSTÉTRICOS del PBIP.
- **Filtro obstétrico no documentado**: Según el PBIP la página filtra OPORTUNIDAD_TRIAGE[DESCRI_TRIGE] a CONSULTA EXTERNA OBSTETRICA, EMERGENCIA OBSTETRICA, NO URGENTE OBSTETRICA, URGENCIA MEDICA OBSTETRICA y URGENCIA OBSTETRICA.
- **Medidas de año fijo**: Las medidas TRIAGES_2024/2025/2026 tienen el año escrito en la fórmula y no siguen al año seleccionado.
- **Total distinto a la torta**: Según el PBIP la tarjeta de total se limita al año actual y la torta a los años 2024 y 2025 (OPORTUNIDAD_TRIAGE[AÑO]); por eso no coinciden.

## Historial de cambios
- **2026-10-20 · v1**: Documentación inicial a partir de la documentación del propietario.
- **2026-10-28 · v2**: Diccionario y revisión contra el modelo y el informe.
- **2026-11-30 · v3**: Medidas de las tarjetas y filtros de página y de la torta confirmados en el PBIP (fuente: PBIP «TABLERO DE ATENCIONES INSTITUCIONALES»).
