---
tablero: TABLERO NUEVA EPS
pagina: GENERAL
nombre_funcional: Atenciones de Nueva EPS: triages, urgencias, cirugías, partos, referencia y ocupación (por confirmar)
bloque: General
tablas: [OPORTUNIDAD_TRIAGE, CONSULTA_URGENCIAS, CIRUGIAS, ATENCIONES_GINECO, PARTOS, REFERENCIA, CONSULTAS_PRIORITARIAS, PACIENTES_OBSERVADOS, PACIENTES_HOSPITALIZADOS, %OCUPACIONAL]
actualizado: 2026-11-30
version: 4
---

# GENERAL

## Propósito
Por el nombre del informe y sus tablas, reúne atenciones relacionadas con Nueva EPS: oportunidad de triage, consultas de urgencias y prioritarias, cirugías, atenciones de ginecología, partos, referencia, pacientes observados y hospitalizados y porcentaje ocupacional. Interpretación por confirmar con el área dueña.

El informe TABLERO NUEVA EPS del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO NUEVA EPS» y tiene 1 página en Power BI: TRIAGES ATENDIDOS. El modelo tiene 10 tablas, 2 medidas, 6 columnas calculadas y 1 relación. Páginas visibles: TRIAGES ATENDIDOS (todas las del informe).

## Fuentes de datos
- **OPORTUNIDAD_TRIAGE**: Tabla del modelo en modo Import, con 17 columnas visibles: ASEGURADORA, OID_TRIAGE, GPADOCUME, HCCODIGO, GPANOMBRE, GPASEGNOM, GPAAPELLI, GPASEGAPE, ENTNOMBRE, LLEGADA_PORTERO, FECHA_TRIAGE, DESCRI_TRIGE, HORA, MIN, AÑO, MES, FECHA. Qué representa cada fila: un triage (DIM_TRIAGE) del día anterior (HCTFECTRI = ayer), excluida la clasificación UA, con su aseguradora agrupada. Origen: consulta SQL sobre DIM_TRIAGE, DIM_ENTIDAD, DIM_HCNCLAURGTR, DIM_HCNCONTRDT en la base DWSES (Import).
- **CONSULTA_URGENCIAS**: Tabla del modelo en modo Import, con 14 columnas visibles: ASEGURADORA, tiempo_consulta, OID_TRIAGE, DOCUMENTO, TIPO_TRIAGE, NOM1, NOM2, NOM3, NOM4, ENTNOMBRE, LLEGADA_PORTERO, FECHA_TRIAGE, FECHA_ADMISION, FECHA_FOLIO. Columnas calculadas: tiempo_consulta. Qué representa cada fila: por confirmar. Origen: consulta SQL sobre DIM_TRIAGE, DIM_HCNCLAURGTR, DIM_MEDICO, DIM_ENTIDAD, DIM_DIAGNOSTICO en la base DWSES (Import).
- **CIRUGIAS**: Tabla del modelo en modo Import, con 18 columnas visibles: CEDULA, FECHA_CIRUGIA, PRIMER_NOMBRE, SEGUNDO_NOMBRE, PRIMER_APELLIDO, SEGUNDO APELLIDO, Sexo, CIRUJANO, ESPECIALIDAD, ASEGURADOR, INGRESO, DIAGNOSTICO, NOM_DIAGNOSTICO, CIRUGIA, CUPS, TIPO, TIPO_INGRESO, ASEGURADORA. Qué representa cada fila: por confirmar. Origen: consulta SQL sobre DIM_HCM000009, DIM_FOLIO, DIM_PACIENTES, DIM_MEDICO, DIM_GENESPMED en la base DWSES (Import).
- **ATENCIONES_GINECO**: Tabla del modelo en modo Import, con 6 columnas visibles: PACNUMDOC, NUM_INGRESO, GDENOMBRE, MES_INGRESO, HORA_INGRESO, ASEGURADORA. Qué representa cada fila: por confirmar. Origen: consulta SQL sobre DIM_INGRESO, DIM_ASEGURADORA, DIM_PACIENTES en la base DWSES (Import).
- **PARTOS**: Tabla del modelo en modo Import, con 26 columnas visibles: ate_oid, ate_fecha, genPacien, adnIngreso, ate_procede, ate_conducta, ate_estadoA, ate_formTerEmb, ate_ccesarea, ate_fechaPar, ate_horaPar, ate_analgesia, ate_caunAnalg, genMedico, ate_diagIngreso, ate_diagEgreso, diagIngreso, diagEgreso, usu_oid, veces, GDENOMBRE, FECHA, TIPO_PARTO, ASEGURADORA, Cesareas, PARTOS. Columnas calculadas: TIPO_PARTO, Cesareas, PARTOS. Guarda las medidas RELACION_PARTOS_VAGINALES_CESAREA. Qué representa cada fila: por confirmar. Origen: consulta SQL sobre FACT_PARTOS en la base DWSES (Import).
- **REFERENCIA**: Tabla del modelo en modo Import, con 11 columnas visibles: OID, DEPENDENCIAOID, PACIENTEIDEN, FECHALLAM, FECHALLEG, ESTADOSOID, PRESTADORESOID, MEDICOOID, NOMBRE_ESTADO, NOMBRE_CAUSA, ASEGURADORA. Qué representa cada fila: por confirmar. Origen: consulta SQL sobre fact_referencia, DIM_CAUSAS_RECEPCION, DIM_CAUSAS, DIM_ESTADOS_ACEPTACION, DIM_PACIENTES en la base DWSES (Import).
- **CONSULTAS_PRIORITARIAS**: Tabla del modelo en modo Import, con 6 columnas visibles: PACNUMDOC, CCMPACNOM, FECHA_CITA_ASIGNADA, CMANOMBRE, GDENOMBRE, ASEGURADORA. Qué representa cada fila: una cita médica del día anterior en estado 2 cuyo tipo (CMANOMBRE) contiene «PRIORITARIA», con su aseguradora agrupada. Origen: consulta SQL sobre CITAS_MEDICAS, DIM_MEDICO, DIM_ESPECIALIDAD, DIM_PACIENTES, DIM_ASEGURADORA en la base DWSES (Import).
- **PACIENTES_OBSERVADOS**: Tabla del modelo en modo Import, con 5 columnas visibles: PACNUMDOC, GDENOMBRE, FECHA_INGRESO, ASEGURADORA, GASNOMBRE. Qué representa cada fila: un ingreso de tipo 1 (AINTIPING = '1') con AINURGCON = '0' en las áreas de servicio 2 y 42, con documento y aseguradora del paciente. Origen: consulta SQL sobre DIM_INGRESO, DIM_PACIENTES, DIM_ASEGURADORA, AREA_SERVICIO en la base DWSES (Import).
- **PACIENTES_HOSPITALIZADOS**: Tabla del modelo en modo Import, con 5 columnas visibles: PACNUMDOC, GDENOMBRE, FECHA_INGRESO, GASNOMBRE, ASEGURADORA. Qué representa cada fila: un ingreso de tipo 2 (AINTIPING = '2') con AINURGCON = '0' en las áreas de servicio 2 y 42, con documento y aseguradora del paciente. Origen: consulta SQL sobre DIM_INGRESO, DIM_PACIENTES, DIM_ASEGURADORA, AREA_SERVICIO en la base DWSES (Import).
- **%OCUPACIONAL**: Tabla del modelo en modo Import, con 6 columnas visibles: codcama, FECHA, SERVICIO, estado, OCUPADA, DISPONIBLE. Columnas calculadas: OCUPADA, DISPONIBLE. Guarda las medidas %OCUPACIONALC. Qué representa cada fila: una cama con su servicio y estado en la fecha del día anterior (fechades = ayer). Origen: consulta SQL sobre [dwses].[dbo].[estados_camas], [dwses].[dbo].[camas_ocupadas] en la base DWSES (Import).
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 10 tablas hay 10 en modo Import. Según el PBIP, origen de las tablas: SQL Server, base DWSES. La consulta de cada tabla se resume en el diccionario.

## Definiciones
- **Medida RELACION_PARTOS_VAGINALES_CESAREA**: Suma de PARTOS[PARTOS] (partos vaginales) dividida entre la suma de PARTOS[Cesareas] (división directa, sin DIVIDE). Significado de negocio por confirmar. Unidad: razón partos vaginales por cesárea. Medida [RELACION_PARTOS_VAGINALES_CESAREA] de la tabla PARTOS; la fórmula DAX literal está en el diccionario.
- **Medida %OCUPACIONALC**: Suma de '%OCUPACIONAL'[OCUPADA] dividida entre la suma de '%OCUPACIONAL'[DISPONIBLE] (división directa, sin DIVIDE). Significado de negocio por confirmar. Unidad: porcentaje. Medida [%OCUPACIONALC] de la tabla %OCUPACIONAL; la fórmula DAX literal está en el diccionario.

## Reglas de negocio
- **Relaciones del modelo**: CONSULTA_URGENCIAS[OID_TRIAGE] -> OPORTUNIDAD_TRIAGE[OID_TRIAGE] (filtro en ambos sentidos)

## Observaciones
- **PBIP del informe**: Los visuales, filtros, segmentadores y la navegación de cada página se tomaron del PBIP del informe (carpeta tableros/TABLERO NUEVA EPS); el diccionario dice dónde se usa cada medida y columna.
- **Qué se puede consultar**: Constan las 2 medidas del modelo con su fórmula (Definiciones y diccionario) y las tablas, columnas y relaciones. Cada página documenta sus indicadores, visuales y filtros desde el PBIP.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: OPORTUNIDAD_TRIAGE[GPANOMBRE], OPORTUNIDAD_TRIAGE[GPASEGNOM], OPORTUNIDAD_TRIAGE[GPAAPELLI], OPORTUNIDAD_TRIAGE[GPASEGAPE], CONSULTA_URGENCIAS[DOCUMENTO], CONSULTA_URGENCIAS[NOM1], CONSULTA_URGENCIAS[NOM2], CONSULTA_URGENCIAS[NOM3], CONSULTA_URGENCIAS[NOM4], CIRUGIAS[CEDULA], CIRUGIAS[PRIMER_NOMBRE], CIRUGIAS[SEGUNDO_NOMBRE], CIRUGIAS[PRIMER_APELLIDO], CIRUGIAS[SEGUNDO APELLIDO], ATENCIONES_GINECO[PACNUMDOC], REFERENCIA[PACIENTEIDEN], CONSULTAS_PRIORITARIAS[PACNUMDOC], CONSULTAS_PRIORITARIAS[CCMPACNOM], PACIENTES_OBSERVADOS[PACNUMDOC], PACIENTES_HOSPITALIZADOS[PACNUMDOC]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: No hay documento del propietario: todo lo descrito sale del PBIP y de los metadatos del modelo. El significado de negocio marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
- **2026-11-30 · v4**: Actualizado con el PBIP: navegación y relaciones, origen SQL de las tablas, frases de las medidas iguales al diccionario y observaciones sin la marca «Sin PBIP» (fuente: PBIP «TABLERO NUEVA EPS»).
