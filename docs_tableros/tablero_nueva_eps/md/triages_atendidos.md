---
tablero: TABLERO NUEVA EPS
pagina: TRIAGES ATENDIDOS
nombre_funcional: Consolidado diario de atenciones de urgencias: total y Nueva EPS
bloque: Histórico
tablas: [%OCUPACIONAL, CONSULTAS_PRIORITARIAS, CONSULTA_URGENCIAS, OPORTUNIDAD_TRIAGE, PACIENTES_HOSPITALIZADOS, PACIENTES_OBSERVADOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection1e0f3b24ed4148767391
---

# TRIAGES ATENDIDOS

## Propósito
Muestra, para el día anterior, los triages atendidos, las consultas de urgencias (triage I a III), las consultas prioritarias, los pacientes observados y hospitalizados en urgencias y la ocupación de urgencias, en dos bloques: atención general y solo NUEVA EPS. Página visible del informe.

## Fuentes de datos
- **%OCUPACIONAL**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CASE WHEN cast(co.fechades as date) IS NULL THEN CAST(EC.fechades AS DATE) ELSE CAST(CO.FECHADES AS DATE) END = CAST(GE….
- **CONSULTAS_PRIORITARIAS**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CAST(CITAS_MEDICAS.CCMFECCIT AS DATE)=CAST(GETDATE()-1 AS DATE); CITAS_MEDICAS.CCMESTADO ='2'; CMANOMBRE LIKE '%PRIORITARIA%'; ….
- **CONSULTA_URGENCIAS**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_FOLIO.ADNINGRESO = DIM_INGRESO.OID; CAST(DIM_TRIAGE.HCTFECTRI AS DATE) = CAST(GETDATE()-1 AS DATE); DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); ….
- **OPORTUNIDAD_TRIAGE**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: DIM_HCNCLAURGTR.HCCODIGO NOT IN ('UA'); CAST(DIM_TRIAGE.HCTFECTRI AS DATE)=CAST(GETDATE()-1 AS DATE).
- **PACIENTES_HOSPITALIZADOS**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: cast(DIM_INGRESO.AINFECING as date) =cast(getdate()-1 as date); DIM_INGRESO.AINTIPING='2'; DIM_INGRESO.AINURGCON = '0'; ….
- **PACIENTES_OBSERVADOS**: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: CAST(DIM_INGRESO.AINFECING AS DATE) = CAST(GETDATE()-1 AS DATE); DIM_INGRESO.AINTIPING='1'; DIM_INGRESO.AINURGCON = '0'; ….

## Indicadores
- **Primera fecha: FECHA**: Mínimo de OPORTUNIDAD_TRIAGE[FECHA]. Unidad: fecha. Cálculo: MIN(OPORTUNIDAD_TRIAGE[FECHA]).
- **Triages atendidos**: Conteo de OPORTUNIDAD_TRIAGE[OID_TRIAGE]. Unidad: conteo. Cálculo: COUNT(OPORTUNIDAD_TRIAGE[OID_TRIAGE]).
- **Consultas urgencias**: Conteo de valores distintos de CONSULTA_URGENCIAS[OID_TRIAGE]. Unidad: conteo. Cálculo: DISTINCTCOUNT(CONSULTA_URGENCIAS[OID_TRIAGE]).
- **Consultas urgencias (2)**: Conteo de CONSULTA_URGENCIAS[OID_TRIAGE]. Unidad: conteo. Cálculo: COUNT(CONSULTA_URGENCIAS[OID_TRIAGE]).
- **Consultas prioritarias**: Conteo de valores distintos de CONSULTAS_PRIORITARIAS[PACNUMDOC]. Unidad: conteo. Cálculo: DISTINCTCOUNT(CONSULTAS_PRIORITARIAS[PACNUMDOC]).
- **Pacientes observados**: Conteo de valores distintos de PACIENTES_OBSERVADOS[PACNUMDOC]. Unidad: conteo. Cálculo: DISTINCTCOUNT(PACIENTES_OBSERVADOS[PACNUMDOC]).
- **Pacientes hospitalizados**: Conteo de valores distintos de PACIENTES_HOSPITALIZADOS[PACNUMDOC]. Unidad: conteo. Cálculo: DISTINCTCOUNT(PACIENTES_HOSPITALIZADOS[PACNUMDOC]).
- **Ocupación de urgencias**: Medida [%OCUPACIONALC]: suma de '%OCUPACIONAL'[OCUPADA] dividida entre la suma de '%OCUPACIONAL'[DISPONIBLE] (división directa, sin DIVIDE). Unidad: porcentaje. Cálculo: %OCUPACIONAL[%OCUPACIONALC]; medida: SUM('%OCUPACIONAL'[OCUPADA])/SUM('%OCUPACIONAL'[DISPONIBLE]).

## Visuales
- **Cuadro de texto CONSOLIDADO DIARIO DE | ATENCIONES DE URGENCIAS**: Texto: «CONSOLIDADO DIARIO DE | ATENCIONES DE URGENCIAS»
- **Tarjeta Primera fecha: FECHA**: Campos: Primera fecha: FECHA (MIN(OPORTUNIDAD_TRIAGE[FECHA]))
- **Cuadro de texto ATENCIÓN GENERAL**: Texto: «ATENCIÓN GENERAL»
- **Tarjeta Triages atendidos**: Campos: Triages atendidos (COUNT(OPORTUNIDAD_TRIAGE[OID_TRIAGE]))
- **Tarjeta Consultas urgencias**: Campos: Consultas urgencias (DISTINCTCOUNT(CONSULTA_URGENCIAS[OID_TRIAGE])). Filtros: CONSULTA_URGENCIAS[TIPO_TRIAGE] en ('I', 'II', 'III')
- **Tarjeta Triages atendidos (2)**: Campos: Triages atendidos (COUNT(OPORTUNIDAD_TRIAGE[OID_TRIAGE])). Filtros: OPORTUNIDAD_TRIAGE[ASEGURADORA] = 'NUEVA EPS'.
- **Tarjeta Consultas urgencias (2)**: Campos: Consultas urgencias (COUNT(CONSULTA_URGENCIAS[OID_TRIAGE])). Filtros: CONSULTA_URGENCIAS[ASEGURADORA] = 'NUEVA EPS'; CONSULTA_URGENCIAS[TIPO_TRIAGE] en ('I', 'II', 'III')
- **Cuadro de texto (Triages 1 - 2 - 3)**: Texto: «(Triages 1 - 2 - 3)»
- **Cuadro de texto (Triages 1 - 2 - 3) (2)**: Texto: «(Triages 1 - 2 - 3)»
- **Tarjeta Consultas prioritarias**: Campos: Consultas prioritarias (DISTINCTCOUNT(CONSULTAS_PRIORITARIAS[PACNUMDOC]))
- **Tarjeta Pacientes observados**: Campos: Pacientes observados (DISTINCTCOUNT(PACIENTES_OBSERVADOS[PACNUMDOC]))
- **Tarjeta Consultas prioritarias (2)**: Campos: Consultas prioritarias (DISTINCTCOUNT(CONSULTAS_PRIORITARIAS[PACNUMDOC])). Filtros: CONSULTAS_PRIORITARIAS[ASEGURADORA] = 'NUEVA EPS'.
- **Tarjeta Pacientes observados (2)**: Campos: Pacientes observados (DISTINCTCOUNT(PACIENTES_OBSERVADOS[PACNUMDOC])). Filtros: PACIENTES_OBSERVADOS[ASEGURADORA] = 'NUEVA EPS'.
- **Cuadro de texto (Triages 4 - 5)**: Texto: «(Triages 4 - 5)»
- **Cuadro de texto (Triages 4 - 5) (2)**: Texto: «(Triages 4 - 5)»
- **Tarjeta Pacientes hospitalizados**: Campos: Pacientes hospitalizados (DISTINCTCOUNT(PACIENTES_HOSPITALIZADOS[PACNUMDOC])). Filtros: PACIENTES_HOSPITALIZADOS[GASNOMBRE] = 'URGENCIAS'.
- **Tarjeta Ocupación de urgencias**: Campos: Ocupación de urgencias (%OCUPACIONAL[%OCUPACIONALC]). Filtros: %OCUPACIONAL[SERVICIO] en ('URGENCIAS', 'SEXTO PISO'); no (%OCUPACIONAL[codcama] contiene 'EXP')
- **Tarjeta Pacientes hospitalizados (2)**: Campos: Pacientes hospitalizados (DISTINCTCOUNT(PACIENTES_HOSPITALIZADOS[PACNUMDOC])). Filtros: PACIENTES_HOSPITALIZADOS[GASNOMBRE] = 'URGENCIAS'; PACIENTES_HOSPITALIZADOS[ASEGURADORA] = 'NUEVA EPS'.

## Reglas de negocio
- **Filtro de página**: OPORTUNIDAD_TRIAGE[DESCRI_TRIGE] en ('I', 'II', 'III', 'V', 'IV')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido de la página completado desde el PBIP: tablas, indicadores, visuales, filtros y navegación (fuente: PBIP «TABLERO NUEVA EPS»).
