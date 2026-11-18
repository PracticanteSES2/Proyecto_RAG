---
tablero: TABLERO UNIDAD COORDINADA DE FRACTURAS
pagina: GENERAL
nombre_funcional: Caracterización de la unidad coordinada de fracturas (por confirmar)
bloque: General
tablas: [Base de datos, Registro de fracturas]
actualizado: 2026-11-18
version: 3
---

# GENERAL

## Propósito
Por sus páginas (CARACTERIZACIÓN) y tablas (Base de datos, Registro de fracturas), caracteriza los casos de la unidad coordinada de fracturas. Interpretación por confirmar con el área dueña.

El informe TABLERO UNIDAD COORDINADA DE FRACTURAS del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO UNIDAD COORDINADA DE FRACTURAS» y tiene 2 páginas en Power BI: CARACTERIZACIÓN, CARACTERIZACIÓN PAG 2. El modelo tiene 2 tablas, 0 medidas, 7 columnas calculadas y 0 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **Base de datos**: Tabla del modelo en modo Import, con 235 columnas visibles: UBICACIÓN, DOCUMENTO, PRIMER APELLIDO, SEGUNDO APELLIDO, PRIMER NOMBRE, SEGUNDO NOMBRE, GENERO, FECHA DE NACIMIENTO, EDAD, ESTADO CIVIL, RESIDENCIA, PROCEDENCIA, REGIMEN, ASEGURADOR, NOMBRE DEL ACUDIENTE, TELEFONO, POLIFARMARCIA, INGESTA DE LACTEOS, INGESTA DE ALCOHOL, NIVEL DE TABAQUISMO, PESO, TALLA, IMC, FECHA DE INGRESO, VIA DE INGRESO, USO DE GLUCOCORTICOIDES, DX DE ARTRITIS REUMATOIDE, PADRES CON FX DE CADERA, FRACTURA PREVIA, TRATAMIENTO ESPECIFICO PREVIO , VIT D/CALCIO PREVIA, RIESGO ANESTESICO ASA, ICM CHARLSON , BARTHEL PREVIO, FAC PREVIO, ESTADO COGNITIVO, FECHA DE FRACTURA ACTUAL, SITIO FRACTURA ACTUAL, TIPO DE FRACTURA, MECANISMO DE FRACTURA y 195 más. Columnas calculadas: rango_edad, ESCALA_BARTHEL, COMORBILIDAD_CHARLSON, TIPO_FRACTURA, RIESGO_CAIDAS_FAC, EVALUACION_FRAX_CADERA, ReadmisionUltimos3Meses. Qué representa cada fila: por confirmar.
- **Registro de fracturas**: Tabla del modelo en modo Import, con 30 columnas visibles: DOCUMENTO, FECHA DE INGRESO, FRACTURA PREVIA, FRACTURA ACTUAL, FECHA 1° CONTROL, CONTROL 1 NUEVA FRACTURA, FECHA 2° CONTROL, CONTROL 2 NUEVA FRACTURA, FECHA 3° CONTROL, CONTROL 3 NUEVA FRACTURA, FECHA 4° CONTROL, CONTROL 4 NUEVA FRACTURA, FECHA 5° CONTROL, CONTROL 5 NUEVA FRACTURA, FECHA 6° CONTROL, CONTROL 6 NUEVA FRACTURA, FECHA 7° CONTROL, CONTROL 7 NUEVA FRACTURA, FECHA 8° CONTROL, CONTROL 8 NUEVA FRACTURA, FECHA 9° CONTROL, CONTROL 9 NUEVA FRACTURA, FECHA 10° CONTROL, CONTROL 10 NUEVA FRACTURA, FECHA 11° CONTROL, CONTROL 11 NUEVA FRACTURA, FECHA 12° CONTROL, CONTROL 12 NUEVA FRACTURA, FECHA 13° CONTROL, CONTROL 13 NUEVA FRACTURA. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 2 tablas hay 2 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Por confirmar qué columnas agrega cada página.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: Base de datos[DOCUMENTO], Base de datos[PRIMER APELLIDO], Base de datos[SEGUNDO APELLIDO], Base de datos[PRIMER NOMBRE], Base de datos[SEGUNDO NOMBRE], Base de datos[FECHA DE NACIMIENTO], Base de datos[NOMBRE DEL ACUDIENTE], Base de datos[TELEFONO], Registro de fracturas[DOCUMENTO]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
