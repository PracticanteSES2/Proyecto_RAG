---
tablero: TABLERO BRIEFING URGENCIAS
pagina: GENERAL
nombre_funcional: Camas de urgencias y órdenes de hospitalización y de salida (por confirmar)
bloque: General
tablas: [CAMAS_URGENCIAS, ORDENES_HOSPITALIZACION, ORDENES_SALIDA]
actualizado: 2026-11-30
version: 4
---

# GENERAL

## Propósito
Por sus tablas, muestra las camas de urgencias con el tiempo en urgencias, y las órdenes de hospitalización y de salida con sus tiempos de espera. Todas las tablas son DirectQuery (datos del momento de la consulta). Interpretación por confirmar con el área dueña.

El informe TABLERO BRIEFING URGENCIAS del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO BRIEFING URGENCIAS» y tiene 2 páginas en Power BI: DATOS, ORDENES. El modelo tiene 3 tablas, 0 medidas, 1 columna calculada y 2 relaciones. Páginas visibles: DATOS y ORDENES (todas las del informe).

## Fuentes de datos
- **CAMAS_URGENCIAS**: Tabla del modelo en modo DirectQuery, con 18 columnas visibles: OID, CAMA, HCAESTADO, PACIENTE, SEXO, TIPO_PLAN, GDENOMBRE, TIEMPO_URGENCIAS, ADNINGRESO, PACNUMDOC, EDAD, RANGO_EDAD, TIENE_AUTORIZACION, AUTORIZACION, CUOTA_MODERADORA, COPAGO, ACOMPANANTE, AINOBSERV. Columnas calculadas: RANGO_EDAD. Qué representa cada fila: una cama (DGEMPRES10.DBO.HPNDEFCAM) del subgrupo HPNSUBGRU = 16 ocupada (HCAESTADO = 2) con un ingreso asociado, con los datos del paciente, su plan (GENDETCON) y su autorización (consulta SQL en DirectQuery). Origen: consulta SQL sobre DGEMPRES10.DBO.HPNDEFCAM, DGEMPRES10.DBO.ADNINGRESO, DGEMPRES10.DBO.GENPACIEN, DGEMPRES10.DBO.GENDETCON, DGEMPRES10.DBO.GENTERCER en la base DWSES (DirectQuery).
- **ORDENES_HOSPITALIZACION**: Tabla del modelo en modo DirectQuery, con 12 columnas visibles: NOMBRE, DOCUMENTO, GENPACIEN, TIEMPO_PARA_HOSPITALIZACION, HORA_SOLICITUD, HORA_ASIGNACION, HORA_INGRESO, GEEDESCRI, CAMA_ASIGNADA, CAMA_OCUPADA, TIEMPO_ESPERA, ASEGURADORA. Qué representa cada fila: una solicitud de servicio de PLANILLAUSUARIO.dbo.DnSoliServicio_new con OidCatServicio = 188, ServicioOid = 1 y EstadoOid 1, 2 o 3, de un ingreso con estancia abierta (HESFECSAL vacía) en una cama del subgrupo 16, con la última especialidad del folio distinta de medicina general y enfermería. Origen: consulta SQL sobre PLANILLAUSUARIO.dbo.DnSoliServicio_new, DGempres10.dbo.ADNINGRESO, DGempres10.dbo.HPNESTANC, DGempres10.dbo.HPNDEFCAM, DGEMPRES10.DBO.GENPACIEN en la base DWSES (DirectQuery).
- **ORDENES_SALIDA**: Tabla del modelo en modo DirectQuery, con 6 columnas visibles: PACNUMDOC, GPANOMCOM, OID, TIEMPO_PARA_EGRESO, HORA_CIERRE, GDENOMBRE. Qué representa cada fila: un folio (HCNFOLIO) con indicador médico de tipo 5 o 6, área de servicio 2, médico asignado y servicio 16, cruzado con PLANILLAUSUARIO.DBO.Et_ConsultaGrl, con los minutos desde el folio hasta ahora. Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.Et_ConsultaGrl, DGempres10.DBO.hcnfolio, DGempres10.DBO.hcnindmed, DGEMPRES10.DBO.ADNINGRESO, DGEMPRES10.DBO.GENPACIEN en la base DWSES (DirectQuery).
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 3 tablas hay 3 en modo DirectQuery. Según el PBIP, origen de las tablas: SQL Server, base DWSES. La consulta de cada tabla se resume en el diccionario.

## Reglas de negocio
- **Relaciones del modelo**: CAMAS_URGENCIAS[PACNUMDOC] -> ORDENES_HOSPITALIZACION[DOCUMENTO] (filtro en ambos sentidos); ORDENES_SALIDA[PACNUMDOC] -> CAMAS_URGENCIAS[PACNUMDOC].

## Observaciones
- **PBIP del informe**: Los visuales, filtros, segmentadores y la navegación de cada página se tomaron del PBIP del informe (carpeta tableros/TABLERO BRIEFING URGENCIAS); el diccionario dice dónde se usa cada medida y columna.
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Las columnas que agrega cada página constan en sus Indicadores y Visuales, tomados del PBIP.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: CAMAS_URGENCIAS[PACIENTE], CAMAS_URGENCIAS[PACNUMDOC], CAMAS_URGENCIAS[ACOMPANANTE], ORDENES_HOSPITALIZACION[DOCUMENTO], ORDENES_SALIDA[PACNUMDOC], ORDENES_SALIDA[GPANOMCOM]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: No hay documento del propietario: todo lo descrito sale del PBIP y de los metadatos del modelo. El significado de negocio marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
- **2026-11-30 · v4**: Actualizado con el PBIP: navegación y relaciones, origen SQL de las tablas, frases de las medidas iguales al diccionario y observaciones sin la marca «Sin PBIP» (fuente: PBIP «TABLERO BRIEFING URGENCIAS»).
