---
tablero: TABLERO DIETAS
pagina: GENERAL
nombre_funcional: Dietas por turno y liquidación de dietas (por confirmar)
bloque: General
tablas: [DIETAS, CAMAS, SERVICIO, DIETAS_R]
actualizado: 2026-11-18
version: 2
---

# GENERAL

## Propósito
Por sus páginas y tablas, sigue las dietas ordenadas por turno, cama y servicio, y su liquidación. Interpretación por confirmar con el área dueña.

El informe TABLERO DIETAS del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO DIETAS» y tiene 4 páginas en Power BI: INICIO, DIETAS X TURNO, LIQUIDACION DIETAS, Duplicado de LIQUIDACION DIETAS. El modelo tiene 4 tablas, 0 medidas, 0 columnas calculadas y 3 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **DIETAS**: Tabla del modelo en modo Import, con 18 columnas visibles: Oid_turno, TURNO, CANTIDAD, ValorTotal, Convencion, Nombre, ORDEN, PrecioTotal, TipoDieta, SERVICIO, OID_SERVICIO, GPANOMCOM, PACNUMDOC, FechaOrden, OID_INGRESO, AINCONSEC, OID_ORDEN_SERVICIOS, CamaOid. Qué representa cada fila: por confirmar.
- **CAMAS**: Tabla del modelo en modo Import, con 6 columnas visibles: OID, HCACODIGO, HCANOMBRE, HPNSUBGRU, ADNINGRESO, HCAESTADO. Qué representa cada fila: por confirmar.
- **SERVICIO**: Tabla del modelo en modo Import, con 4 columnas visibles: OID, HSUCODIGO, HSUNOMBRE, GENARESER. Qué representa cada fila: por confirmar.
- **DIETAS_R**: Tabla del modelo en modo Import, con 15 columnas visibles: TURNO, DIA_SOLICITUD, FechaOrden, VALOR_RACION, VALOR_RACION_SIN_IVA, VALOR_TOTAL_SIN_IVA, VALOR_TOTAL, VALOR_IVA, VALOR_TOTAL_IVA, IVAPORCEN, IVANOMBRE, CANTIDAD, DIETA_COBRADA, TIPO_DIETA, HSUNOMBRE. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 4 tablas hay 4 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Por confirmar qué columnas agrega cada página.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: DIETAS[GPANOMCOM], DIETAS[PACNUMDOC]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
