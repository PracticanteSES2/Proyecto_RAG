---
tablero: TABLERO CARTERA
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [CARTERA]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO CARTERA: qué es cada tabla, medida y columna clave del modelo «TABLERO CARTERA», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **CARTERA**: Tabla del modelo en modo Import, con 30 columnas visibles: NITTERCERO, DIGITOVERI, TIPODOCTER, NOMTERCERO, TIPODOC, OIDDOC, DOCUMENTO, FECHADOCUMENTO, SALDOACTUAL, FECHAVENCIMIENTO, ESTADODOCUMENTO, RADICADO, ESTADORADICADO, FECHARADICACIONENTIDAD, DIASATRASO, VLRINIDOCUME, SIN VENCER, RANGO 1, RANGO 2, RANGO 3, RANGO 4, RANGO 5, RANGO 6, PLANBENEFICIO, VALORRADICADO, MOSTRAR, TOTAL, PARTICULARES, RADICADOS, ANTICIPOS. Columnas calculadas: MOSTRAR, TOTAL, PARTICULARES, RADICADOS, ANTICIPOS. Guarda las medidas PRP_RADICADO, %recuperacion. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: ANTICIPOS, DIASATRASO, DIGITOVERI, DOCUMENTO, ESTADODOCUMENTO, ESTADORADICADO, FECHADOCUMENTO, FECHARADICACIONENTIDAD y 22 más.

## Medidas
- **[%recuperacion]**: Medida %recuperacion. Calcula la división de la suma de la columna VALORRADICADO de CARTERA entre la suma de la columna VLRINIDOCUME de CARTERA. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: CARTERA. Cálculo: `SUM(CARTERA[VALORRADICADO])/SUM(CARTERA[VLRINIDOCUME])`. Se usa en: Por confirmar.
- **[PRP_RADICADO]**: Medida PRP_RADICADO. Calcula la división de la suma de la columna RADICADOS de CARTERA entre el conteo de valores de la columna DOCUMENTO de CARTERA. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: CARTERA. Cálculo: `SUM(CARTERA[RADICADOS])/COUNT(CARTERA[DOCUMENTO])`. Se usa en: Por confirmar.

## Columnas calculadas
- **CARTERA[ANTICIPOS]**: Por confirmar. Tipo: decimal. Cálculo: `IF(CARTERA[TIPODOC]=2,CARTERA[SALDOACTUAL],0)`. Se usa en: Por confirmar.
- **CARTERA[MOSTRAR]**: Por confirmar. Tipo: texto. Cálculo: `IF((CARTERA[RANGO 1]+CARTERA[RANGO 2]+CARTERA[RANGO 3]+CARTERA[RANGO 4]+CARTERA[RANGO 5]+CARTERA[RANGO 6])<=0,"NO MOSTRAR","MOSTRAR")`. Se usa en: Por confirmar.
- **CARTERA[PARTICULARES]**: Por confirmar. Tipo: texto. Cálculo: `IF(SEARCH("PARTIC",CARTERA[PLANBENEFICIO],1,0)>0 || SEARCH("LT",CARTERA[DOCUMENTO],1,0)>0,"PARTICULARES","ASEGURADORAS")`. Se usa en: Por confirmar.
- **CARTERA[RADICADOS]**: Por confirmar. Tipo: entero. Cálculo: `IF(SEARCH("RADICADO ENTIDAD",CARTERA[ESTADORADICADO],1,0)>0,1,0)`. Se usa en: las medidas [PRP_RADICADO].
- **CARTERA[TOTAL]**: Por confirmar. Tipo: decimal. Cálculo: `CARTERA[RANGO 1]+CARTERA[RANGO 2]+CARTERA[RANGO 3]+CARTERA[RANGO 4]+CARTERA[RANGO 5]+CARTERA[RANGO 6]+CARTERA[SIN VENCER]`. Se usa en: Por confirmar.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_cartera.
