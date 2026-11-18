---
tablero: TABLERO CONTROL GINECO
pagina: GENERAL
nombre_funcional: Control de ginecobstetricia: triages, ingresos, consultas, salas, partos, valoraciones y egresos (por confirmar)
bloque: General
tablas: [TRIAGES PENDIENTES, TRIAGES DIA, ESPERA_INGRESO, INGRESOS_DIA, ESPERA_VALORACION, CONSULTAS_DIA, HISTORICO_TRIAGES, CALENDARIO, HISTORICO_INGRESOS, HISTORICO_CONSULTAS, ESTADO_INGRESO, HISTORICO_ESTADOS, ESTADO_ACTUAL, ESTADOS_HIST, ESPERA_EGRESO, EGRESOS_DIA, HISTORICO_EGRESOS]
actualizado: 2026-11-18
version: 3
---

# GENERAL

## Propósito
Por sus páginas y tablas, es el control del servicio de ginecobstetricia: triages, ingresos y consultas del día y su histórico, sala general, trabajo de parto, UCI obstétrica, partos, valoraciones y egresos. Interpretación por confirmar con el área dueña.

El informe TABLERO CONTROL GINECO del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO CONTROL GINECO» y tiene 18 páginas en Power BI: INICIO, TRIAGES_DIA, INGRESOS_DIA, CONSULTAS_DIA, DATOS HISTORICOS, TRIAGES HISTORICO, INGRESOS HISTORICO, SALA GENERAL HISTORICO, MAPA DE CALOR TRIAGES, TRABAJO PARTO, SALA GENERAL, UCI OBSTETRICA, CUIDADO CRITICO HISTORICO, PARTOS, VALORACIONES, HISTORICO VALORACIONES, EGRESOS, EGRESOS_HIST. El modelo tiene 17 tablas, 0 medidas, 5 columnas calculadas y 6 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **TRIAGES PENDIENTES**: Tabla del modelo en modo DirectQuery, con 3 columnas visibles: TURNO, TIEMPO_MAX_ESPERA_PAC, Paciente. Qué representa cada fila: por confirmar.
- **TRIAGES DIA**: Tabla del modelo en modo DirectQuery, con 22 columnas visibles: OID_TRIAGE, GPADOCUME, HCCODIGO, GPANOMBRE, GPASEGNOM, GPAAPELLI, GPASEGAPE, ENTNOMBRE, LLEGADA_PORTERO, FECHA_TRIAGE, DESCRI_TRIGE, HORA, MIN, AÑO, MES, ASEGURADORA, FECHA, HORA_LLEGADA, HORA_TRIAGE, TramoHorario_TRIAG_DIA, NOMBRE_COMP, TIEMPO_PARA_TRIAGE_DIA. Columnas calculadas: NOMBRE_COMP, TIEMPO_PARA_TRIAGE_DIA. Qué representa cada fila: por confirmar.
- **ESPERA_INGRESO**: Tabla del modelo en modo DirectQuery, con 9 columnas visibles: Paciente, DOCUMENTO, GPANOMBRE, GPASEGNOM, GPAAPELLI, GPASEGAPE, GPADOCUME, TIEMPO_ESPERA_ADMI, NOMBRE_COMP. Columnas calculadas: NOMBRE_COMP. Qué representa cada fila: por confirmar.
- **INGRESOS_DIA**: Tabla del modelo en modo DirectQuery, con 5 columnas visibles: GPANOMCOM, PACNUMDOC, TIEMPO_ESPERA, HORA_TRIAGE, HORA_ADMISION. Qué representa cada fila: por confirmar.
- **ESPERA_VALORACION**: Tabla del modelo en modo DirectQuery, con 5 columnas visibles: GPANOMCOM, PACNUMDOC, TIEMPO_ESPERA_CONSUL, TIPO_TRIAGE, HCCODIGO. Qué representa cada fila: por confirmar.
- **CONSULTAS_DIA**: Tabla del modelo en modo DirectQuery, con 22 columnas visibles: OID_TRIAGE, DOCUMENTO, TIPO_TRIAGE, NOM1, NOM2, NOM3, NOM4, ENTNOMBRE, LLEGADA_PORTERO, FECHA_TRIAGE, FECHA_ADMISION, FECHA_FOLIO, ASEGURADORA, FECHA, FECHA_CONSULTA, HORA_ADMISION, HORA_CONSULTA, TIEMPO_ESPERA_CONS, TramoHorario_CONS_DIA, TRAMO_ADMISION, HCCODIGO, NOMBRE_COMP. Columnas calculadas: NOMBRE_COMP. Qué representa cada fila: por confirmar.
- **HISTORICO_TRIAGES**: Tabla del modelo en modo Import, con 21 columnas visibles: OID_TRIAGE, GPADOCUME, HCCODIGO, GPANOMBRE, GPASEGNOM, GPAAPELLI, GPASEGAPE, ENTNOMBRE, LLEGADA_PORTERO, FECHA_TRIAGE, DESCRI_TRIGE, HORA, MIN, AÑO, MES, ASEGURADORA, FECHA, HORA_LLEGADA, HORA_TRIAGE, TramoHorario_TRIAG_DIA, DIA_SEMANA. Columnas calculadas: DIA_SEMANA. Qué representa cada fila: por confirmar.
- **CALENDARIO**: Tabla calculada con DAX en modo Import, con 1 columnas visibles: Date. Qué representa cada fila: por confirmar.
- **HISTORICO_INGRESOS**: Tabla del modelo en modo Import, con 7 columnas visibles: GPANOMCOM, PACNUMDOC, TIEMPO_ESPERA, HORA_TRIAGE, HORA_ADMISION, FECHA, OID_INGRESO. Qué representa cada fila: por confirmar.
- **HISTORICO_CONSULTAS**: Tabla del modelo en modo Import, con 21 columnas visibles: OID_TRIAGE, DOCUMENTO, TIPO_TRIAGE, NOM1, NOM2, NOM3, NOM4, ENTNOMBRE, LLEGADA_PORTERO, FECHA_TRIAGE, FECHA_ADMISION, FECHA_FOLIO, ASEGURADORA, FECHA, FECHA_CONSULTA, HORA_ADMISION, HORA_CONSULTA, TIEMPO_ESPERA_CONS, TramoHorario_CONS_DIA, TRAMO_ADMISION, HCCODIGO. Qué representa cada fila: por confirmar.
- **ESTADO_INGRESO**: Tabla del modelo en modo DirectQuery, con 18 columnas visibles: OID, HCCODIGO, GPANOMCOM, PACNUMDOC, GENARESER, INGRESO, HCNTIPHIS, TIEMPO_ESTADO, AINFECING, AINCONSEC, HCACODIGO, PARTO, HIS_PARTO, FEC_TP, FEC_CES, HIS_CES, ESTADO, TIEMPO_DESDE_VALORACION. Qué representa cada fila: por confirmar.
- **HISTORICO_ESTADOS**: Tabla del modelo en modo Import, con 19 columnas visibles: OID, HCCODIGO, GPANOMCOM, PACNUMDOC, GENARESER, INGRESO, HCNTIPHIS, TIEMPO_ESTADO, TIEMPO_DESDE_VALORACION, AINFECING, AINCONSEC, HCACODIGO, PARTO, HIS_PARTO, FEC_TP, FEC_CES, HIS_CES, ESTADO, FECHA. Qué representa cada fila: por confirmar.
- **ESTADO_ACTUAL**: Tabla del modelo en modo DirectQuery, con 8 columnas visibles: HCACODIGO, AINCONSEC, GPANOMCOM, HESFECING, HESFECSAL, ESTADO, PACNUMDOC, TIEMPO_EST. Qué representa cada fila: por confirmar.
- **ESTADOS_HIST**: Tabla del modelo en modo Import, con 9 columnas visibles: HESFECING, HESFECSAL, FECHA, TIEMPO, ADNINGRES, ESTADO, GPANOMCOM, PACNUMDOC, HCACODIGO. Qué representa cada fila: por confirmar.
- **ESPERA_EGRESO**: Tabla del modelo en modo DirectQuery, con 5 columnas visibles: PACNUMDOC, GPANOMCOM, OID, TIEMPO_PARA_EGRESO, HORA_CIERRE. Qué representa cada fila: por confirmar.
- **EGRESOS_DIA**: Tabla del modelo en modo Import, con 22 columnas visibles: INGRESO, FECHAINGRESO, TIPOINGRESO, ORDENSALIDADGH, FECORDENSALIDADGH, TiempoMinutos, TiempoMinutos2, TIEMPO_EST, FECHAENTREGA, FECINGCAMA, MININGASIGCAM, FECEGRESO, CAMAEGRESO, SUBGRUPO, HCFECFOL, TIEMPO_EGRESO_OK, VALIDADOR, FECHA, DOCUMENTO, Paciente, HORA_SALIDA, HORA_FOLIO_SALIDA. Qué representa cada fila: por confirmar.
- **HISTORICO_EGRESOS**: Tabla del modelo en modo Import, con 17 columnas visibles: INGRESO, FECHAINGRESO, TIPOINGRESO, ORDENSALIDADGH, FECORDENSALIDADGH, TiempoMinutos, TiempoMinutos2, FECHAENTREGA, FECINGCAMA, MININGASIGCAM, FECEGRESO, CAMAEGRESO, SUBGRUPO, HCFECFOL, TIEMPO_EGRESO_OK, VALIDADOR, FECHA. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 17 tablas hay 9 en modo DirectQuery, 8 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Por confirmar qué columnas agrega cada página.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: TRIAGES PENDIENTES[Paciente], TRIAGES DIA[GPANOMBRE], TRIAGES DIA[GPASEGNOM], TRIAGES DIA[GPAAPELLI], TRIAGES DIA[GPASEGAPE], ESPERA_INGRESO[Paciente], ESPERA_INGRESO[DOCUMENTO], ESPERA_INGRESO[GPANOMBRE], ESPERA_INGRESO[GPASEGNOM], ESPERA_INGRESO[GPAAPELLI], ESPERA_INGRESO[GPASEGAPE], INGRESOS_DIA[GPANOMCOM], INGRESOS_DIA[PACNUMDOC], ESPERA_VALORACION[GPANOMCOM], ESPERA_VALORACION[PACNUMDOC], CONSULTAS_DIA[DOCUMENTO], CONSULTAS_DIA[NOM1], CONSULTAS_DIA[NOM2], CONSULTAS_DIA[NOM3], CONSULTAS_DIA[NOM4], HISTORICO_TRIAGES[GPANOMBRE], HISTORICO_TRIAGES[GPASEGNOM], HISTORICO_TRIAGES[GPAAPELLI], HISTORICO_TRIAGES[GPASEGAPE], HISTORICO_INGRESOS[GPANOMCOM] y 18 más. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
