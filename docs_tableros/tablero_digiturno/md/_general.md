---
tablero: TABLERO DIGITURNO
pagina: GENERAL
nombre_funcional: Turnos del digiturno: atenciones del día, histórico, no atendidos y tiempos (por confirmar)
bloque: General
tablas: [TURNOS_DIA, HISTORICO]
actualizado: 2026-11-18
version: 2
---

# GENERAL

## Propósito
Por sus páginas y medidas, sigue los turnos del digiturno: atenciones del día, histórico, detalle de no atendidos, comparativo por meses y tiempo promedio por tramo horario. Interpretación por confirmar con el área dueña.

El informe TABLERO DIGITURNO del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO DIGITURNO» y tiene 5 páginas en Power BI: ATENCIONES DIA, HISTORICO, DETALLE NO ATENDIDOS, COMPARATIVO MESES, PROMEDIO TIEMPO POR TRAMO HORARIO. El modelo tiene 2 tablas, 4 medidas, 2 columnas calculadas y 0 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **TURNOS_DIA**: Tabla del modelo en modo DirectQuery, con 14 columnas visibles: PREFTURNO, TURNO, DIGITURNO, FECTURNO, FECATENCIONTUR, FECINGRESO, INGRESO, MINUTOS, FACTUTURNO, FACTUINGRESO, HCLLPERSON, COLABORADOR, ESPERA_TURNO, TIEMPO_ESPERA. Columnas calculadas: ESPERA_TURNO. Guarda las medidas TIEMPO_REAL_MAYOR. Qué representa cada fila: por confirmar.
- **HISTORICO**: Tabla del modelo en modo Import, con 23 columnas visibles: PREFTURNO, TURNO, DIGITURNO, FECTURNO, FECATENCIONTUR, FECINGRESO, INGRESO, MINUTOS, FACTUTURNO, FACTUINGRESO, LLAMADOTIPO, COLABORADOR, GPANOMCOM, PACNUMDOC, NUM_DIA, DIA_SEMANA, TRAMO_HORA, ORDEN_TRAMO, VALOR_FACTURADO, FACTURACION_LABORATORIO, FACTURACION_IMAGENES, FACTURACION_CONSULTA_AMBULATORIA, FACTURADOR. Columnas calculadas: ORDEN_TRAMO. Guarda las medidas ATENCIONES_2024, ATENCIONES_2025, TIEMPO_REAL_ATENCION. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 2 tablas hay 1 en modo DirectQuery, 1 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Definiciones
- **Medida TIEMPO_REAL_MAYOR**: Cálculo compuesto con las funciones AVERAGEX, IF, ISBLANK, DATEDIFF y BLANK sobre la tabla TURNOS_DIA. Significado de negocio por confirmar. Medida [TIEMPO_REAL_MAYOR] de la tabla TURNOS_DIA; la fórmula DAX literal está en el diccionario.
- **Medida ATENCIONES_2024**: Calcula el promedio de la columna MINUTOS de HISTORICO, con los filtros de la fórmula. Significado de negocio por confirmar. Medida [ATENCIONES_2024] de la tabla HISTORICO; la fórmula DAX literal está en el diccionario.
- **Medida ATENCIONES_2025**: Calcula el promedio de la columna MINUTOS de HISTORICO, con los filtros de la fórmula. Significado de negocio por confirmar. Medida [ATENCIONES_2025] de la tabla HISTORICO; la fórmula DAX literal está en el diccionario.
- **Medida TIEMPO_REAL_ATENCION**: Cálculo compuesto con las funciones AVERAGEX, IF, ISBLANK, DATEDIFF y BLANK sobre la tabla HISTORICO. Significado de negocio por confirmar. Medida [TIEMPO_REAL_ATENCION] de la tabla HISTORICO; la fórmula DAX literal está en el diccionario.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Qué se puede consultar**: Constan las 4 medidas del modelo con su fórmula (Definiciones y diccionario) y las tablas, columnas y relaciones. No consta qué medida o columna muestra cada página: por confirmar.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: HISTORICO[GPANOMCOM], HISTORICO[PACNUMDOC]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
