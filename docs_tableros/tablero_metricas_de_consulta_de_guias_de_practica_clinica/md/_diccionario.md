---
tablero: METRICAS DE CONSULTA DE GUIAS DE PRACTICA CLINICA
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [CONSULTAS]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero METRICAS DE CONSULTA DE GUIAS DE PRACTICA CLINICA: qué es cada tabla, medida y columna clave del modelo «Metricas de Consulta de Guias de practica clinica», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **CONSULTAS**: Tabla del modelo en modo Import, con 12 columnas visibles: Oid, chatId, userId, usu_nombres, usu_apellidos, carnombre, GDPNOMBRE, documentoIndividual, fechaEjecucion, FECHA, agentType, TIPO. Columnas calculadas: TIPO. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: agentType, carnombre, chatId, documentoIndividual, FECHA, fechaEjecucion, GDPNOMBRE, Oid y 4 más.

## Columnas calculadas
- **CONSULTAS[TIPO]**: Por confirmar. Tipo: texto. Cálculo: `IF(CONSULTAS[agentType]="PENF","PROTOCOLOS DE ENFERMERIA","GUÍAS DE PRÁCTICA CLÍNICA")`. Se usa en: Por confirmar.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/metricas_de_consulta_de_guias_de_practica_clinica.
