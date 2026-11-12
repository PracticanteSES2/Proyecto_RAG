---
tablero: TABLERO BRIEFING URGENCIAS
pagina: GENERAL
nombre_funcional: Camas de urgencias y órdenes de hospitalización y de salida (por confirmar)
bloque: General
tablas: [CAMAS_URGENCIAS, ORDENES_HOSPITALIZACION, ORDENES_SALIDA]
actualizado: 2026-11-12
version: 1
---

# GENERAL

## Propósito
Por sus tablas, muestra las camas de urgencias con el tiempo en urgencias, y las órdenes de hospitalización y de salida con sus tiempos de espera. Todas las tablas son DirectQuery (datos del momento de la consulta). Interpretación por confirmar con el área dueña.

El informe TABLERO BRIEFING URGENCIAS del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO BRIEFING URGENCIAS» y tiene 2 páginas en Power BI: DATOS, ORDENES. El modelo tiene 3 tablas, 0 medidas, 1 columna calculada y 2 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **CAMAS_URGENCIAS**: Tabla del modelo en modo DirectQuery, con 18 columnas visibles: OID, CAMA, HCAESTADO, PACIENTE, SEXO, TIPO_PLAN, GDENOMBRE, TIEMPO_URGENCIAS, ADNINGRESO, PACNUMDOC, EDAD, RANGO_EDAD, TIENE_AUTORIZACION, AUTORIZACION, CUOTA_MODERADORA, COPAGO, ACOMPANANTE, AINOBSERV. Columnas calculadas: RANGO_EDAD. Qué representa cada fila: por confirmar.
- **ORDENES_HOSPITALIZACION**: Tabla del modelo en modo DirectQuery, con 12 columnas visibles: NOMBRE, DOCUMENTO, GENPACIEN, TIEMPO_PARA_HOSPITALIZACION, HORA_SOLICITUD, HORA_ASIGNACION, HORA_INGRESO, GEEDESCRI, CAMA_ASIGNADA, CAMA_OCUPADA, TIEMPO_ESPERA, ASEGURADORA. Qué representa cada fila: por confirmar.
- **ORDENES_SALIDA**: Tabla del modelo en modo DirectQuery, con 6 columnas visibles: PACNUMDOC, GPANOMCOM, OID, TIEMPO_PARA_EGRESO, HORA_CIERRE, GDENOMBRE. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 3 tablas hay 3 en modo DirectQuery. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Por confirmar qué columnas agrega cada página.
- **Datos personales**: Por su nombre, estas columnas pueden identificar personas: CAMAS_URGENCIAS[PACIENTE], CAMAS_URGENCIAS[PACNUMDOC], ORDENES_HOSPITALIZACION[NOMBRE], ORDENES_HOSPITALIZACION[DOCUMENTO], ORDENES_SALIDA[PACNUMDOC], ORDENES_SALIDA[GPANOMCOM]. Sus valores no se documentan ni se deben mostrar.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
