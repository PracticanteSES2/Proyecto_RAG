---
tablero: METRICAS DE CONSULTA DE GUIAS DE PRACTICA CLINICA
pagina: GENERAL
nombre_funcional: Consultas a las guías de práctica clínica (por confirmar)
bloque: General
tablas: [CONSULTAS]
actualizado: 2026-11-12
version: 1
---

# GENERAL

## Propósito
Por el nombre del informe y su única tabla (CONSULTAS), mide las consultas hechas a las guías de práctica clínica. Interpretación por confirmar con el área dueña.

El informe METRICAS DE CONSULTA DE GUIAS DE PRACTICA CLINICA del área de trabajo Gestion Clinica usa el modelo semántico «Metricas de Consulta de Guias de practica clinica» y tiene 1 página en Power BI: Página 1. El modelo tiene 1 tabla, 0 medidas, 1 columna calculada y 0 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **CONSULTAS**: Tabla del modelo en modo Import, con 12 columnas visibles: Oid, chatId, userId, usu_nombres, usu_apellidos, carnombre, GDPNOMBRE, documentoIndividual, fechaEjecucion, FECHA, agentType, TIPO. Columnas calculadas: TIPO. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 1 tabla hay 1 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Por confirmar qué columnas agrega cada página.
- **Datos personales**: Por su nombre, estas columnas pueden identificar personas: CONSULTAS[usu_nombres], CONSULTAS[usu_apellidos], CONSULTAS[documentoIndividual]. Sus valores no se documentan ni se deben mostrar.
- **Página sin nombre propio**: «Página 1» es el nombre por defecto de Power BI; el informe no le puso un nombre de negocio.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
