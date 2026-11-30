---
tablero: TABLERO DIETAS
pagina: GENERAL
nombre_funcional: Panel de gestión de servicios de alimentación hospitalaria (dietas)
bloque: General
tablas: [DIETAS, CAMAS, SERVICIO, DIETAS_R]
actualizado: 2026-11-30
version: 3
---

# GENERAL

## Propósito
Panel de gestión de los servicios de alimentación hospitalaria: monitorea la producción, distribución y costos de las dietas suministradas a pacientes durante su estancia. INICIO muestra el valor total y las dietas por turno y tipo; DIETAS X TURNO consolida costos por servicio y turno; LIQUIDACION DIETAS da el detalle operacional de cada dieta servida.

El informe TABLERO DIETAS del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO DIETAS» y tiene 4 páginas en Power BI: INICIO, DIETAS X TURNO, LIQUIDACION DIETAS, Duplicado de LIQUIDACION DIETAS. El modelo tiene 4 tablas, 0 medidas, 0 columnas calculadas y 3 relaciones.

## Fuentes de datos
- **DIETAS**: Tabla del modelo en modo Import, con 18 columnas visibles: Oid_turno, TURNO, CANTIDAD, ValorTotal, Convencion, Nombre, ORDEN, PrecioTotal, TipoDieta, SERVICIO, OID_SERVICIO, GPANOMCOM, PACNUMDOC, FechaOrden, OID_INGRESO, AINCONSEC, OID_ORDEN_SERVICIOS, CamaOid. Cada fila es una orden de servicio de alimentación agrupada por turno, dieta o alimento adicional, servicio, paciente, fecha y cama (consulta SQL a DWSES).
- **CAMAS**: Tabla del modelo en modo Import, con 6 columnas visibles: OID, HCACODIGO, HCANOMBRE, HPNSUBGRU, ADNINGRESO, HCAESTADO. Cada fila es una cama (dim_camas de DWSES).
- **SERVICIO**: Tabla del modelo en modo Import, con 4 columnas visibles: OID, HSUCODIGO, HSUNOMBRE, GENARESER. Cada fila es una unidad o servicio del hospital (DIM_UNIDAD de DWSES).
- **DIETAS_R**: Tabla del modelo en modo Import, con 15 columnas visibles: TURNO, DIA_SOLICITUD, FechaOrden, VALOR_RACION, VALOR_RACION_SIN_IVA, VALOR_TOTAL_SIN_IVA, VALOR_TOTAL, VALOR_IVA, VALOR_TOTAL_IVA, IVAPORCEN, IVANOMBRE, CANTIDAD, DIETA_COBRADA, TIPO_DIETA, HSUNOMBRE. Cada fila agrupa las dietas liquidadas de un turno, fecha, dieta cobrada, tipo de dieta, servicio, precio e IVA (consulta SQL a DWSES); la usan INICIO, DIETAS X TURNO y LIQUIDACION DIETAS.
- **Origen de los datos**: Las 4 tablas son consultas SQL en modo Import a la base DWSES. DIETAS_R une órdenes de servicio, liquidación de dietas, turnos, tipos de dieta, servicio de nutrición, relación de dietas e IVA; solo trae liquidaciones no anuladas con valor mayor que 0 y fecha de orden desde 2024-01-01 hasta hoy.

## Observaciones
- **Fuente PBIP**: Se completó con el PBIP local (tableros/TABLERO DIETAS): visuales, filtros, segmentaciones y navegación de las 4 páginas.
- **Sin medidas**: El modelo no define medidas: las cifras salen de agregaciones en los visuales: SUM(DIETAS_R[CANTIDAD]) y SUM(DIETAS_R[VALOR_TOTAL]) en INICIO, DIETAS X TURNO y LIQUIDACION DIETAS; SUM(DIETAS[CANTIDAD]), SUM(DIETAS[ValorTotal]) y DISTINCTCOUNT(CAMAS[HCACODIGO]) en Duplicado de LIQUIDACION DIETAS.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: DIETAS[GPANOMCOM], DIETAS[PACNUMDOC]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Documentación del propietario**: El propietario documentó INICIO, DIETAS X TURNO y LIQUIDACION DIETAS (Word «1 Documentacion Tablero Dietas - Inicio.docx», «2 Documentacion Tablero Dietas por Turno.docx» y «3 Documentacion Tablero Liquidacion.docx»). Duplicado de LIQUIDACION DIETAS no está en esos documentos.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-30 · v3**: Propósito, origen de datos y descripción de las tablas completados (fuente: Word «1 Documentacion Tablero Dietas - Inicio.docx» / PBIP).
