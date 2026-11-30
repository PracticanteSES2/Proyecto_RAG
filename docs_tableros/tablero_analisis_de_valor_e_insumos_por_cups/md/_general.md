---
tablero: ANALISIS DE VALOR E INSUMOS POR CUPS
pagina: GENERAL
nombre_funcional: Detalle y valor de servicios e insumos por CUPS
bloque: General
tablas: [DETALLE]
actualizado: 2026-11-30
version: 3
---

# GENERAL

## Propósito
Según el PBIP, reúne el detalle de servicios e insumos cargados a los ingresos desde 2024 (código CUPS o de producto, descripción, cantidad, valores, especialidad y centro de costos) y su valor total por especialidad y centro de costos. El objetivo de negocio del análisis de valor está por confirmar con el área dueña. El informe tiene una sola página visible: Página 1.

## Fuentes de datos
- **DETALLE**: Tabla del modelo en modo Import, con 14 columnas visibles: FECHA_INGRESO, INGRESO, CONSECUTIVO, NOMBRE_PACIENTE, DOCUMENTO_PACIENTE, CUPS, DESCRIPCION, CANTIDAD, VALOR_SERVICIO_UNITARIO, VALOR_AJUSTE, VALOR_TOTAL, FACTURACOM, CCNOMBRE, GEEDESCRI. Qué representa cada fila: según la consulta SQL, un servicio o insumo cargado (SLNSERPRO) a una orden de servicio de un ingreso, con su código CUPS o de producto, cantidad y valores; une con UNION dos consultas: una toma el código y la descripción del producto (INNPRODUC_DW) y otra los del servicio CUPS (DIM_GENSERIPS). Excluye órdenes con estado 2 (SOSESTADO <> '2') y cargos con SERMEDICA distinto de 0, y solo carga ingresos desde el 2024-01-01 hasta hoy. Origen: consulta SQL sobre SLNSERPRO, DIM_ORDEN_SERVICIOS, DIM_INGRESO, DIM_PACIENTES, SLNFACTUR_DW en la base DWSES (Import).
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 1 tabla hay 1 en modo Import. Según el PBIP, origen de las tablas: SQL Server, base DWSES. La consulta de cada tabla se resume en el diccionario.

## Reglas de negocio
- **Filtro de todo el informe**: DETALLE[CUPS] no está vacío.

## Observaciones
- **PBIP del informe**: Los visuales, filtros, segmentadores y la navegación de cada página se tomaron del PBIP del informe (carpeta tableros/Analisis de Valor e Insumos por CUPS); el diccionario dice dónde se usa cada medida y columna.
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Las columnas que agrega cada página constan en sus Indicadores y Visuales, tomados del PBIP.
- **Página sin nombre propio**: «Página 1» es el nombre por defecto de Power BI; el informe no le puso un nombre de negocio.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: DETALLE[NOMBRE_PACIENTE], DETALLE[DOCUMENTO_PACIENTE]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: No hay documento del propietario: todo lo descrito sale del PBIP y de los metadatos del modelo. El significado de negocio marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-30 · v3**: Actualizado con el PBIP: navegación y relaciones, origen SQL de las tablas, frases de las medidas iguales al diccionario y observaciones sin la marca «Sin PBIP» (fuente: PBIP «Analisis de Valor e Insumos por CUPS»).
