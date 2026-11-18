---
tablero: TABLERO NUEVA EPS
pagina: GENERAL
nombre_funcional: Atenciones de Nueva EPS: triages, urgencias, cirugías, partos, referencia y ocupación (por confirmar)
bloque: General
tablas: [OPORTUNIDAD_TRIAGE, CONSULTA_URGENCIAS, CIRUGIAS, ATENCIONES_GINECO, PARTOS, REFERENCIA, CONSULTAS_PRIORITARIAS, PACIENTES_OBSERVADOS, PACIENTES_HOSPITALIZADOS, %OCUPACIONAL]
actualizado: 2026-11-18
version: 3
---

# GENERAL

## Propósito
Por el nombre del informe y sus tablas, reúne atenciones relacionadas con Nueva EPS: oportunidad de triage, consultas de urgencias y prioritarias, cirugías, atenciones de ginecología, partos, referencia, pacientes observados y hospitalizados y porcentaje ocupacional. Interpretación por confirmar con el área dueña.

El informe TABLERO NUEVA EPS del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO NUEVA EPS» y tiene 1 página en Power BI: TRIAGES ATENDIDOS. El modelo tiene 10 tablas, 2 medidas, 6 columnas calculadas y 1 relación. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **OPORTUNIDAD_TRIAGE**: Tabla del modelo en modo Import, con 17 columnas visibles: ASEGURADORA, OID_TRIAGE, GPADOCUME, HCCODIGO, GPANOMBRE, GPASEGNOM, GPAAPELLI, GPASEGAPE, ENTNOMBRE, LLEGADA_PORTERO, FECHA_TRIAGE, DESCRI_TRIGE, HORA, MIN, AÑO, MES, FECHA. Qué representa cada fila: por confirmar.
- **CONSULTA_URGENCIAS**: Tabla del modelo en modo Import, con 14 columnas visibles: ASEGURADORA, tiempo_consulta, OID_TRIAGE, DOCUMENTO, TIPO_TRIAGE, NOM1, NOM2, NOM3, NOM4, ENTNOMBRE, LLEGADA_PORTERO, FECHA_TRIAGE, FECHA_ADMISION, FECHA_FOLIO. Columnas calculadas: tiempo_consulta. Qué representa cada fila: por confirmar.
- **CIRUGIAS**: Tabla del modelo en modo Import, con 18 columnas visibles: CEDULA, FECHA_CIRUGIA, PRIMER_NOMBRE, SEGUNDO_NOMBRE, PRIMER_APELLIDO, SEGUNDO APELLIDO, Sexo, CIRUJANO, ESPECIALIDAD, ASEGURADOR, INGRESO, DIAGNOSTICO, NOM_DIAGNOSTICO, CIRUGIA, CUPS, TIPO, TIPO_INGRESO, ASEGURADORA. Qué representa cada fila: por confirmar.
- **ATENCIONES_GINECO**: Tabla del modelo en modo Import, con 6 columnas visibles: PACNUMDOC, NUM_INGRESO, GDENOMBRE, MES_INGRESO, HORA_INGRESO, ASEGURADORA. Qué representa cada fila: por confirmar.
- **PARTOS**: Tabla del modelo en modo Import, con 26 columnas visibles: ate_oid, ate_fecha, genPacien, adnIngreso, ate_procede, ate_conducta, ate_estadoA, ate_formTerEmb, ate_ccesarea, ate_fechaPar, ate_horaPar, ate_analgesia, ate_caunAnalg, genMedico, ate_diagIngreso, ate_diagEgreso, diagIngreso, diagEgreso, usu_oid, veces, GDENOMBRE, FECHA, TIPO_PARTO, ASEGURADORA, Cesareas, PARTOS. Columnas calculadas: TIPO_PARTO, Cesareas, PARTOS. Guarda las medidas RELACION_PARTOS_VAGINALES_CESAREA. Qué representa cada fila: por confirmar.
- **REFERENCIA**: Tabla del modelo en modo Import, con 11 columnas visibles: OID, DEPENDENCIAOID, PACIENTEIDEN, FECHALLAM, FECHALLEG, ESTADOSOID, PRESTADORESOID, MEDICOOID, NOMBRE_ESTADO, NOMBRE_CAUSA, ASEGURADORA. Qué representa cada fila: por confirmar.
- **CONSULTAS_PRIORITARIAS**: Tabla del modelo en modo Import, con 6 columnas visibles: PACNUMDOC, CCMPACNOM, FECHA_CITA_ASIGNADA, CMANOMBRE, GDENOMBRE, ASEGURADORA. Qué representa cada fila: por confirmar.
- **PACIENTES_OBSERVADOS**: Tabla del modelo en modo Import, con 5 columnas visibles: PACNUMDOC, GDENOMBRE, FECHA_INGRESO, ASEGURADORA, GASNOMBRE. Qué representa cada fila: por confirmar.
- **PACIENTES_HOSPITALIZADOS**: Tabla del modelo en modo Import, con 5 columnas visibles: PACNUMDOC, GDENOMBRE, FECHA_INGRESO, GASNOMBRE, ASEGURADORA. Qué representa cada fila: por confirmar.
- **%OCUPACIONAL**: Tabla del modelo en modo Import, con 6 columnas visibles: codcama, FECHA, SERVICIO, estado, OCUPADA, DISPONIBLE. Columnas calculadas: OCUPADA, DISPONIBLE. Guarda las medidas %OCUPACIONALC. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 10 tablas hay 10 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Definiciones
- **Medida RELACION_PARTOS_VAGINALES_CESAREA**: Calcula la división de la suma de la columna PARTOS de PARTOS entre la suma de la columna Cesareas de PARTOS. Significado de negocio por confirmar. Medida [RELACION_PARTOS_VAGINALES_CESAREA] de la tabla PARTOS; la fórmula DAX literal está en el diccionario.
- **Medida %OCUPACIONALC**: Calcula la división de la suma de la columna OCUPADA de %OCUPACIONAL entre la suma de la columna DISPONIBLE de %OCUPACIONAL. Significado de negocio por confirmar. Medida [%OCUPACIONALC] de la tabla %OCUPACIONAL; la fórmula DAX literal está en el diccionario.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Qué se puede consultar**: Constan las 2 medidas del modelo con su fórmula (Definiciones y diccionario) y las tablas, columnas y relaciones. No consta qué medida o columna muestra cada página: por confirmar.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: OPORTUNIDAD_TRIAGE[GPANOMBRE], OPORTUNIDAD_TRIAGE[GPASEGNOM], OPORTUNIDAD_TRIAGE[GPAAPELLI], OPORTUNIDAD_TRIAGE[GPASEGAPE], CONSULTA_URGENCIAS[DOCUMENTO], CONSULTA_URGENCIAS[NOM1], CONSULTA_URGENCIAS[NOM2], CONSULTA_URGENCIAS[NOM3], CONSULTA_URGENCIAS[NOM4], CIRUGIAS[CEDULA], CIRUGIAS[PRIMER_NOMBRE], CIRUGIAS[SEGUNDO_NOMBRE], CIRUGIAS[PRIMER_APELLIDO], CIRUGIAS[SEGUNDO APELLIDO], ATENCIONES_GINECO[PACNUMDOC], REFERENCIA[PACIENTEIDEN], CONSULTAS_PRIORITARIAS[PACNUMDOC], CONSULTAS_PRIORITARIAS[CCMPACNOM], PACIENTES_OBSERVADOS[PACNUMDOC], PACIENTES_HOSPITALIZADOS[PACNUMDOC]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
