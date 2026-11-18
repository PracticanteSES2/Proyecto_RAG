---
tablero: TABLERO BRIEFING URGENCIAS
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [CAMAS_URGENCIAS, ORDENES_HOSPITALIZACION, ORDENES_SALIDA]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO BRIEFING URGENCIAS: qué es cada tabla, medida y columna clave del modelo «TABLERO BRIEFING URGENCIAS», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **CAMAS_URGENCIAS**: Tabla del modelo en modo DirectQuery, con 18 columnas visibles: OID, CAMA, HCAESTADO, PACIENTE, SEXO, TIPO_PLAN, GDENOMBRE, TIEMPO_URGENCIAS, ADNINGRESO, PACNUMDOC, EDAD, RANGO_EDAD, TIENE_AUTORIZACION, AUTORIZACION, CUOTA_MODERADORA, COPAGO, ACOMPANANTE, AINOBSERV. Columnas calculadas: RANGO_EDAD. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: ACOMPANANTE, ADNINGRESO, AINOBSERV, AUTORIZACION, CAMA, COPAGO, CUOTA_MODERADORA, EDAD y 10 más.
- **ORDENES_HOSPITALIZACION**: Tabla del modelo en modo DirectQuery, con 12 columnas visibles: NOMBRE, DOCUMENTO, GENPACIEN, TIEMPO_PARA_HOSPITALIZACION, HORA_SOLICITUD, HORA_ASIGNACION, HORA_INGRESO, GEEDESCRI, CAMA_ASIGNADA, CAMA_OCUPADA, TIEMPO_ESPERA, ASEGURADORA. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: ASEGURADORA, CAMA_ASIGNADA, CAMA_OCUPADA, DOCUMENTO, GEEDESCRI, GENPACIEN, HORA_ASIGNACION, HORA_INGRESO y 4 más.
- **ORDENES_SALIDA**: Tabla del modelo en modo DirectQuery, con 6 columnas visibles: PACNUMDOC, GPANOMCOM, OID, TIEMPO_PARA_EGRESO, HORA_CIERRE, GDENOMBRE. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: GDENOMBRE, GPANOMCOM, HORA_CIERRE, OID, PACNUMDOC, TIEMPO_PARA_EGRESO.

## Columnas calculadas
- **CAMAS_URGENCIAS[RANGO_EDAD]**: Por confirmar. Tipo: texto. Cálculo: `IF(CAMAS_URGENCIAS[EDAD]>=0 && CAMAS_URGENCIAS[EDAD]<=17,"MENORES DE EDAD",IF(CAMAS_URGENCIAS[EDAD]>=18 && CAMAS_URGENCIAS[EDAD]<=65,"18 A 65 AÑOS",IF(CAMAS_URGENCIAS[EDAD]>65,"MAYORES DE 65 AÑOS")))`. Se usa en: Por confirmar.

## Relaciones
- **CAMAS_URGENCIAS[PACNUMDOC] → ORDENES_HOSPITALIZACION[DOCUMENTO]**: Uno a uno, filtro en ambos sentidos entre CAMAS_URGENCIAS y ORDENES_HOSPITALIZACION, activa.
- **ORDENES_SALIDA[PACNUMDOC] → CAMAS_URGENCIAS[PACNUMDOC]**: Muchos a uno, CAMAS_URGENCIAS filtra a ORDENES_SALIDA, activa.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_briefing_urgencias.
