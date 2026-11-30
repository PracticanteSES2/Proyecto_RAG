---
tablero: TABLERO EDUCACION INVESTIGACION
pagina: GENERAL
nombre_funcional: Estudiantes y su historial de rotación (por confirmar)
bloque: General
tablas: [ESTUDIANTES, HISTORIAL_ROTACION]
actualizado: 2026-11-30
version: 4
---

# GENERAL

## Propósito
Por sus tablas (ESTUDIANTES, HISTORIAL_ROTACION), sigue a los estudiantes y sus rotaciones. Interpretación por confirmar con el área dueña.

El informe TABLERO EDUCACION INVESTIGACION del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO_EDUCACION_INVESTIGACION» y tiene 2 páginas en Power BI: INICIO, DETALLE. El modelo tiene 2 tablas, 0 medidas, 2 columnas calculadas y 1 relación. Páginas visibles: INICIO; las demás están ocultas y se recorren con botones.

## Fuentes de datos
- **ESTUDIANTES**: Tabla del modelo en modo Import, con 38 columnas visibles: Oid, ProgramaOid, OidTipoDoc, Documento, PrimerNombre, SegundoNombre, PrimerApellido, SegundoApellido, TelefonoFijo, Celular, Email, OidProfesion, NivelFormacionOid, RequiereCertificado, DocenteOid, FechaInduccion, FechaIniRotacion, FechaFinRotacion, OIDGENESPECI, CuentaHvDigital, EAPB, ArlOid, EsquemasVacunacion, Ac, PruebaConocimientos, NotaIngreso, TieneNotaRotacion, NotaRotacion, TienePruebaFinalizar, NotaFinalizacion, TipoSeguridadOid, UsuDinamica, TipoUsuario, PROGRAMA, UNIVERSIDAD, ESPECIALIDAD, Nombre, NOMBRE COMPLETO. Columnas calculadas: NOMBRE COMPLETO. Qué representa cada fila: un estudiante de PLANILLAUSUARIO.DBO.Do_Estudiantes con su programa (Do_Programas), institución (Do_Intitucion), especialidad (Do_Especialidades) y nivel de formación (Do_NivelFormacion). Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.Do_Estudiantes, PLANILLAUSUARIO.DBO.Do_Programas, PLANILLAUSUARIO.DBO.Do_Intitucion, PLANILLAUSUARIO.DBO.Do_Especialidades, PLANILLAUSUARIO.DBO.Do_NivelFormacion en la base DWSES (Import).
- **HISTORIAL_ROTACION**: Tabla del modelo en modo Import, con 13 columnas visibles: Oid, OidEstudiante, OidServicio, OidEspecialidades, FechaInicio, FechaFin, Nota, TieneNota, OidUsuarioRegistro, FechaRegistro, OidDocente, Nombre, Activos. Columnas calculadas: Activos. Qué representa cada fila: una rotación de PLANILLAUSUARIO.DBO.Do_HistorialRotacionEstudiante con el nombre de su especialidad (Do_Especialidades). Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.Do_HistorialRotacionEstudiante, PLANILLAUSUARIO.DBO.Do_Especialidades en la base DWSES (Import).
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 2 tablas hay 2 en modo Import. Según el PBIP, origen de las tablas: SQL Server, base DWSES. La consulta de cada tabla se resume en el diccionario.

## Reglas de negocio
- **Relaciones del modelo**: HISTORIAL_ROTACION[OidEstudiante] -> ESTUDIANTES[Oid] (filtro en ambos sentidos)

## Observaciones
- **PBIP del informe**: Los visuales, filtros, segmentadores y la navegación de cada página se tomaron del PBIP del informe (carpeta tableros/TABLERO_EDUCACION_INVESTIGACION); el diccionario dice dónde se usa cada medida y columna.
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Las columnas que agrega cada página constan en sus Indicadores y Visuales, tomados del PBIP.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: ESTUDIANTES[Documento], ESTUDIANTES[PrimerNombre], ESTUDIANTES[SegundoNombre], ESTUDIANTES[PrimerApellido], ESTUDIANTES[SegundoApellido], ESTUDIANTES[TelefonoFijo], ESTUDIANTES[Celular], ESTUDIANTES[Email], ESTUDIANTES[Nombre], ESTUDIANTES[NOMBRE COMPLETO]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: No hay documento del propietario: todo lo descrito sale del PBIP y de los metadatos del modelo. El significado de negocio marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
- **2026-11-30 · v4**: Actualizado con el PBIP: navegación y relaciones, origen SQL de las tablas, frases de las medidas iguales al diccionario y observaciones sin la marca «Sin PBIP» (fuente: PBIP «TABLERO_EDUCACION_INVESTIGACION»).
