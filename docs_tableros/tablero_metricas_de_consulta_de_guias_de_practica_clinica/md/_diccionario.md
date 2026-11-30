---
tablero: METRICAS DE CONSULTA DE GUIAS DE PRACTICA CLINICA
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [CONSULTAS]
actualizado: 2026-11-30
version: 3
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero METRICAS DE CONSULTA DE GUIAS DE PRACTICA CLINICA: qué es cada tabla, medida y columna clave del modelo «Metricas de Consulta de Guias de practica clinica», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **CONSULTAS**: Tabla del modelo en modo Import, con 12 columnas visibles: Oid, chatId, userId, usu_nombres, usu_apellidos, carnombre, GDPNOMBRE, documentoIndividual, fechaEjecucion, FECHA, agentType, TIPO. Columnas calculadas: TIPO. Qué representa cada fila: según la consulta SQL, un documento citado en una ejecución del agente de guías médicas y protocolos (planillaUsuario.dbo.AgenteGuiasMedicasProtocolos): la columna DOCUMENTOS se separa por «|» (STRING_SPLIT) y cada documento no vacío da una fila, con el usuario que consultó, su cargo y su dependencia. Origen: consulta SQL sobre [planillaUsuario].[dbo].[AgenteGuiasMedicasProtocolos], planillaUsuario.DBO.USUARIO, planillaUsuario.DBO.gecargo, DGempres10.DBO.GENDEPEND en la base DWSES (Import). Granularidad: una fila por ejecución (Oid) y documento consultado; una ejecución con varios documentos da varias filas, por eso los visuales cuentan DISTINCTCOUNT(CONSULTAS[Oid]). Columnas principales: agentType, carnombre, chatId, documentoIndividual, FECHA, fechaEjecucion, GDPNOMBRE, Oid y 4 más.

## Columnas calculadas
- **CONSULTAS[TIPO]**: «PROTOCOLOS DE ENFERMERIA» si CONSULTAS[agentType] = «PENF»; cualquier otro valor da «GUÍAS DE PRÁCTICA CLÍNICA». Es un segmentador de la página. Tipo: texto. Cálculo: `IF(CONSULTAS[agentType]="PENF","PROTOCOLOS DE ENFERMERIA","GUÍAS DE PRÁCTICA CLÍNICA")`. Se usa en: Página 1 › Segmentación de CONSULTAS[TIPO].

## Columnas clave
- **CONSULTAS[carnombre]**: Nombre del cargo del usuario que consultó (planillaUsuario.dbo.gecargo.carnombre). Se rotula «CARGO». Tipo: texto. Valores: Por confirmar. Se usa en: Página 1 › Gráfico circular «CONSULTAS POR CARGO».
- **CONSULTAS[documentoIndividual]**: Un documento de la lista DOCUMENTOS de la ejecución (separada por «|», sin espacios a los lados). Se rotula «DOCUMENTO» en «DOCUMENTOS CONSULTADOS»; la página excluye el valor «undefined». Tipo: texto. Valores: Por confirmar. Se usa en: Página 1 › Filtro de la página; Página 1 › Gráfico de barras agrupadas «DOCUMENTOS CONSULTADOS».
- **CONSULTAS[FECHA]**: Fecha (sin hora) de la ejecución de la consulta: CAST(fechaEjecucion AS DATE). Alimenta los segmentadores de año y mes y el eje del gráfico «CONSULTAS POR MES». Tipo: fecha. Se usa en: Página 1 › Segmentación de CONSULTAS[FECHA] (Año); Página 1 › Segmentación de CONSULTAS[FECHA] (Mes); Página 1 › Gráfico de líneas «CONSULTAS POR MES».
- **CONSULTAS[GDPNOMBRE]**: Nombre de la dependencia del usuario que consultó (DGempres10.dbo.GENDEPEND.GDPNOMBRE, unida por USUARIO.GendependOid). Se rotula «SERVICIO». Tipo: texto. Valores: Por confirmar. Se usa en: Página 1 › Gráfico de columnas agrupadas «CONSULTAS POR SERVICIO».
- **CONSULTAS[Oid]**: Identificador de la ejecución del agente (AgenteGuiasMedicasProtocolos.Oid). Los visuales lo cuentan con DISTINCTCOUNT como «CONSULTAS». Tipo: entero. Se usa en: Página 1 › Gráfico de líneas «CONSULTAS POR MES»; Página 1 › Gráfico de columnas agrupadas «CONSULTAS POR SERVICIO»; Página 1 › Gráfico circular «CONSULTAS POR CARGO»; Página 1 › Gráfico de barras agrupadas «DOCUMENTOS CONSULTADOS».

## Observaciones
- **Valor undefined**: La página filtra CONSULTAS[documentoIndividual] ≠ «undefined»: el texto «undefined» aparece como documento en la tabla de origen. Como el filtro es de la página, quita esas filas de todos los visuales; una ejecución cuyo único documento sea «undefined» no se cuenta en ningún gráfico. Por confirmar por qué se registra ese valor y si esas consultas deben contarse.

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/metricas_de_consulta_de_guias_de_practica_clinica.
- **2026-11-30 · v2**: Esqueleto actualizado con el modelo: 5 entradas nuevas y 0 obsoletas.
- **2026-11-30 · v3**: Se completaron desde el PBIP 9 entradas: dónde se usa cada medida y columna, unidades con evidencia (formato o DATEDIFF), origen SQL de las tablas y lo que calculan las columnas derivadas; el significado de negocio sigue por confirmar (fuente: PBIP «Metricas de Consulta de Guias de practica clinica»).
