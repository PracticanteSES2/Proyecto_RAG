---
tablero: TABLERO NUEVA EPS
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [%OCUPACIONAL, ATENCIONES_GINECO, CIRUGIAS, CONSULTA_URGENCIAS, CONSULTAS_PRIORITARIAS, OPORTUNIDAD_TRIAGE, PACIENTES_HOSPITALIZADOS, PACIENTES_OBSERVADOS, PARTOS, REFERENCIA]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO NUEVA EPS: qué es cada tabla, medida y columna clave del modelo «TABLERO NUEVA EPS», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **%OCUPACIONAL**: Tabla del modelo en modo Import, con 6 columnas visibles: codcama, FECHA, SERVICIO, estado, OCUPADA, DISPONIBLE. Columnas calculadas: OCUPADA, DISPONIBLE. Guarda las medidas %OCUPACIONALC. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: codcama, DISPONIBLE, estado, FECHA, OCUPADA, SERVICIO.
- **ATENCIONES_GINECO**: Tabla del modelo en modo Import, con 6 columnas visibles: PACNUMDOC, NUM_INGRESO, GDENOMBRE, MES_INGRESO, HORA_INGRESO, ASEGURADORA. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: ASEGURADORA, GDENOMBRE, HORA_INGRESO, MES_INGRESO, NUM_INGRESO, PACNUMDOC.
- **CIRUGIAS**: Tabla del modelo en modo Import, con 18 columnas visibles: CEDULA, FECHA_CIRUGIA, PRIMER_NOMBRE, SEGUNDO_NOMBRE, PRIMER_APELLIDO, SEGUNDO APELLIDO, Sexo, CIRUJANO, ESPECIALIDAD, ASEGURADOR, INGRESO, DIAGNOSTICO, NOM_DIAGNOSTICO, CIRUGIA, CUPS, TIPO, TIPO_INGRESO, ASEGURADORA. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: ASEGURADOR, ASEGURADORA, CEDULA, CIRUGIA, CIRUJANO, CUPS, DIAGNOSTICO, ESPECIALIDAD y 10 más.
- **CONSULTA_URGENCIAS**: Tabla del modelo en modo Import, con 14 columnas visibles: ASEGURADORA, tiempo_consulta, OID_TRIAGE, DOCUMENTO, TIPO_TRIAGE, NOM1, NOM2, NOM3, NOM4, ENTNOMBRE, LLEGADA_PORTERO, FECHA_TRIAGE, FECHA_ADMISION, FECHA_FOLIO. Columnas calculadas: tiempo_consulta. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: ASEGURADORA, DOCUMENTO, ENTNOMBRE, FECHA_ADMISION, FECHA_FOLIO, FECHA_TRIAGE, LLEGADA_PORTERO, NOM1 y 6 más.
- **CONSULTAS_PRIORITARIAS**: Tabla del modelo en modo Import, con 6 columnas visibles: PACNUMDOC, CCMPACNOM, FECHA_CITA_ASIGNADA, CMANOMBRE, GDENOMBRE, ASEGURADORA. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: ASEGURADORA, CCMPACNOM, CMANOMBRE, FECHA_CITA_ASIGNADA, GDENOMBRE, PACNUMDOC.
- **OPORTUNIDAD_TRIAGE**: Tabla del modelo en modo Import, con 17 columnas visibles: ASEGURADORA, OID_TRIAGE, GPADOCUME, HCCODIGO, GPANOMBRE, GPASEGNOM, GPAAPELLI, GPASEGAPE, ENTNOMBRE, LLEGADA_PORTERO, FECHA_TRIAGE, DESCRI_TRIGE, HORA, MIN, AÑO, MES, FECHA. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: ASEGURADORA, AÑO, DESCRI_TRIGE, ENTNOMBRE, FECHA, FECHA_TRIAGE, GPAAPELLI, GPADOCUME y 9 más.
- **PACIENTES_HOSPITALIZADOS**: Tabla del modelo en modo Import, con 5 columnas visibles: PACNUMDOC, GDENOMBRE, FECHA_INGRESO, GASNOMBRE, ASEGURADORA. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: ASEGURADORA, FECHA_INGRESO, GASNOMBRE, GDENOMBRE, PACNUMDOC.
- **PACIENTES_OBSERVADOS**: Tabla del modelo en modo Import, con 5 columnas visibles: PACNUMDOC, GDENOMBRE, FECHA_INGRESO, ASEGURADORA, GASNOMBRE. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: ASEGURADORA, FECHA_INGRESO, GASNOMBRE, GDENOMBRE, PACNUMDOC.
- **PARTOS**: Tabla del modelo en modo Import, con 26 columnas visibles: ate_oid, ate_fecha, genPacien, adnIngreso, ate_procede, ate_conducta, ate_estadoA, ate_formTerEmb, ate_ccesarea, ate_fechaPar, ate_horaPar, ate_analgesia, ate_caunAnalg, genMedico, ate_diagIngreso, ate_diagEgreso, diagIngreso, diagEgreso, usu_oid, veces, GDENOMBRE, FECHA, TIPO_PARTO, ASEGURADORA, Cesareas, PARTOS. Columnas calculadas: TIPO_PARTO, Cesareas, PARTOS. Guarda las medidas RELACION_PARTOS_VAGINALES_CESAREA. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: adnIngreso, ASEGURADORA, ate_analgesia, ate_caunAnalg, ate_ccesarea, ate_conducta, ate_diagEgreso, ate_diagIngreso y 18 más.
- **REFERENCIA**: Tabla del modelo en modo Import, con 11 columnas visibles: OID, DEPENDENCIAOID, PACIENTEIDEN, FECHALLAM, FECHALLEG, ESTADOSOID, PRESTADORESOID, MEDICOOID, NOMBRE_ESTADO, NOMBRE_CAUSA, ASEGURADORA. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: ASEGURADORA, DEPENDENCIAOID, ESTADOSOID, FECHALLAM, FECHALLEG, MEDICOOID, NOMBRE_CAUSA, NOMBRE_ESTADO y 3 más.

## Medidas
- **[%OCUPACIONALC]**: Medida %OCUPACIONALC. Calcula la división de la suma de la columna OCUPADA de %OCUPACIONAL entre la suma de la columna DISPONIBLE de %OCUPACIONAL. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: %OCUPACIONAL. Cálculo: `SUM('%OCUPACIONAL'[OCUPADA])/SUM('%OCUPACIONAL'[DISPONIBLE])`. Se usa en: Por confirmar.
- **[RELACION_PARTOS_VAGINALES_CESAREA]**: Medida RELACION_PARTOS_VAGINALES_CESAREA. Calcula la división de la suma de la columna PARTOS de PARTOS entre la suma de la columna Cesareas de PARTOS. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: PARTOS. Cálculo: `SUM(PARTOS[PARTOS])/SUM(PARTOS[Cesareas])`. Se usa en: Por confirmar.

## Columnas calculadas
- **%OCUPACIONAL[DISPONIBLE]**: Por confirmar. Tipo: entero. Cálculo: `IF('%OCUPACIONAL'[estado]="OCUPADA" || '%OCUPACIONAL'[estado]="1" || '%OCUPACIONAL'[estado]="DESOCUPADA" || '%OCUPACIONAL'[estado]="MANTENIMIENTO" || '%OCUPACIONAL'[estado]="2" || '%OCUPACIONAL'[estado]="5" || '%OCUPACIONAL'[estado]="DISPONIBLE",1,0)`. Se usa en: las medidas [%OCUPACIONALC].
- **%OCUPACIONAL[OCUPADA]**: Por confirmar. Tipo: entero. Cálculo: `IF('%OCUPACIONAL'[estado]="OCUPADA" || '%OCUPACIONAL'[estado]="2",1,0)`. Se usa en: las medidas [%OCUPACIONALC].
- **CONSULTA_URGENCIAS[tiempo_consulta]**: Por confirmar. Tipo: entero. Cálculo: `DATEDIFF(CONSULTA_URGENCIAS[FECHA_TRIAGE],CONSULTA_URGENCIAS[FECHA_ADMISION],MINUTE)`. Se usa en: Por confirmar.
- **PARTOS[Cesareas]**: Por confirmar. Tipo: entero. Cálculo: `IF(PARTOS[TIPO_PARTO]="CESAREA",1,0)`. Se usa en: las medidas [RELACION_PARTOS_VAGINALES_CESAREA].
- **PARTOS[PARTOS]**: Por confirmar. Tipo: entero. Cálculo: `IF(PARTOS[TIPO_PARTO]="VAGINAL" && NOT(ISBLANK(PARTOS[TIPO_PARTO])),1,0)`. Se usa en: las medidas [RELACION_PARTOS_VAGINALES_CESAREA].
- **PARTOS[TIPO_PARTO]**: Por confirmar. Tipo: texto. Cálculo: `IF(PARTOS[ate_formTerEmb]="CS","CESAREA",IF(PARTOS[ate_formTerEmb]<>"CS"&& NOT(ISBLANK(PARTOS[ate_formTerEmb]))&& (PARTOS[ate_formTerEmb]="NA" ||PARTOS[ate_formTerEmb]="PE" || PARTOS[ate_formTerEmb]="PI"),"VAGINAL"))`. Se usa en: Por confirmar.

## Relaciones
- **OPORTUNIDAD_TRIAGE[OID_TRIAGE] → CONSULTA_URGENCIAS[OID_TRIAGE]**: Uno a uno, filtro en ambos sentidos entre OPORTUNIDAD_TRIAGE y CONSULTA_URGENCIAS, activa.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_nueva_eps.
