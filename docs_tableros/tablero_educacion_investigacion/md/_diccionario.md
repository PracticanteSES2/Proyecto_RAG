---
tablero: TABLERO EDUCACION INVESTIGACION
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [ESTUDIANTES, HISTORIAL_ROTACION]
actualizado: 2026-11-30
version: 3
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO EDUCACION INVESTIGACION: qué es cada tabla, medida y columna clave del modelo «TABLERO_EDUCACION_INVESTIGACION», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **ESTUDIANTES**: Tabla del modelo en modo Import, con 38 columnas visibles: Oid, ProgramaOid, OidTipoDoc, Documento, PrimerNombre, SegundoNombre, PrimerApellido, SegundoApellido, TelefonoFijo, Celular, Email, OidProfesion, NivelFormacionOid, RequiereCertificado, DocenteOid, FechaInduccion, FechaIniRotacion, FechaFinRotacion, OIDGENESPECI, CuentaHvDigital, EAPB, ArlOid, EsquemasVacunacion, Ac, PruebaConocimientos, NotaIngreso, TieneNotaRotacion, NotaRotacion, TienePruebaFinalizar, NotaFinalizacion, TipoSeguridadOid, UsuDinamica, TipoUsuario, PROGRAMA, UNIVERSIDAD, ESPECIALIDAD, Nombre, NOMBRE COMPLETO. Columnas calculadas: NOMBRE COMPLETO. Qué representa cada fila: un estudiante de PLANILLAUSUARIO.DBO.Do_Estudiantes con su programa (Do_Programas), institución (Do_Intitucion), especialidad (Do_Especialidades) y nivel de formación (Do_NivelFormacion). Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.Do_Estudiantes, PLANILLAUSUARIO.DBO.Do_Programas, PLANILLAUSUARIO.DBO.Do_Intitucion, PLANILLAUSUARIO.DBO.Do_Especialidades, PLANILLAUSUARIO.DBO.Do_NivelFormacion en la base DWSES (Import). Granularidad: una fila por estudiante (Oid). Columnas principales: Ac, ArlOid, Celular, CuentaHvDigital, DocenteOid, Documento, EAPB, Email y 30 más.
- **HISTORIAL_ROTACION**: Tabla del modelo en modo Import, con 13 columnas visibles: Oid, OidEstudiante, OidServicio, OidEspecialidades, FechaInicio, FechaFin, Nota, TieneNota, OidUsuarioRegistro, FechaRegistro, OidDocente, Nombre, Activos. Columnas calculadas: Activos. Qué representa cada fila: una rotación de PLANILLAUSUARIO.DBO.Do_HistorialRotacionEstudiante con el nombre de su especialidad (Do_Especialidades). Origen: consulta SQL sobre PLANILLAUSUARIO.DBO.Do_HistorialRotacionEstudiante, PLANILLAUSUARIO.DBO.Do_Especialidades en la base DWSES (Import). Granularidad: una fila por registro de rotación. Columnas principales: Activos, FechaFin, FechaInicio, FechaRegistro, Nombre, Nota, Oid, OidDocente y 5 más.

## Columnas calculadas
- **ESTUDIANTES[NOMBRE COMPLETO]**: Primer nombre y primer apellido del estudiante unidos con un espacio; en DETALLE se rotula «Nombre». Dato personal, sus valores no se documentan. Tipo: texto. Cálculo: `CONCATENATE(ESTUDIANTES[PrimerNombre],CONCATENATE(" ", ESTUDIANTES[PrimerApellido]))`. Se usa en: DETALLE › Tabla «Documento».
- **HISTORIAL_ROTACION[Activos]**: «ACTIVO» si la rotación empezó antes de hoy (FechaInicio < hoy) y termina hoy o después (FechaFin >= hoy); «INACTIVO» en otro caso. Es segmentador en INICIO y DETALLE. Tipo: texto. Cálculo: `IF(HISTORIAL_ROTACION[FechaFin]>=TODAY()&& HISTORIAL_ROTACION[FechaInicio]<TODAY(),"ACTIVO","INACTIVO")`. Se usa en: INICIO › Segmentación de HISTORIAL_ROTACION[Activos]; DETALLE › Segmentación de HISTORIAL_ROTACION[Activos].

## Columnas clave
- **ESTUDIANTES[Documento]**: Documento del estudiante; DISTINCTCOUNT de esta columna es «ESTUDIANTES» en los gráficos de INICIO. Dato personal, sus valores no se documentan. Tipo: texto. Valores: no se documentan (dato personal). Se usa en: INICIO › Gráfico circular «UNIVERSIDAD»; INICIO › Gráfico circular «PROGRAMA»; INICIO › Gráfico de barras agrupadas «ESPECIALIDAD»; INICIO › Gráfico circular «NIVEL DE FORMACION»; DETALLE › Tabla «Documento»; DETALLE › Segmentación de ESTUDIANTES[Documento].
- **ESTUDIANTES[Nombre]**: Nombre del nivel de formación (Do_NivelFormacion.Nombre), no del estudiante; en INICIO se rotula «NIVEL DE FORMACION» y en DETALLE «Nivel Formativo». Tipo: texto. Valores: Por confirmar. Se usa en: INICIO › Gráfico circular «NIVEL DE FORMACION»; DETALLE › Tabla «Documento».
- **ESTUDIANTES[Oid]**: Identificador del estudiante (Do_Estudiantes.Oid); DISTINCTCOUNT de esta columna es «TOTAL ESTUDIANTES». Tipo: entero. Se usa en: INICIO › Tarjeta «TOTAL ESTUDIANTES».
- **ESTUDIANTES[PROGRAMA]**: Nombre del programa académico (Do_Programas.Nombre); eje del gráfico PROGRAMA. Tipo: texto. Valores: Por confirmar. Se usa en: INICIO › Gráfico circular «PROGRAMA».
- **ESTUDIANTES[UNIVERSIDAD]**: Nombre de la institución del programa (Do_Intitucion.Nombre); eje del gráfico UNIVERSIDAD y segmentador de DETALLE. Tipo: texto. Valores: Por confirmar. Se usa en: INICIO › Gráfico circular «UNIVERSIDAD»; DETALLE › Segmentación de ESTUDIANTES[UNIVERSIDAD]; DETALLE › Tabla «Documento».
- **HISTORIAL_ROTACION[FechaFin]**: Fecha de fin de la rotación; alimenta los segmentadores de año y mes y la columna Activos. Tipo: fecha. Se usa en: INICIO › Segmentación de HISTORIAL_ROTACION[FechaFin] (Año); INICIO › Segmentación de HISTORIAL_ROTACION[FechaFin] (Mes); DETALLE › Segmentación de HISTORIAL_ROTACION[FechaFin] (Año); DETALLE › Segmentación de HISTORIAL_ROTACION[FechaFin] (Mes); DETALLE › Tabla «Documento».
- **HISTORIAL_ROTACION[FechaInicio]**: Fecha de inicio de la rotación; se usa en la columna Activos y en la tabla de DETALLE. Tipo: fecha. Se usa en: DETALLE › Tabla «Documento».
- **HISTORIAL_ROTACION[Nombre]**: Nombre de la especialidad de la rotación (Do_Especialidades.Nombre); en INICIO se rotula «ESPECIALIDAD». Tipo: texto. Valores: Por confirmar. Se usa en: INICIO › Gráfico de barras agrupadas «ESPECIALIDAD»; DETALLE › Segmentación de HISTORIAL_ROTACION[Nombre]; DETALLE › Tabla «Documento».

## Relaciones
- **HISTORIAL_ROTACION[OidEstudiante] → ESTUDIANTES[Oid]**: Muchos a uno, filtro en ambos sentidos entre HISTORIAL_ROTACION y ESTUDIANTES, activa.

## Observaciones
- **Dos conteos de estudiantes**: «TOTAL ESTUDIANTES» cuenta ESTUDIANTES[Oid] distintos y los gráficos cuentan ESTUDIANTES[Documento] distintos; pueden diferir si un documento tiene más de un registro.

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_educacion_investigacion.
- **2026-11-30 · v2**: Esqueleto actualizado con el modelo: 8 entradas nuevas y 0 obsoletas.
- **2026-11-30 · v3**: Se completaron desde el PBIP 14 entradas: dónde se usa cada medida y columna, unidades con evidencia (formato o DATEDIFF), origen SQL de las tablas y lo que calculan las columnas derivadas; el significado de negocio sigue por confirmar (fuente: PBIP «TABLERO_EDUCACION_INVESTIGACION»).
