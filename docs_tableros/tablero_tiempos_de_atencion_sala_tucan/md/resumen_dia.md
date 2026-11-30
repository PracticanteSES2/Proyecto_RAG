---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: RESUMEN DIA
nombre_funcional: Resumen día, versión alterna (página oculta) (Sala Tucán)
bloque: Día
tablas: [CONSULTAS_DIA, CONSULTA_URGENCIAS, HOSPITALIZACION_DIA, TIEMPO_EGRESO_DIA, TIEMPO_PARA_EGRESO, TRIAGES_DIA]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectione10013890a6db7bc8f6f
---

# RESUMEN DIA

## Propósito
Versión alterna del resumen del día, titulada «TIEMPOS DE ATENCIÓN SALA TUCÁN». Tiene el mismo diagrama con botones y los mismos indicadores que RESUMEN_D, más el tiempo entre triage y admisión. Ningún botón lleva a esta página; solo se ve en modo edición y parece una versión anterior de RESUMEN_D.

## Fuentes de datos
- **CONSULTAS_DIA**: Triages de hoy con su admisión y su primer folio de historia clínica; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **CONSULTA_URGENCIAS**: Triages desde el 01/01/2023 con admisión no anulada y su primer folio; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) BETWEEN '2023-01-01' AND CAST(GETDATE() AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **HOSPITALIZACION_DIA**: Por confirmar. Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: OidCatServicio = 188; ServicioOid = 1; FecAsigCama IS NOT NULL; ….
- **TIEMPO_EGRESO_DIA**: Órdenes de salida de hoy de todas las unidades; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….
- **TIEMPO_PARA_EGRESO**: Órdenes de salida desde el 01/01/2023 de todas las unidades; FECHA es la fecha de la orden; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: Z.ADNINGRESO = B.OID; Q.ADNINGRES = B.OID; C.ADNINGRESO=B.AINCONSEC; ….
- **TRIAGES_DIA**: Triages registrados hoy, excepto el código UA; tabla en DirectQuery. Según el PBIP de Sala Tucán: Tabla en DirectQuery con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE() AS DATE); ( EXISTS (SELECT 1 FROM DGEMPRES10.DBO.HPNESTANC TU_E INNER JOIN DGEMPRES10.DBO.HPNDEFCAM TU_C ON TU_E.HPNDEFCAM = TU_C…; ….

## Indicadores
- **Tiempo entre triage y admisión facturación**: Minutos entre el registro del triage y la admisión, para los triages de hoy. AVERAGE(CONSULTAS_DIA[TRIAGE_ADM]); solo aparece en esta página.
- **Indicadores comunes con RESUMEN_D**: Tiempo promedio para triage, para consulta urgencias, para el egreso y para hospitalización se calculan igual que en RESUMEN_D.

## Visuales
- **Títulos del diagrama**: Título «TIEMPOS DE ATENCIÓN SALA TUCÁN» y rótulos «TRIAGE I, II Y III» junto al botón de consultas y «TRIAGE IV Y V» junto al botón de consultas prioritarias.
- **Tarjetas y medidores del día**: Tiempo para triage, tiempo entre triage y admisión facturación y tiempo para consulta en minutos; medidor de egreso en minutos y medidor de hospitalización en horas.
- **Botones de navegación**: Llevan a TIEMPOS TRIAGE DIA, ADMISIONES DIA, CONSULTAS DIA, CONSULTAS PRIORITARIAS, INGRESOS DIA, PACIENTES EN OBSERVACION, INTERCONSULTAS DIA, LABORATORIOS, IMAGENES DIA, HOSPITALIZACION DIA, EGRESOS DIA, MAPA DE CALOR TRIAGE y RESUMEN.
- **Nombres de campos**: Nombres de los campos en el informe: tarjeta «Última fecha: FECHA»; tarjeta «TIEMPO PROMEDIO PARA CONSULTA URGENCIAS»; medidor «TIEMPO PROMEDIO PARA HOSPITALIZACIÓN»; medidor «TIEMPO PROMEDIO PARA EL EGRESO».

## Reglas de negocio
- **Filtros de los indicadores**: Los indicadores tienen los mismos filtros que en RESUMEN_D, incluidos los que no tienen efecto.

## Observaciones
- **Vigencia de la página**: Por confirmar si RESUMEN DIA debe seguir en el informe. Si se conserva, el indicador de triage a admisión podría pasarse a RESUMEN_D.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
