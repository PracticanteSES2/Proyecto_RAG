---
tablero: TABLERO EDUCACION INVESTIGACION
pagina: GENERAL
nombre_funcional: Estudiantes y su historial de rotación (por confirmar)
bloque: General
tablas: [ESTUDIANTES, HISTORIAL_ROTACION]
actualizado: 2026-11-18
version: 3
---

# GENERAL

## Propósito
Por sus tablas (ESTUDIANTES, HISTORIAL_ROTACION), sigue a los estudiantes y sus rotaciones. Interpretación por confirmar con el área dueña.

El informe TABLERO EDUCACION INVESTIGACION del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO_EDUCACION_INVESTIGACION» y tiene 2 páginas en Power BI: INICIO, DETALLE. El modelo tiene 2 tablas, 0 medidas, 2 columnas calculadas y 1 relación. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **ESTUDIANTES**: Tabla del modelo en modo Import, con 38 columnas visibles: Oid, ProgramaOid, OidTipoDoc, Documento, PrimerNombre, SegundoNombre, PrimerApellido, SegundoApellido, TelefonoFijo, Celular, Email, OidProfesion, NivelFormacionOid, RequiereCertificado, DocenteOid, FechaInduccion, FechaIniRotacion, FechaFinRotacion, OIDGENESPECI, CuentaHvDigital, EAPB, ArlOid, EsquemasVacunacion, Ac, PruebaConocimientos, NotaIngreso, TieneNotaRotacion, NotaRotacion, TienePruebaFinalizar, NotaFinalizacion, TipoSeguridadOid, UsuDinamica, TipoUsuario, PROGRAMA, UNIVERSIDAD, ESPECIALIDAD, Nombre, NOMBRE COMPLETO. Columnas calculadas: NOMBRE COMPLETO. Qué representa cada fila: por confirmar.
- **HISTORIAL_ROTACION**: Tabla del modelo en modo Import, con 13 columnas visibles: Oid, OidEstudiante, OidServicio, OidEspecialidades, FechaInicio, FechaFin, Nota, TieneNota, OidUsuarioRegistro, FechaRegistro, OidDocente, Nombre, Activos. Columnas calculadas: Activos. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 2 tablas hay 2 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Por confirmar qué columnas agrega cada página.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: ESTUDIANTES[Documento], ESTUDIANTES[PrimerNombre], ESTUDIANTES[SegundoNombre], ESTUDIANTES[PrimerApellido], ESTUDIANTES[SegundoApellido], ESTUDIANTES[TelefonoFijo], ESTUDIANTES[Celular], ESTUDIANTES[Email], ESTUDIANTES[Nombre], ESTUDIANTES[NOMBRE COMPLETO]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
