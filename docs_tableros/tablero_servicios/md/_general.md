---
tablero: TABLERO SERVICIOS
pagina: GENERAL
nombre_funcional: Servicios públicos: agua, luz y gas (por confirmar)
bloque: General
tablas: [FACT_SERVICIOS]
actualizado: 2026-11-12
version: 1
---

# GENERAL

## Propósito
Por sus páginas (AGUA, LUZ, GAS) y la tabla FACT_SERVICIOS, sigue los servicios públicos de la institución. Interpretación por confirmar con el área dueña.

El informe TABLERO SERVICIOS del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO_SERVICIOS» y tiene 3 páginas en Power BI: AGUA, LUZ, GAS. El modelo tiene 1 tabla, 0 medidas, 9 columnas calculadas y 0 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **FACT_SERVICIOS**: Tabla del modelo en modo Import, con 20 columnas visibles: Oid, TipoFactura, FechaInicio, FechaFin, Consumo, Valor, ValorEmas, OidUsuario, FechaRegistro, SERVICIO, DIAS_MES, CONSUMO_PROMEDIO_DIA, NumeroFactura, TipoFacturaAgua, Mes, IndiceAgua, EtiquetaFacturaPersonalizada, VLR_TOTAL, ConsumoTotalMes, PROP_CONSUMO. Columnas calculadas: SERVICIO, DIAS_MES, CONSUMO_PROMEDIO_DIA, Mes, IndiceAgua, EtiquetaFacturaPersonalizada, VLR_TOTAL, ConsumoTotalMes, PROP_CONSUMO. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 1 tabla hay 1 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Por confirmar qué columnas agrega cada página.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
