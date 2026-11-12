---
tablero: TABLERO UNIDAD COORDINADA DE FRACTURAS
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [Base de datos, Registro de fracturas]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO UNIDAD COORDINADA DE FRACTURAS: qué es cada tabla, medida y columna clave del modelo «TABLERO UNIDAD COORDINADA DE FRACTURAS», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **Base de datos**: Tabla del modelo en modo Import, con 235 columnas visibles: UBICACIÓN, DOCUMENTO, PRIMER APELLIDO, SEGUNDO APELLIDO, PRIMER NOMBRE, SEGUNDO NOMBRE, GENERO, FECHA DE NACIMIENTO, EDAD, ESTADO CIVIL, RESIDENCIA, PROCEDENCIA, REGIMEN, ASEGURADOR, NOMBRE DEL ACUDIENTE, TELEFONO, POLIFARMARCIA, INGESTA DE LACTEOS, INGESTA DE ALCOHOL, NIVEL DE TABAQUISMO, PESO, TALLA, IMC, FECHA DE INGRESO, VIA DE INGRESO, USO DE GLUCOCORTICOIDES, DX DE ARTRITIS REUMATOIDE, PADRES CON FX DE CADERA, FRACTURA PREVIA, TRATAMIENTO ESPECIFICO PREVIO , VIT D/CALCIO PREVIA, RIESGO ANESTESICO ASA, ICM CHARLSON , BARTHEL PREVIO, FAC PREVIO, ESTADO COGNITIVO, FECHA DE FRACTURA ACTUAL, SITIO FRACTURA ACTUAL, TIPO DE FRACTURA, MECANISMO DE FRACTURA y 195 más. Columnas calculadas: rango_edad, ESCALA_BARTHEL, COMORBILIDAD_CHARLSON, TIPO_FRACTURA, RIESGO_CAIDAS_FAC, EVALUACION_FRAX_CADERA, ReadmisionUltimos3Meses. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: UCI/UCIN, # DE CONTROLES, 1 CONTROL FECHA , 10 CONTROL FECHA, 11 CONTROL FECHA, 12 CONTROL FECHA, 13 CONTROL FECHA, 2 CONTROL FECHA y 227 más.
- **Registro de fracturas**: Tabla del modelo en modo Import, con 30 columnas visibles: DOCUMENTO, FECHA DE INGRESO, FRACTURA PREVIA, FRACTURA ACTUAL, FECHA 1° CONTROL, CONTROL 1 NUEVA FRACTURA, FECHA 2° CONTROL, CONTROL 2 NUEVA FRACTURA, FECHA 3° CONTROL, CONTROL 3 NUEVA FRACTURA, FECHA 4° CONTROL, CONTROL 4 NUEVA FRACTURA, FECHA 5° CONTROL, CONTROL 5 NUEVA FRACTURA, FECHA 6° CONTROL, CONTROL 6 NUEVA FRACTURA, FECHA 7° CONTROL, CONTROL 7 NUEVA FRACTURA, FECHA 8° CONTROL, CONTROL 8 NUEVA FRACTURA, FECHA 9° CONTROL, CONTROL 9 NUEVA FRACTURA, FECHA 10° CONTROL, CONTROL 10 NUEVA FRACTURA, FECHA 11° CONTROL, CONTROL 11 NUEVA FRACTURA, FECHA 12° CONTROL, CONTROL 12 NUEVA FRACTURA, FECHA 13° CONTROL, CONTROL 13 NUEVA FRACTURA. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: CONTROL 1 NUEVA FRACTURA, CONTROL 10 NUEVA FRACTURA, CONTROL 11 NUEVA FRACTURA, CONTROL 12 NUEVA FRACTURA, CONTROL 13 NUEVA FRACTURA, CONTROL 2 NUEVA FRACTURA, CONTROL 3 NUEVA FRACTURA, CONTROL 4 NUEVA FRACTURA y 22 más.

## Columnas calculadas
- **Base de datos[COMORBILIDAD_CHARLSON]**: Por confirmar. Tipo: texto. Cálculo: `IF('Base de datos'[ICM CHARLSON ]>=0 && 'Base de datos'[ICM CHARLSON ]<=1,"AUSENCIA DE COMORBILIDAD",IF('Base de datos'[ICM CHARLSON ]=2,"COMORBILIDAD BAJA",IF('Base de datos'[ICM CHARLSON ]>=3,"COMORBILIDAD ALTA",IF(ISBLANK('Base de datos'[ICM CHARLSON ]),"SIN DATO"))))`. Se usa en: Por confirmar.
- **Base de datos[ESCALA_BARTHEL]**: Por confirmar. Tipo: texto. Cálculo: `IF('Base de datos'[BARTHEL]<20,"DEPENDENCIA TOTAL",IF('Base de datos'[BARTHEL]>=20 && 'Base de datos'[BARTHEL]<=60,"DEPENDENCIA SEVERA",IF('Base de datos'[BARTHEL]>=61 && 'Base de datos'[BARTHEL]<=90,"DEPENDENCIA MODERADA",IF('Base de datos'[BARTHEL]>=91 && 'Base de datos'[BARTHEL]<=99,"DEPENDENCIA ESCASA",IF('Base de datos'[BARTHEL]=100,"INDEPENDIENTE",IF(ISBLANK('Base de datos'[BARTHEL]),"SIN DATO"))))))`. Se usa en: Por confirmar.
- **Base de datos[EVALUACION_FRAX_CADERA]**: Por confirmar. Tipo: texto. Cálculo: `IF(ISBLANK('Base de datos'[FRAX CADERA])||'Base de datos'[FRAX CADERA]="NO APLICA"||'Base de datos'[FRAX CADERA]="SIN DATO","NO","SI")`. Se usa en: Por confirmar.
- **Base de datos[rango_edad]**: Por confirmar. Tipo: texto. Cálculo: `IF('Base de datos'[Edad]>=50 && 'Base de datos'[Edad]<=59,"50-59 años",if('Base de datos'[Edad]>=60 && 'Base de datos'[Edad]<=69,"60-69 años",if('Base de datos'[Edad]>=70 && 'Base de datos'[Edad]<=79,"70-79 años",if('Base de datos'[Edad]>=80,"Mayores de 80 años"))))`. Se usa en: Por confirmar.
- **Base de datos[ReadmisionUltimos3Meses]**: Por confirmar. Tipo: texto. Cálculo: `VAR FechaVisitaActual = 'Base de datos'[FECHA DE INGRESO] VAR PacienteActual = 'Base de datos'[DOCUMENTO] VAR FechaLimite = DATEADD('Base de datos'[FECHA DE EGRESO], -3, MONTH) VAR Readmisiones = CALCULATE( COUNTROWS('Base de datos'), 'Base de datos'[DOCUMENTO] = PacienteActual, 'Base de datos'[FECHA DE INGRESO] > FechaLimite, 'Base de datos'[FECHA DE INGRESO] < FechaVisitaActual ) RETURN IF(Readmisiones > 0, "Sí", "No")`. Se usa en: Por confirmar.
- **Base de datos[RIESGO_CAIDAS_FAC]**: Por confirmar. Tipo: texto. Cálculo: `IF('Base de datos'[FAC]=5,"DEAMBULACIÓN", IF('Base de datos'[FAC]=4,"DEAMBULACIÓN INDEPENDIENTE DE LA COMUNIDAD",IF('Base de datos'[FAC]=3,"ALREDEDORES DE LA CASA DE LA DEAMBULACIÓN O BARRIO",IF('Base de datos'[FAC]=2,"HOGAR DEAMBULACIÓN",IF('Base de datos'[FAC]=1,"DEAMBULACIÓN FUNCIONAL")))))`. Se usa en: Por confirmar.
- **Base de datos[TIPO_FRACTURA]**: Por confirmar. Tipo: texto. Cálculo: `IF(SEARCH("VERTEBRAL",'Base de datos'[SITIO FRACTURA ACTUAL],1,0),"VERTEBRAL",IF(SEARCH("CADERA",'Base de datos'[SITIO FRACTURA ACTUAL],1,0),"CADERA",IF(NOT(ISBLANK('Base de datos'[SITIO FRACTURA ACTUAL])),"NO VERTEBRAL")))`. Se usa en: Por confirmar.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_unidad_coordinada_de_fracturas.
