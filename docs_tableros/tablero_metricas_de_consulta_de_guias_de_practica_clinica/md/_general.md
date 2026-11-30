---
tablero: METRICAS DE CONSULTA DE GUIAS DE PRACTICA CLINICA
pagina: GENERAL
nombre_funcional: Consultas a guías de práctica clínica y protocolos de enfermería
bloque: General
tablas: [CONSULTAS]
actualizado: 2026-11-30
version: 4
---

# GENERAL

## Propósito
Según el PBIP, mide el uso del agente de consulta de guías médicas y protocolos (tabla planillaUsuario.dbo.AgenteGuiasMedicasProtocolos): cuántas consultas se hacen por mes, servicio, cargo y documento, separando guías de práctica clínica y protocolos de enfermería. El uso de negocio de estas métricas está por confirmar con el área dueña. El informe tiene una sola página visible: Página 1.

## Fuentes de datos
- **CONSULTAS**: Tabla del modelo en modo Import, con 12 columnas visibles: Oid, chatId, userId, usu_nombres, usu_apellidos, carnombre, GDPNOMBRE, documentoIndividual, fechaEjecucion, FECHA, agentType, TIPO. Columnas calculadas: TIPO. Qué representa cada fila: según la consulta SQL, un documento citado en una ejecución del agente de guías médicas y protocolos (planillaUsuario.dbo.AgenteGuiasMedicasProtocolos): la columna DOCUMENTOS se separa por «|» (STRING_SPLIT) y cada documento no vacío da una fila, con el usuario que consultó, su cargo y su dependencia. Origen: consulta SQL sobre [planillaUsuario].[dbo].[AgenteGuiasMedicasProtocolos], planillaUsuario.DBO.USUARIO, planillaUsuario.DBO.gecargo, DGempres10.DBO.GENDEPEND en la base DWSES (Import).
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 1 tabla hay 1 en modo Import. Según el PBIP, origen de las tablas: SQL Server, base DWSES. La consulta de cada tabla se resume en el diccionario.

## Observaciones
- **PBIP del informe**: Los visuales, filtros, segmentadores y la navegación de cada página se tomaron del PBIP del informe (carpeta tableros/Metricas de Consulta de Guias de practica clinica); el diccionario dice dónde se usa cada medida y columna.
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Las columnas que agrega cada página constan en sus Indicadores y Visuales, tomados del PBIP.
- **Página sin nombre propio**: «Página 1» es el nombre por defecto de Power BI; el informe no le puso un nombre de negocio.
- **Datos personales**: La marca automática incluía CONSULTAS[documentoIndividual] por su nombre, pero según la consulta SQL del PBIP es el nombre de un documento (guía o protocolo) consultado, no el documento de identidad de una persona. CONSULTAS[userId], CONSULTAS[usu_nombres] y CONSULTAS[usu_apellidos] identifican al colaborador que consultó; ningún visual los usa y sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: No hay documento del propietario: todo lo descrito sale del PBIP y de los metadatos del modelo. El significado de negocio marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
- **2026-11-30 · v4**: Actualizado con el PBIP: navegación y relaciones, origen SQL de las tablas, frases de las medidas iguales al diccionario y observaciones sin la marca «Sin PBIP»; corregida la marca de datos personales (documentoIndividual es un documento consultado, no de identidad) (fuente: PBIP «Metricas de Consulta de Guias de practica clinica»).
