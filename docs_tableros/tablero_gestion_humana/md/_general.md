---
tablero: TABLERO GESTION HUMANA
pagina: GENERAL
nombre_funcional: Gestión humana: colaboradores, cumpleaños, hijos, certificaciones, documentos, pólizas y vacunas (por confirmar)
bloque: General
tablas: [COLABORADORES, HIJOS, CERTIFICADOS, DATOS PERSONALES, CARGOS, SERVICIOS, CONTROL DOCUMENTOS, POLIZAS, ESQUEMAS VACUNACION]
actualizado: 2026-11-18
version: 3
---

# GENERAL

## Propósito
Por sus páginas y tablas, reúne información de los colaboradores: datos generales, cumpleaños, hijos, certificaciones, control documental, pólizas y esquemas de vacunación. Contiene datos personales de colaboradores, cuyos valores no se documentan. Interpretación por confirmar con el área dueña.

El informe TABLERO GESTION HUMANA del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO GESTION HUMANA» y tiene 8 páginas en Power BI: GENERAL, COLABORADORES, CUMPLEAÑOS, HIJOS, CERTIFICACIONES, CONTROL DOCUMENTAL, POLIZAS, VACUNAS. El modelo tiene 9 tablas, 0 medidas, 17 columnas calculadas y 9 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **COLABORADORES**: Tabla del modelo en modo Import, con 24 columnas visibles: usu_oid, sus_tipoD, usu_documento, usu_nombres, usu_apellidos, usu_estado, usu_tipoUsu, caroid, GenUsuario, GendependOid, Estadocivil, profesion, gdpnombre, Cantidad_Hijos, NOMBRE_COMPLETO, TIENE_HIJOS, EDAD, RANGO_EDAD, usu_fecha, FECHA_INGRESO, FECHANACIMIENTO, DIA_CUMPLEAÑOS, FECHA CUMPLEAÑOS, usu_estado2. Columnas calculadas: NOMBRE_COMPLETO, TIENE_HIJOS, EDAD, RANGO_EDAD, DIA_CUMPLEAÑOS. Qué representa cada fila: por confirmar.
- **HIJOS**: Tabla del modelo en modo Import, con 12 columnas visibles: DatosPersonales, PrimerNombre, SegundoNombre, PrimerApellido, SegundoApellido, FECHANACIMIENTO, Documento, Genero, NOMBRE_HIJO, EDAD_HIJO, RANGO_EDAD_HIJOS, Oid. Columnas calculadas: NOMBRE_HIJO, EDAD_HIJO, RANGO_EDAD_HIJOS. Qué representa cada fila: por confirmar.
- **CERTIFICADOS**: Tabla del modelo en modo Import, con 17 columnas visibles: Oid, OidOtroEstudio, OidUsuario, Fecha, Participacion, Lugar, OidDetalleControlHL, Observacion, Horas, EsBecado, EsReconocimiento, nombre, VECES, NOMBRE_MAYUSC, VIGENCIA, VENCIDAS, Color_Vigencia. Columnas calculadas: NOMBRE_MAYUSC, VENCIDAS, Color_Vigencia. Qué representa cada fila: por confirmar.
- **DATOS PERSONALES**: Tabla del modelo en modo Import, con 60 columnas visibles: Oid, usuario, Direccion, TelefonoFijo, Celular, TelefonoEmergencia, Email, FECHANACIMIENTO, Barrio, FecExpDocumento, Estado, Anio, FechaActualizacion, Estadocivil, GrpSanguineo, Codigo, Genero, TipoContrato, HvSES, HvPersonal, PruebaPsico, EvaTeoricoPrac, Entrevista, ExamenMedico, CertificadoInduccion, CedulaActualizada, PasadoJudicial, LibretaMilitar, CertificadoLaboral, ObservacionCertificado, DipBachiller, ActaBachiller, Resolucion, Tarjeta, Anec, Anticuerpos, Observacion, Sarlaft, VerificacionRethus, LugarNacimiento y 20 más. Columnas calculadas: GENEROS. Qué representa cada fila: por confirmar.
- **CARGOS**: Tabla del modelo en modo Import, con 5 columnas visibles: caroid, carnombre, usu_oid, Nombre_OK, Activo. Columnas calculadas: Nombre_OK. Qué representa cada fila: por confirmar.
- **SERVICIOS**: Tabla del modelo en modo Import, con 8 columnas visibles: Oid, GDPCODIGO, gdpnombre, CTNCENCOS, GDPCEDULA, GDPRESPON, GENMUNICI, OptimisticLockField. Qué representa cada fila: por confirmar.
- **CONTROL DOCUMENTOS**: Tabla del modelo en modo Import, con 12 columnas visibles: Oid, OidUsuDocu, OidUsuElaboro, OidUsuReviso, OidUsuJefe, FechaRegistro, TIPDOCUMENTO, FOLIOINICIAL, FOLIOFINAL, NOMBRE_ELABORO, APELLIDOS_ELABORO, NOM_COMP_ELABORO. Columnas calculadas: NOM_COMP_ELABORO. Qué representa cada fila: por confirmar.
- **POLIZAS**: Tabla del modelo en modo Import, con 11 columnas visibles: Oid, OidUsuario, OidEmpresaPoliza, FechaInicio, FechaFin, Observacion, OidDetalleControlHL, POLIZAS, VENCIMIENTO_POLIZA, VENCIMIENTOS_POL, GDENOMBRE. Columnas calculadas: VENCIMIENTO_POLIZA, VENCIMIENTOS_POL. Qué representa cada fila: por confirmar.
- **ESQUEMAS VACUNACION**: Tabla del modelo en modo Import, con 15 columnas visibles: Oid, OidUsuario, OidVacunacion, OidDetalleControlHL, VECES, Nom_vacuna, NOMBREVACUNA, OIDUSU, FECHA_VACUNA, TIPODOCUMENTO, FOLIOINICIAL, FOLIOFINAL, FECHADOCUMENTO, FECHAREGISTRODOCUMENTO, NOMBREDOCUMENTO. Columnas calculadas: Nom_vacuna. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 9 tablas hay 9 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Por confirmar qué columnas agrega cada página.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: COLABORADORES[usu_documento], COLABORADORES[FECHANACIMIENTO], COLABORADORES[DIA_CUMPLEAÑOS], COLABORADORES[FECHA CUMPLEAÑOS], HIJOS[PrimerNombre], HIJOS[SegundoNombre], HIJOS[PrimerApellido], HIJOS[SegundoApellido], HIJOS[FECHANACIMIENTO], HIJOS[Documento], HIJOS[NOMBRE_HIJO], DATOS PERSONALES[Direccion], DATOS PERSONALES[TelefonoFijo], DATOS PERSONALES[Celular], DATOS PERSONALES[TelefonoEmergencia], DATOS PERSONALES[Email], DATOS PERSONALES[FECHANACIMIENTO], DATOS PERSONALES[CedulaActualizada], DATOS PERSONALES[LibretaMilitar], DATOS PERSONALES[LugarNacimiento], DATOS PERSONALES[NomCompannero], DATOS PERSONALES[TipIdCompannero], DATOS PERSONALES[photo], DATOS PERSONALES[NomEmergencia], DATOS PERSONALES[NumEmergencia] y 2 más. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
