---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: INICIO TRATAMIENTO HISTORICOS
nombre_funcional: Inicio de tratamiento, histórico (Sala Tucán)
bloque: Histórico
tablas: [CONSULTA_URGENCIAS, Calendario, INICIO_TRAT_HIST]
actualizado: 2026-11-30
version: 2
id_pagina: 2cdb8fc1032e1a2b4e9b
---

# INICIO TRATAMIENTO HISTORICOS

## Propósito
Muestra por año y mes la cantidad de ingresos y el tiempo promedio para el inicio del tratamiento, medido entre la consulta (primer folio) y el ingreso por enfermería (inicio de la estancia). Es el equivalente histórico de INGRESOS DIA. Se llega desde RESUMEN y desde MAPA DE CALOR TRATAMIENTOS.

## Fuentes de datos
- **CONSULTA_URGENCIAS**: Triages desde el 01/01/2023 con admisión no anulada y su primer folio; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **INICIO_TRAT_HIST**: Ingresos desde el 01/01/2023 con primer folio en urgencias e ingreso por enfermería; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: B.ADNINGRES = A.OID; Z.ADNINGRESO = A.OID; (CAST(Z.HCFECFOL AS date)BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE)); ….

## Indicadores
- **Ingresos**: Número de filas con documento y tiempo menor que 241 minutos. CALCULATE(COUNT(INICIO_TRAT_HIST[DOCUMENTO]), INICIO_TRAT_HIST[TIEMPO_INGRESO] < 241).
- **Tiempo promedio para inicio de tratamiento**: Minutos entre el primer folio en urgencias y el inicio de la estancia (HESFECING). CALCULATE(AVERAGE(INICIO_TRAT_HIST[TIEMPO_INGRESO]), INICIO_TRAT_HIST[TIEMPO_INGRESO] < 241).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha de admisión.
- **Gráfico de ingresos y tiempo por mes**: Columnas INGRESOS y línea TIEMPO PROMEDIO PARA INICIO DE TRATAMIENTO en minutos, por año y mes. Filtro: TIEMPO_INGRESO menor que 241; su filtro sobre CONSULTA_URGENCIAS[TIPO_TRIAGE] no tiene efecto.
- **Botones de navegación**: Llevan a RESUMEN (regreso) y a MAPA DE CALOR TRATAMIENTOS.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Año», «Date Mes», «Date Día».

## Reglas de negocio
- **Límite de 4 horas**: Se excluyen del gráfico los tiempos de 241 minutos o más; los valores negativos no se excluyen.

## Observaciones
- **Conteo de ingresos**: Se cuentan filas con documento, no pacientes ni ingresos distintos. Por confirmar si debe ser un conteo distinto de ingresos.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
