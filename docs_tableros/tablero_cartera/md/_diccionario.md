---
tablero: TABLERO CARTERA
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [CARTERA]
actualizado: 2026-11-30
version: 3
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO CARTERA: qué es cada tabla, medida y columna clave del modelo «TABLERO CARTERA», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **CARTERA**: Tabla del modelo en modo Import, con 30 columnas visibles: NITTERCERO, DIGITOVERI, TIPODOCTER, NOMTERCERO, TIPODOC, OIDDOC, DOCUMENTO, FECHADOCUMENTO, SALDOACTUAL, FECHAVENCIMIENTO, ESTADODOCUMENTO, RADICADO, ESTADORADICADO, FECHARADICACIONENTIDAD, DIASATRASO, VLRINIDOCUME, SIN VENCER, RANGO 1, RANGO 2, RANGO 3, RANGO 4, RANGO 5, RANGO 6, PLANBENEFICIO, VALORRADICADO, MOSTRAR, TOTAL, PARTICULARES, RADICADOS, ANTICIPOS. Columnas calculadas: MOSTRAR, TOTAL, PARTICULARES, RADICADOS, ANTICIPOS. Guarda las medidas PRP_RADICADO, %recuperacion. Qué representa cada fila: un registro de la tabla GEN_CARTERA de la base DWSES (consulta `select * from GEN_CARTERA`); la consulta comentada en el PBIP apunta a la función planillaUsuario.dbo.CARTERAxEDADESxFECHACORTE, pero no es la que carga. Origen: consulta SQL sobre GEN_CARTERA en la base DWSES (Import). Granularidad: Por confirmar. Columnas principales: ANTICIPOS, DIASATRASO, DIGITOVERI, DOCUMENTO, ESTADODOCUMENTO, ESTADORADICADO, FECHADOCUMENTO, FECHARADICACIONENTIDAD y 22 más.

## Medidas
- **[%recuperacion]**: Medida %recuperacion. Suma de CARTERA[VALORRADICADO] dividida entre la suma de CARTERA[VLRINIDOCUME] (división directa, sin DIVIDE). Significado de negocio por confirmar. Unidad: porcentaje. Tabla: CARTERA. Cálculo: `SUM(CARTERA[VALORRADICADO])/SUM(CARTERA[VLRINIDOCUME])`. Se usa en: CARTERA X EDADES › Tarjeta «PORCENTAJE DE RECUPERACIÓN»; CARTERA X EDADES › Tabla «ASEGURADORA».
- **[PRP_RADICADO]**: Medida PRP_RADICADO. Suma de CARTERA[RADICADOS] (documentos con estado «RADICADO ENTIDAD») dividida entre el número de valores de CARTERA[DOCUMENTO]. Significado de negocio por confirmar. Unidad: porcentaje. Tabla: CARTERA. Cálculo: `SUM(CARTERA[RADICADOS])/COUNT(CARTERA[DOCUMENTO])`. Se usa en: CARTERA X EDADES › Tarjeta «PROPORCIÓN DE FACTURAS RADICADAS».

## Columnas calculadas
- **CARTERA[ANTICIPOS]**: CARTERA[SALDOACTUAL] cuando CARTERA[TIPODOC] = 2; 0 en los demás documentos. En CARTERA X EDADES se suma como «ANTICIPOS». Tipo: decimal. Cálculo: `IF(CARTERA[TIPODOC]=2,CARTERA[SALDOACTUAL],0)`. Se usa en: CARTERA X EDADES › Tabla «ASEGURADORA».
- **CARTERA[MOSTRAR]**: «NO MOSTRAR» si la suma de RANGO 1 a RANGO 6 es menor o igual a 0; «MOSTRAR» en otro caso. Tipo: texto. Cálculo: `IF((CARTERA[RANGO 1]+CARTERA[RANGO 2]+CARTERA[RANGO 3]+CARTERA[RANGO 4]+CARTERA[RANGO 5]+CARTERA[RANGO 6])<=0,"NO MOSTRAR","MOSTRAR")`. Se usa en: no aparece en visuales ni filtros del informe.
- **CARTERA[PARTICULARES]**: «PARTICULARES» si CARTERA[PLANBENEFICIO] contiene «PARTIC» o CARTERA[DOCUMENTO] contiene «LT»; «ASEGURADORAS» en otro caso. Es segmentador en las dos páginas. Tipo: texto. Cálculo: `IF(SEARCH("PARTIC",CARTERA[PLANBENEFICIO],1,0)>0 || SEARCH("LT",CARTERA[DOCUMENTO],1,0)>0,"PARTICULARES","ASEGURADORAS")`. Se usa en: CARTERA X EDADES › Segmentación de CARTERA[PARTICULARES]; TENDENCIA CARTERA › Segmentación de CARTERA[PARTICULARES].
- **CARTERA[RADICADOS]**: 1 si CARTERA[ESTADORADICADO] contiene «RADICADO ENTIDAD»; 0 en otro caso. La suma de esta columna es el numerador de [PRP_RADICADO]. Tipo: entero. Cálculo: `IF(SEARCH("RADICADO ENTIDAD",CARTERA[ESTADORADICADO],1,0)>0,1,0)`. Se usa en: las medidas [PRP_RADICADO].
- **CARTERA[TOTAL]**: Suma de CARTERA[RANGO 1] a CARTERA[RANGO 6] más CARTERA[SIN VENCER]; en CARTERA X EDADES se rotula «SALDO» y en TENDENCIA CARTERA «CARTERA». Tipo: decimal. Cálculo: `CARTERA[RANGO 1]+CARTERA[RANGO 2]+CARTERA[RANGO 3]+CARTERA[RANGO 4]+CARTERA[RANGO 5]+CARTERA[RANGO 6]+CARTERA[SIN VENCER]`. Se usa en: CARTERA X EDADES › Tabla «ASEGURADORA»; TENDENCIA CARTERA › Gráfico combinado de líneas y columnas «FECHADOCUMENTO Año».

## Columnas clave
- **CARTERA[FECHADOCUMENTO]**: Fecha del documento; es el eje de año y mes del gráfico de TENDENCIA CARTERA. Tipo: fecha. Se usa en: TENDENCIA CARTERA › Gráfico combinado de líneas y columnas «FECHADOCUMENTO Año».
- **CARTERA[NOMTERCERO]**: Nombre del tercero; la tabla de CARTERA X EDADES lo rotula «ASEGURADORA» y es segmentador en las dos páginas. Tipo: texto. Valores: Por confirmar. Se usa en: CARTERA X EDADES › Segmentación de CARTERA[NOMTERCERO]; CARTERA X EDADES › Tabla «ASEGURADORA»; TENDENCIA CARTERA › Segmentación de CARTERA[NOMTERCERO].
- **CARTERA[RANGO 1]**: Valor de la franja que los visuales rotulan «0-30 DÍAS»; se suma en CARTERA[TOTAL]. Tipo: decimal. Se usa en: CARTERA X EDADES › Tabla «ASEGURADORA»; CARTERA X EDADES › Mapa de árbol «SIN VENCER».
- **CARTERA[RANGO 2]**: Valor de la franja que los visuales rotulan «31-60 DÍAS»; se suma en CARTERA[TOTAL]. Tipo: decimal. Se usa en: CARTERA X EDADES › Tabla «ASEGURADORA»; CARTERA X EDADES › Mapa de árbol «SIN VENCER».
- **CARTERA[RANGO 3]**: Valor de la franja que los visuales rotulan «61-90 DÍAS»; se suma en CARTERA[TOTAL]. Tipo: decimal. Se usa en: CARTERA X EDADES › Tabla «ASEGURADORA»; CARTERA X EDADES › Mapa de árbol «SIN VENCER».
- **CARTERA[RANGO 4]**: Valor de la franja que los visuales rotulan «91-180 DÍAS»; se suma en CARTERA[TOTAL]. Tipo: decimal. Se usa en: CARTERA X EDADES › Tabla «ASEGURADORA»; CARTERA X EDADES › Mapa de árbol «SIN VENCER».
- **CARTERA[RANGO 5]**: Valor de la franja que los visuales rotulan «181-360 DÍAS»; se suma en CARTERA[TOTAL]. Tipo: decimal. Se usa en: CARTERA X EDADES › Tabla «ASEGURADORA»; CARTERA X EDADES › Mapa de árbol «SIN VENCER».
- **CARTERA[RANGO 6]**: Valor de la franja que los visuales rotulan «MÁS DE 360 DÍAS»; se suma en CARTERA[TOTAL]. Tipo: decimal. Se usa en: CARTERA X EDADES › Tabla «ASEGURADORA»; CARTERA X EDADES › Mapa de árbol «SIN VENCER».
- **CARTERA[SALDOACTUAL]**: Columna de GEN_CARTERA que la tarjeta PROPORCIÓN DE FACTURAS RADICADAS filtra (> 0) y que [ANTICIPOS] toma cuando TIPODOC = 2. Su definición contable no consta en el PBIP: por confirmar. Tipo: decimal. Se usa en: CARTERA X EDADES › Tarjeta «PROPORCIÓN DE FACTURAS RADICADAS».
- **CARTERA[SIN VENCER]**: Valor que los visuales rotulan «SIN VENCER»; se suma en CARTERA[TOTAL]. Tipo: decimal. Se usa en: CARTERA X EDADES › Tabla «ASEGURADORA»; CARTERA X EDADES › Mapa de árbol «SIN VENCER».
- **CARTERA[VLRINIDOCUME]**: Columna que los visuales rotulan «VALOR INICIAL»; es el denominador de [%recuperacion]. Tipo: decimal. Se usa en: CARTERA X EDADES › Tabla «ASEGURADORA»; las medidas [%recuperacion].

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_cartera.
- **2026-11-30 · v2**: Esqueleto actualizado con el modelo: 11 entradas nuevas y 0 obsoletas.
- **2026-11-30 · v3**: Se completaron desde el PBIP 20 entradas: dónde se usa cada medida y columna, unidades con evidencia (formato o DATEDIFF), origen SQL de las tablas y lo que calculan las columnas derivadas; el significado de negocio sigue por confirmar (fuente: PBIP «TABLERO CARTERA»).
