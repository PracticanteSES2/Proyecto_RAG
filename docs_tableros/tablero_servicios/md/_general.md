---
tablero: TABLERO SERVICIOS
pagina: GENERAL
nombre_funcional: Servicios públicos: agua, luz y gas (por confirmar)
bloque: General
tablas: [FACT_SERVICIOS]
actualizado: 2026-11-30
version: 2
---

# GENERAL

## Propósito
Por sus páginas (AGUA, LUZ, GAS) y la tabla FACT_SERVICIOS, sigue los servicios públicos de la institución. Interpretación por confirmar con el área dueña.

El informe TABLERO SERVICIOS del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO_SERVICIOS» y tiene 3 páginas en Power BI: AGUA, LUZ, GAS. El modelo tiene 1 tabla, 0 medidas, 9 columnas calculadas y 0 relaciones. Páginas visibles: AGUA; las demás están ocultas y se recorren con botones.

## Fuentes de datos
- **FACT_SERVICIOS**: Tabla del modelo en modo Import, con 20 columnas visibles: Oid, TipoFactura, FechaInicio, FechaFin, Consumo, Valor, ValorEmas, OidUsuario, FechaRegistro, SERVICIO, DIAS_MES, CONSUMO_PROMEDIO_DIA, NumeroFactura, TipoFacturaAgua, Mes, IndiceAgua, EtiquetaFacturaPersonalizada, VLR_TOTAL, ConsumoTotalMes, PROP_CONSUMO. Columnas calculadas: SERVICIO, DIAS_MES, CONSUMO_PROMEDIO_DIA, Mes, IndiceAgua, EtiquetaFacturaPersonalizada, VLR_TOTAL, ConsumoTotalMes, PROP_CONSUMO. Qué representa cada fila: un registro de planillausuario.dbo.ft_general (consulta `select *` a otro servidor enlazado); por las columnas, una factura de servicio público con su tipo, periodo (FechaInicio a FechaFin), consumo y valor. Origen: consulta SQL sobre planillausuario.dbo.ft_general de un servidor enlazado, desde la base DWSES (Import).
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 1 tabla hay 1 en modo Import. Según el PBIP, origen de las tablas: SQL Server, base DWSES. La consulta de cada tabla se resume en el diccionario.

## Observaciones
- **PBIP del informe**: Los visuales, filtros, segmentadores y la navegación de cada página se tomaron del PBIP del informe (carpeta tableros/TABLERO_SERVICIOS); el diccionario dice dónde se usa cada medida y columna.
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Las columnas que agrega cada página constan en sus Indicadores y Visuales, tomados del PBIP.
- **Sin documentación del propietario**: No hay documento del propietario: todo lo descrito sale del PBIP y de los metadatos del modelo. El significado de negocio marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-30 · v2**: Actualizado con el PBIP: navegación y relaciones, origen SQL de las tablas, frases de las medidas iguales al diccionario y observaciones sin la marca «Sin PBIP» (fuente: PBIP «TABLERO_SERVICIOS»).
