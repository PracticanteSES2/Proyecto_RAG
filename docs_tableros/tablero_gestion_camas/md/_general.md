---
tablero: TABLERO GESTION CAMAS
pagina: GENERAL
nombre_funcional: Marcación QR del día en la gestión de camas (por confirmar)
bloque: General
tablas: [GESTION_CAMAS_DIA, Consulta1]
actualizado: 2026-11-12
version: 1
---

# GENERAL

## Propósito
Por su única página (MARCACIÓN QR DIA) y la tabla GESTION_CAMAS_DIA, muestra las marcaciones con código QR del día en la gestión de camas. Interpretación por confirmar con el área dueña.

El informe TABLERO GESTION CAMAS del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO_GESTION_CAMAS» y tiene 1 página en Power BI: MARCACIÓN QR DIA. El modelo tiene 2 tablas, 0 medidas, 1 columna calculada y 0 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **GESTION_CAMAS_DIA**: Tabla del modelo en modo DirectQuery, con 17 columnas visibles: OID_ORDEN, OidCama, Estado, FechaCambio, FECHA, usu_nombres, usu_apellidos, carnombre, HCACODIGO, HSUNOMBRE, TIEMPO_ESPERA_ORIENTADOR, TIEMPO_ESPERA_SAMYL, CAMA_ASEADA, NOMBRE_COMP, HCAESTADO, PACIENTE_ACOSTADO, FecAsigCama. Columnas calculadas: NOMBRE_COMP. Qué representa cada fila: por confirmar.
- **Consulta1**: Tabla del modelo en modo Import, con 6 columnas visibles: OID, HCACODIGO, HCANOMBRE, HPNSUBGRU, ADNINGRESO, HCAESTADO. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 2 tablas hay 1 en modo DirectQuery, 1 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Por confirmar qué columnas agrega cada página.
- **Datos personales**: Por su nombre, estas columnas pueden identificar personas: GESTION_CAMAS_DIA[usu_nombres], GESTION_CAMAS_DIA[usu_apellidos], GESTION_CAMAS_DIA[NOMBRE_COMP], GESTION_CAMAS_DIA[PACIENTE_ACOSTADO]. Sus valores no se documentan ni se deben mostrar.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
