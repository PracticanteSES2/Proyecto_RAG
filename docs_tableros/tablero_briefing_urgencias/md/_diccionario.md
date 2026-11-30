---
tablero: TABLERO BRIEFING URGENCIAS
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [CAMAS_URGENCIAS, ORDENES_HOSPITALIZACION, ORDENES_SALIDA]
actualizado: 2026-11-30
version: 3
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO BRIEFING URGENCIAS: qué es cada tabla, medida y columna clave del modelo «TABLERO BRIEFING URGENCIAS», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **CAMAS_URGENCIAS**: Tabla del modelo en modo DirectQuery, con 18 columnas visibles: OID, CAMA, HCAESTADO, PACIENTE, SEXO, TIPO_PLAN, GDENOMBRE, TIEMPO_URGENCIAS, ADNINGRESO, PACNUMDOC, EDAD, RANGO_EDAD, TIENE_AUTORIZACION, AUTORIZACION, CUOTA_MODERADORA, COPAGO, ACOMPANANTE, AINOBSERV. Columnas calculadas: RANGO_EDAD. Qué representa cada fila: una cama (DGEMPRES10.DBO.HPNDEFCAM) del subgrupo HPNSUBGRU = 16 ocupada (HCAESTADO = 2) con un ingreso asociado, con los datos del paciente, su plan (GENDETCON) y su autorización (consulta SQL en DirectQuery). Origen: consulta SQL sobre DGEMPRES10.DBO.HPNDEFCAM, DGEMPRES10.DBO.ADNINGRESO, DGEMPRES10.DBO.GENPACIEN, DGEMPRES10.DBO.GENDETCON, DGEMPRES10.DBO.GENTERCER en la base DWSES (DirectQuery). Granularidad: una fila por cama ocupada. Columnas principales: ACOMPANANTE, ADNINGRESO, AINOBSERV, AUTORIZACION, CAMA, COPAGO, CUOTA_MODERADORA, EDAD y 10 más.
- **ORDENES_HOSPITALIZACION**: Tabla del modelo en modo DirectQuery, con 12 columnas visibles: NOMBRE, DOCUMENTO, GENPACIEN, TIEMPO_PARA_HOSPITALIZACION, HORA_SOLICITUD, HORA_ASIGNACION, HORA_INGRESO, GEEDESCRI, CAMA_ASIGNADA, CAMA_OCUPADA, TIEMPO_ESPERA, ASEGURADORA. Qué representa cada fila: una solicitud de servicio de PLANILLAUSUARIO.dbo.DnSoliServicio_new con OidCatServicio = 188, ServicioOid = 1 y EstadoOid 1, 2 o 3, de un ingreso con estancia abierta (HESFECSAL vacía) en una cama del subgrupo 16, con la última especialidad del folio distinta de medicina general y enfermería. Origen: consulta SQL sobre PLANILLAUSUARIO.dbo.DnSoliServicio_new, DGempres10.dbo.ADNINGRESO, DGempres10.dbo.HPNESTANC, DGempres10.dbo.HPNDEFCAM, DGEMPRES10.DBO.GENPACIEN en la base DWSES (DirectQuery). Granularidad: una fila por solicitud y estancia. Columnas principales: ASEGURADORA, CAMA_ASIGNADA, CAMA_OCUPADA, DOCUMENTO, GEEDESCRI, GENPACIEN, HORA_ASIGNACION, HORA_INGRESO y 4 más.
- **ORDENES_SALIDA**: Tabla del modelo en modo DirectQuery, con 6 columnas visibles: PACNUMDOC, GPANOMCOM, OID, TIEMPO_PARA_EGRESO, HORA_CIERRE, GDENOMBRE. Qué representa cada fila: un folio (HCNFOLIO) con indicador médico de tipo 5 o 6, área de servicio 2, médico asignado y servicio 16, cruzado con PLANILLAUSUARIO.DBO.Et_ConsultaGrl, con los minutos desde el folio hasta ahora. Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.Et_ConsultaGrl, DGempres10.DBO.hcnfolio, DGempres10.DBO.hcnindmed, DGEMPRES10.DBO.ADNINGRESO, DGEMPRES10.DBO.GENPACIEN en la base DWSES (DirectQuery). Granularidad: una fila por folio e indicador del ingreso. Columnas principales: GDENOMBRE, GPANOMCOM, HORA_CIERRE, OID, PACNUMDOC, TIEMPO_PARA_EGRESO.

## Columnas calculadas
- **CAMAS_URGENCIAS[RANGO_EDAD]**: Rango según CAMAS_URGENCIAS[EDAD]: «MENORES DE EDAD» de 0 a 17 años, «18 A 65 AÑOS» de 18 a 65 y «MAYORES DE 65 AÑOS» desde 66. Tipo: texto. Cálculo: `IF(CAMAS_URGENCIAS[EDAD]>=0 && CAMAS_URGENCIAS[EDAD]<=17,"MENORES DE EDAD",IF(CAMAS_URGENCIAS[EDAD]>=18 && CAMAS_URGENCIAS[EDAD]<=65,"18 A 65 AÑOS",IF(CAMAS_URGENCIAS[EDAD]>65,"MAYORES DE 65 AÑOS")))`. Se usa en: DATOS › Gráfico circular «RANGO EDAD».

## Columnas clave
- **CAMAS_URGENCIAS[ACOMPANANTE]**: «TIENE ACOMPAÑANTE» cuando el campo AINACUDIE del ingreso no está vacío; vacío en otro caso (consulta SQL). Tipo: texto. Valores: TIENE ACOMPAÑANTE o vacío. Se usa en: DATOS › Tabla «DOCUMENTO».
- **CAMAS_URGENCIAS[ADNINGRESO]**: Identificador del ingreso que ocupa la cama (HPNDEFCAM.ADNINGRESO); DISTINCTCOUNT de esta columna es el número de pacientes de las tarjetas y gráficos de DATOS. Tipo: entero. Se usa en: DATOS › Tarjeta «MUJERES»; DATOS › Tarjeta «HOMBRES»; DATOS › Tarjeta «CONTRIBUTIVO»; DATOS › Tarjeta «SUBSIDIADO»; DATOS › Gráfico circular «RANGO EDAD»; DATOS › Gráfico circular «EPS».
- **CAMAS_URGENCIAS[AINOBSERV]**: Observación registrada en el ingreso (ADNINGRESO.AINOBSERV), según la consulta SQL. Tipo: texto. Valores: Por confirmar. Se usa en: DATOS › Tabla «DOCUMENTO».
- **CAMAS_URGENCIAS[AUTORIZACION]**: Número de autorización del ingreso (ADNINGRESO.AINNUMAUT), según la consulta SQL. Tipo: texto. Valores: Por confirmar. Se usa en: DATOS › Tabla «DOCUMENTO».
- **CAMAS_URGENCIAS[CAMA]**: Código de la cama (HPNDEFCAM.HCACODIGO); en DATOS se rotula «CAMA OCUPADA». Tipo: texto. Valores: Por confirmar. Se usa en: DATOS › Tabla «DOCUMENTO».
- **CAMAS_URGENCIAS[COPAGO]**: «DEBE REALIZAR COPAGO» cuando ADNINGRESO.AINLIQCOP = 1; vacío en otro caso (consulta SQL). Tipo: texto. Valores: DEBE REALIZAR COPAGO o vacío. Se usa en: DATOS › Segmentación de CAMAS_URGENCIAS[COPAGO].
- **CAMAS_URGENCIAS[EDAD]**: Años entre la fecha de nacimiento del paciente (GPAFECNAC) y hoy: `DATEDIFF(YEAR, C.GPAFECNAC, GETDATE())` en la consulta SQL (diferencia de años calendario). Tipo: entero. Se usa en: DATOS › Tabla «DOCUMENTO».
- **CAMAS_URGENCIAS[GDENOMBRE]**: Nombre del plan o contrato del paciente (GENDETCON.GDENOMBRE); en DATOS se rotula «EPS». Tipo: texto. Valores: Por confirmar. Se usa en: DATOS › Segmentación de CAMAS_URGENCIAS[GDENOMBRE]; DATOS › Tabla «DOCUMENTO»; DATOS › Gráfico circular «EPS».
- **CAMAS_URGENCIAS[PACIENTE]**: Nombre completo del paciente (GENPACIEN.GPANOMCOM); dato personal, sus valores no se documentan. Tipo: texto. Valores: no se documentan (dato personal). Se usa en: DATOS › Tabla «DOCUMENTO».
- **CAMAS_URGENCIAS[PACNUMDOC]**: Documento del paciente (GENPACIEN.PACNUMDOC); dato personal, sus valores no se documentan. Tipo: texto. Valores: no se documentan (dato personal). Se usa en: DATOS › Tabla «DOCUMENTO».
- **CAMAS_URGENCIAS[SEXO]**: Sexo del paciente según la consulta SQL: MUJER si GPASEXPAC = 2 y HOMBRE si GPASEXPAC = 1. Tipo: texto. Valores: MUJER, HOMBRE. Se usa en: DATOS › Tarjeta «MUJERES»; DATOS › Tarjeta «HOMBRES»; DATOS › Segmentación de CAMAS_URGENCIAS[SEXO].
- **CAMAS_URGENCIAS[TIEMPO_URGENCIAS]**: Minutos desde la fecha de ingreso (ADNINGRESO.AINFECING) hasta ahora: `DATEDIFF(MINUTE, B.AINFECING, GETDATE())` en la consulta SQL. En DATOS se rotula «TIEMPO EN URGENCIAS». Tipo: entero. Se usa en: DATOS › Tabla «DOCUMENTO».
- **CAMAS_URGENCIAS[TIPO_PLAN]**: SUBSIDIADO si el nombre del plan (GENDETCON.GDENOMBRE) contiene «SUBS»; CONTRIBUTIVO en cualquier otro caso (consulta SQL). Tipo: texto. Valores: SUBSIDIADO, CONTRIBUTIVO. Se usa en: DATOS › Tarjeta «CONTRIBUTIVO»; DATOS › Tarjeta «SUBSIDIADO»; DATOS › Segmentación de CAMAS_URGENCIAS[TIPO_PLAN].
- **ORDENES_HOSPITALIZACION[ASEGURADORA]**: Nombre del plan o contrato del paciente (GENDETCON.GDENOMBRE), según la consulta SQL. Tipo: texto. Valores: Por confirmar. Se usa en: ORDENES › Tabla «DOCUMENTO»; ORDENES › Gráfico circular «ASEGURADORA».
- **ORDENES_HOSPITALIZACION[DOCUMENTO]**: Documento del paciente (GENPACIEN.PACNUMDOC); DISTINCTCOUNT de esta columna es «PACIENTES» en ORDENES. Dato personal, sus valores no se documentan. Tipo: texto. Valores: no se documentan (dato personal). Se usa en: ORDENES › Tabla «DOCUMENTO»; ORDENES › Gráfico circular «ASEGURADORA»; ORDENES › Gráfico circular «ULTIMA ESPECIALIDAD CONSULTADA».
- **ORDENES_HOSPITALIZACION[GEEDESCRI]**: Especialidad (GENESPECI.GEEDESCRI) del folio más reciente del ingreso con área de servicio 2, excluidas MEDICINA GENERAL y ENFERMERIA; en ORDENES se rotula «ULTIMA ESPECIALIDAD CONSULTADA». Tipo: texto. Valores: Por confirmar. Se usa en: ORDENES › Tabla «DOCUMENTO»; ORDENES › Gráfico circular «ULTIMA ESPECIALIDAD CONSULTADA».
- **ORDENES_HOSPITALIZACION[GENPACIEN]**: Identificador del paciente (ADNINGRESO.GENPACIEN); COUNT de esta columna es la tarjeta ORDENES DE HOSPITALIZACIÓN de DATOS (cuenta filas con paciente, no pacientes distintos). Tipo: entero. Se usa en: DATOS › Tarjeta «ORDENES DE HOSPITALIZACIÓN».
- **ORDENES_HOSPITALIZACION[NOMBRE]**: Nombre completo del paciente (GENPACIEN.GPANOMCOM); dato personal, sus valores no se documentan. Tipo: texto. Valores: no se documentan (dato personal). Se usa en: ORDENES › Tabla «DOCUMENTO».
- **ORDENES_HOSPITALIZACION[TIEMPO_ESPERA]**: Horas enteras desde la creación de la solicitud (SsFechaC) hasta ahora: `DATEDIFF(MINUTE, A.SSFECHAC, GETDATE())/60` en la consulta SQL. Tipo: entero. Se usa en: ORDENES › Tabla «DOCUMENTO».
- **ORDENES_SALIDA[GDENOMBRE]**: Nombre del plan o contrato del paciente (GENDETCON.GDENOMBRE); en ORDENES se rotula «EPS». Tipo: texto. Valores: Por confirmar. Se usa en: ORDENES › Tabla «DOCUMENTO»; ORDENES › Gráfico circular «EPS».
- **ORDENES_SALIDA[GPANOMCOM]**: Nombre completo del paciente; dato personal, sus valores no se documentan. Tipo: texto. Valores: no se documentan (dato personal). Se usa en: ORDENES › Tabla «DOCUMENTO».
- **ORDENES_SALIDA[OID]**: Identificador del ingreso (ADNINGRESO.OID); DISTINCTCOUNT de esta columna es la tarjeta ORDENES SALIDA de DATOS. Tipo: entero. Se usa en: DATOS › Tarjeta «ORDENES SALIDA».
- **ORDENES_SALIDA[PACNUMDOC]**: Documento del paciente; DISTINCTCOUNT de esta columna es «PACIENTES» del gráfico EPS de ORDENES. Dato personal, sus valores no se documentan. Tipo: texto. Valores: no se documentan (dato personal). Se usa en: ORDENES › Tabla «DOCUMENTO»; ORDENES › Gráfico circular «EPS».
- **ORDENES_SALIDA[TIEMPO_PARA_EGRESO]**: Minutos desde la fecha del folio (HCFECFOL) hasta ahora: `datediff(minute, fol.hcfecfol, GETDATE())` en la consulta SQL. En ORDENES se rotula «TIEMPO ESPERA EGRESO» y la tabla muestra solo valores menores a 1440 (24 horas). Tipo: entero. Se usa en: ORDENES › Tabla «DOCUMENTO».

## Relaciones
- **CAMAS_URGENCIAS[PACNUMDOC] → ORDENES_HOSPITALIZACION[DOCUMENTO]**: Uno a uno, filtro en ambos sentidos entre CAMAS_URGENCIAS y ORDENES_HOSPITALIZACION, activa.
- **ORDENES_SALIDA[PACNUMDOC] → CAMAS_URGENCIAS[PACNUMDOC]**: Muchos a uno, CAMAS_URGENCIAS filtra a ORDENES_SALIDA, activa.

## Observaciones
- **Tarjetas CONTRIBUTIVO y SUBSIDIADO**: En DATOS, la tarjeta CONTRIBUTIVO filtra TIPO_PLAN distinto de 'SUBSIDIADO' y la tarjeta SUBSIDIADO filtra TIPO_PLAN distinto de 'CONTRIBUTIVO'; como TIPO_PLAN solo toma esos dos valores, el resultado equivale a filtrar por igualdad.

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_briefing_urgencias.
- **2026-11-30 · v2**: Esqueleto actualizado con el modelo: 24 entradas nuevas y 0 obsoletas.
- **2026-11-30 · v3**: Se completaron desde el PBIP 30 entradas: dónde se usa cada medida y columna, unidades con evidencia (formato o DATEDIFF), origen SQL de las tablas y lo que calculan las columnas derivadas; el significado de negocio sigue por confirmar (fuente: PBIP «TABLERO BRIEFING URGENCIAS»).
