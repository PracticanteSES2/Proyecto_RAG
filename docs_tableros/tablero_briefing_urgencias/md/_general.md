---
tablero: TABLERO BRIEFING URGENCIAS
pagina: GENERAL
nombre_funcional: Camas de urgencias y órdenes de hospitalización y de salida (por confirmar)
bloque: General
tablas: [CAMAS_URGENCIAS, ORDENES_HOSPITALIZACION, ORDENES_SALIDA]
actualizado: 2026-11-18
version: 3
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
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: CAMAS_URGENCIAS[PACIENTE], CAMAS_URGENCIAS[PACNUMDOC], CAMAS_URGENCIAS[ACOMPANANTE], ORDENES_HOSPITALIZACION[DOCUMENTO], ORDENES_SALIDA[PACNUMDOC], ORDENES_SALIDA[GPANOMCOM]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
