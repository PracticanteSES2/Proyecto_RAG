---
tablero: ANALISIS DE VALOR E INSUMOS POR CUPS
pagina: GENERAL
nombre_funcional: Detalle de servicios por CUPS con cantidad y valor (por confirmar)
bloque: General
tablas: [DETALLE]
actualizado: 2026-11-18
version: 2
---

# GENERAL

## Propósito
Por el nombre del informe y las columnas de su única tabla (DETALLE), reúne el detalle de servicios prestados por código CUPS con su cantidad, valor unitario, valor de ajuste y valor total por ingreso. Interpretación por confirmar con el área dueña.

El informe ANALISIS DE VALOR E INSUMOS POR CUPS del área de trabajo Gestion Clinica usa el modelo semántico «Analisis de Valor e Insumos por CUPS» y tiene 1 página en Power BI: Página 1. El modelo tiene 1 tabla, 0 medidas, 0 columnas calculadas y 0 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **DETALLE**: Tabla del modelo en modo Import, con 14 columnas visibles: FECHA_INGRESO, INGRESO, CONSECUTIVO, NOMBRE_PACIENTE, DOCUMENTO_PACIENTE, CUPS, DESCRIPCION, CANTIDAD, VALOR_SERVICIO_UNITARIO, VALOR_AJUSTE, VALOR_TOTAL, FACTURACOM, CCNOMBRE, GEEDESCRI. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 1 tabla hay 1 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Por confirmar qué columnas agrega cada página.
- **Página sin nombre propio**: «Página 1» es el nombre por defecto de Power BI; el informe no le puso un nombre de negocio.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: DETALLE[NOMBRE_PACIENTE], DETALLE[DOCUMENTO_PACIENTE]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
