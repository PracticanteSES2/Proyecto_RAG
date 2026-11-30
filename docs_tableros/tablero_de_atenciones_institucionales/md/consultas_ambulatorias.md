---
tablero: TABLERO DE ATENCIONES INSTITUCIONALES
pagina: CONSULTAS AMBULATORIAS
nombre_funcional: Volumen y oportunidad de las consultas ambulatorias
bloque: Histórico
tablas: [CONSULTAS_AMBULATORIAS, CONSULTA_AMBULATORIAS, Calendario, MostrarProyeccion]
actualizado: 2026-11-30
version: 5
---

# CONSULTAS AMBULATORIAS

## Propósito
Muestra cuántas consultas ambulatorias (consulta externa) se atienden cada mes, compara los años con proyección opcional y presenta la oportunidad en días para consulta general, de control y de primera vez. Desde aquí se llega a DETALLE ESPECIALIDADES.

## Fuentes de datos
- **CONSULTAS_AMBULATORIAS**: Citas médicas desde 2025-11-01 con folio de historia clínica el mismo día, unidas a la tabla histórica AT_AMB_MAYO_2025 (la parte histórica cubre del 2025-01-02 al 2025-10-31). Trae asegurador, especialidad agrupada, médico, fechas de asignación y de cita, tipo de atención, primera vez o control y estado de la cita.
- **CONSULTA_AMBULATORIAS**: Totales históricos de atenciones ambulatorias por año y mes; la usa la proyección.

## Indicadores
- **Total consultas año anterior**: Total de consultas ambulatorias. En el PBIP la tarjeta se llama «TOTAL CONSULTAS AMBULATORIAS» y usa [Total_Consultas_Ambulatorias_Dinamico]: [Total Consultas] (COUNT(CONSULTAS_AMBULATORIAS[IDENTIFICACION])) del año elegido o, sin año elegido, del año cerrado, respetando el mes. [AMB_ANT] es la línea del año anterior en el gráfico.
- **Promedio mensual año anterior**: Promedio mensual de consultas. En el PBIP la tarjeta se llama «PROMEDIO MENSUAL CONSULTAS» y usa [Promedio_Consultas_ambulatorias_Dinamico]: promedio por mes de [Total Consultas] del año elegido o, sin año elegido, del año cerrado.
- **Días de asignación de cita**: Días entre la fecha en que se asigna la cita y la fecha de la cita. Cálculo: promedio_asignacion = AVERAGE(CONSULTAS_AMBULATORIAS[DIAS_REAL]); DIAS_REAL = DATEDIFF(FECHA_ASIGNA_CITA, FECHA_CITA, DAY). Unidad: días.
- **Oportunidad dinámica**: Medida Promedio_Dinamico: con filtro de fecha muestra promedio_asignacion del filtro; sin filtro muestra el del último mes cerrado (mes anterior al actual).
- **Proyección de consultas**: Medida Proyeccion_Amb: consultas cumplidas del mismo mes del año anterior por (1 + variación frente al mismo mes de hace dos años); solo con «Mostrar proyección» = SI.

## Visuales
- **Segmentadores**: ASEGURADOR, Año, Mes, ESTADO y ESPECIALIDAD.
- **Gráfico de consultas ambulatorias**: Líneas «CONSULTAS AMBULATORIAS» por mes, una línea por año y una de Proyeccion.
- **Medidores de oportunidad**: Tres medidores en días: «OPORTUNIDAD CONSULTA GENERAL» (máximo 20), «OPORTUNIDAD CONSULTA CONTROL» (máximo 20) y «OPORTUNIDAD CONSULTA PRIMERA VEZ» (máximo 15).
- **Tabla de detalle anual**: Matriz de consultas por año (filas) y mes (columnas).
- **Tarjetas de consultas**: «TOTAL CONSULTAS AMBULATORIAS» y «PROMEDIO MENSUAL CONSULTAS» en el PBIP; la documentación del propietario las muestra como «TOTAL CONSULTAS AÑO ANTERIOR» y «PROMEDIO MENSUAL AÑO ANTERIOR».
- **Botón Detalle especialidades**: Lleva a la página DETALLE ESPECIALIDADES; el botón de casa vuelve a INDICADORES.

## Reglas de negocio
- **Metas de oportunidad**: Columnas fijas GENERAL = 20, CONTROL = 20 y CONSULTA_PRA = 15 días; se usan como máximo de los medidores.
- **Exclusiones de citas**: Se excluyen citas canceladas, actividades prioritarias (nombre con PRIORI), citas sin folio y 11 especialidades por código interno.
- **Primera vez o control**: Se toma de la historia clínica; si no está, es «Primera Vez» cuando la actividad dice PRIMERA VEZ y «Control» en otro caso.
- **Estado de la cita**: 0 ASIGNADA, 1 CANCELADA, 2 CUMPLIDA, 3 INCUMPLIDA, 4 FACTURADA y 5 INATENCION.
- **Agrupación de especialidades**: Se agrupan hematología, cuidado paliativo, geriatría, neumología, rehabilitación pulmonar (espirometría, difusión con monóxido), rehabilitación cardiaca (test de caminata) y canguro (menores de 2 años). Anestesiología se divide en clínica del dolor (dos médicos específicos) y chequeo preanestésico; las variantes de «chequeo anestesia» del histórico se unifican.
- **Gastroenterología sin consulta**: Las actividades de gastroenterología que no son consulta quedan como GASTROENTEROLOGIA_QUITAR y se excluyen.
- **Una cita por día**: Si hay varios folios para el mismo asegurador, especialidad, paciente y fecha de cita, se toma el último.

## Observaciones
- **Nombre de página**: Coincide con la página CONSULTAS AMBULATORIAS del PBIP.
- **Columna OID_CITA**: AMB_ANT y AMB_ACT cuentan OID_CITA, que no existe en el modelo; el modelo cuenta IDENTIFICACION.
- **Proyección con bases distintas**: Proyeccion_Amb toma el año anterior de CONSULTAS_AMBULATORIAS (solo cumplidas) y el de hace dos años de CONSULTA_AMBULATORIAS (totales históricos); por confirmar si son comparables.
- **Regla de obstetricia**: La agrupación OBSTETRICIA compara el nombre de la actividad con 'OBST' sin comodines, así que casi nunca aplica.
- **Precedencia en Promedio_Dinamico**: La condición mezcla || y && sin paréntesis; DAX evalúa primero el &&. Por confirmar la intención.
- **Etiquetas de tarjetas**: La documentación del propietario muestra tarjetas «AÑO ANTERIOR»; el PBIP actual usa las medidas dinámicas (año elegido o año cerrado). Las tarjetas «AÑO ANTERIOR» ([Promedio Mensual Año Pasado] y COUNT de IDENTIFICACION con filtro de año anterior) quedaron en la página Duplicado de DETALLE ESPECIALIDADES.

## Historial de cambios
- **2026-10-20 · v1**: Documentación inicial a partir de la documentación del propietario.
- **2026-10-28 · v2**: Diccionario y revisión contra el modelo y el informe.
- **2026-11-03 · v3**: Cálculo de AMB_ANT corregido según el modelo sincronizado del Power BI (data/model_metadata, 2026-10-29) Autor: agente dic-pendientes.
- **2026-11-03 · v4**: Resultados de la consulta atenciones-03 contra el modelo publicado (2026-11-03) Autor: agente dic-pendientes.
- **2026-11-30 · v5**: Medidas de las tarjetas confirmadas en el PBIP; se anota la diferencia de etiquetas con la documentación (fuente: PBIP «TABLERO DE ATENCIONES INSTITUCIONALES»).
