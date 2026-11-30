---
tablero: TABLERO DIGITURNO
pagina: GENERAL
nombre_funcional: Panel de seguimiento de atención al usuario con el digiturno
bloque: General
tablas: [TURNOS_DIA, HISTORICO]
actualizado: 2026-11-30
version: 3
---

# GENERAL

## Propósito
Panel de seguimiento de la atención al usuario con el digiturno: mide volúmenes de atención, tiempos de respuesta, productividad por colaborador y comportamiento de los tipos de turno o canales de atención. ATENCIONES DIA muestra los turnos de hoy; HISTORICO y sus páginas (no atendidos, comparativo por mes y mapa de calor por tramo horario) muestran los turnos desde 2025.

El informe TABLERO DIGITURNO del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO DIGITURNO» y tiene 5 páginas en Power BI: ATENCIONES DIA, HISTORICO, DETALLE NO ATENDIDOS, COMPARATIVO MESES, PROMEDIO TIEMPO POR TRAMO HORARIO. El modelo tiene 2 tablas, 4 medidas, 2 columnas calculadas y 0 relaciones.

## Fuentes de datos
- **TURNOS_DIA**: Tabla del modelo en modo DirectQuery, con 14 columnas visibles: PREFTURNO, TURNO, DIGITURNO, FECTURNO, FECATENCIONTUR, FECINGRESO, INGRESO, MINUTOS, FACTUTURNO, FACTUINGRESO, HCLLPERSON, COLABORADOR, ESPERA_TURNO, TIEMPO_ESPERA. Columnas calculadas: ESPERA_TURNO. Guarda las medidas TIEMPO_REAL_MAYOR. Cada fila es un turno del digiturno tomado hoy (consulta SQL a DWSES en DirectQuery).
- **HISTORICO**: Tabla del modelo en modo Import, con 23 columnas visibles: PREFTURNO, TURNO, DIGITURNO, FECTURNO, FECATENCIONTUR, FECINGRESO, INGRESO, MINUTOS, FACTUTURNO, FACTUINGRESO, LLAMADOTIPO, COLABORADOR, GPANOMCOM, PACNUMDOC, NUM_DIA, DIA_SEMANA, TRAMO_HORA, ORDEN_TRAMO, VALOR_FACTURADO, FACTURACION_LABORATORIO, FACTURACION_IMAGENES, FACTURACION_CONSULTA_AMBULATORIA, FACTURADOR. Columnas calculadas: ORDEN_TRAMO. Guarda las medidas ATENCIONES_2024, ATENCIONES_2025, TIEMPO_REAL_ATENCION. Cada fila es un turno del digiturno desde 2025-01-01 con su ingreso y facturación asociados (consulta SQL a DWSES).
- **Origen de los datos**: Las 2 tablas son consultas SQL a la base DWSES sobre los turnos del digiturno (HCNCONTRDT) y su tipo (HCNCONCOTRI), el ingreso, el usuario y, en HISTORICO, el paciente, la factura y los servicios facturados. TURNOS_DIA (DirectQuery) trae solo los turnos de hoy y HISTORICO (Import) los turnos desde 2025-01-01; ambas filtran los prefijos PPE, PPV, EPSE, EPSV, SOAT, LPE, LPV, FMG, PCDL, PCDF, PPL, PL, COT y SOAT - C.

## Definiciones
- **Medida TIEMPO_REAL_MAYOR**: Tiempo promedio de atención de los turnos de hoy: promedio de los minutos entre la toma del turno (FECTURNO) y su atención (FECATENCIONTUR), solo en turnos atendidos. Medida [TIEMPO_REAL_MAYOR] de la tabla TURNOS_DIA; la fórmula DAX literal está en el diccionario.
- **Medida ATENCIONES_2024**: Promedio de HISTORICO[MINUTOS] (minutos desde la toma del turno hasta el ingreso) de los turnos de 2024. No aparece en los visuales del PBIP; HISTORICO solo carga turnos desde 2025-01-01, así que queda vacía. Medida [ATENCIONES_2024] de la tabla HISTORICO; la fórmula DAX literal está en el diccionario.
- **Medida ATENCIONES_2025**: Promedio de HISTORICO[MINUTOS] (minutos desde la toma del turno hasta el ingreso) de los turnos de 2025. No aparece en los visuales del PBIP. Medida [ATENCIONES_2025] de la tabla HISTORICO; la fórmula DAX literal está en el diccionario.
- **Medida TIEMPO_REAL_ATENCION**: Tiempo promedio de atención histórico: promedio de los minutos entre la toma del turno (FECTURNO) y su atención (FECATENCIONTUR), solo en turnos atendidos. Medida [TIEMPO_REAL_ATENCION] de la tabla HISTORICO; la fórmula DAX literal está en el diccionario.

## Observaciones
- **Qué se puede consultar**: Las 4 medidas del modelo con su fórmula (Definiciones y diccionario) y las tablas y columnas. Cada página documenta sus visuales y agregaciones; [ATENCIONES_2024] y [ATENCIONES_2025] no se usan en visuales.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: HISTORICO[GPANOMCOM], HISTORICO[PACNUMDOC]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Fuente PBIP**: Se completó con el PBIP local (tableros/TABLERO DIGITURNO): visuales, filtros, semáforos y navegación de las 5 páginas.
- **Documentación del propietario**: El propietario documentó ATENCIONES DIA (Word «1 Documentacion Tablero Digiturno - Inicio.docx») y HISTORICO con sus páginas de no atendidos, comparativo por mes y mapa de calor (Word «2 Documentacion Tablero Historico.docx»).

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-30 · v3**: Propósito, origen de datos, tablas y significado de las 4 medidas completados (fuente: Word «1 Documentacion Tablero Digiturno - Inicio.docx» y «2 Documentacion Tablero Historico.docx» / PBIP).
