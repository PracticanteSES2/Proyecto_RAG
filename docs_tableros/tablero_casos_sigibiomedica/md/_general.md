---
tablero: CASOS SIGIBIOMEDICA
pagina: GENERAL
nombre_funcional: Casos o solicitudes de servicio de SIGIBIOMEDICA y su calificación (por confirmar)
bloque: General
tablas: [DnSoliServicio_new, DnCatServicio_new, DnNivServicio_new, DnHistorialSs_new, DnTipNecesidad_new, GrlEstado_new, CalificacionServicio_new, CalificacionRespuesta_new, usuario, GENDEPEND, DnNecesidad_new, DnPrioridad_new, usuariosolicitante]
actualizado: 2026-11-18
version: 2
---

# GENERAL

## Propósito
Por los nombres de sus tablas y de sus páginas (General y Satisfaccion), sigue las solicitudes de servicio o casos registrados en SIGIBIOMEDICA: categoría y nivel de servicio, tipo de necesidad, prioridad, estado, historial y calificación del servicio. Interpretación por confirmar con el área dueña.

El informe CASOS SIGIBIOMEDICA del área de trabajo Gestion Clinica usa el modelo semántico «Casos SIGIBIOMEDICA» y tiene 2 páginas en Power BI: General, Satisfaccion. El modelo tiene 13 tablas, 0 medidas, 7 columnas calculadas y 15 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **DnSoliServicio_new**: Tabla del modelo en modo DirectQuery, con 62 columnas visibles: Oid, ServicioOid, NecesidadOid, EstadoOid, SsDescripcion, TurnoOid, MecDeteccionOid, PrioridadOid, TipCasoOid, SsFechaC, RDeteccionOid, SsFechaFin, TipoSolicitudOid, TipNecesidadOid, UsuRegOid, UsuSoliOid, UsuAsigOid, SsNecesidadFin, OidCatServicio, EsAsignado, EsPreventivo, EsAutorizado, AmDescripcion, IdEquipo, Criticidad, HorasTrabajo, OidGenPacien, OidSolpro, Ingreso, EsAislado, TipoCama, CamaOid, Pcnpsdeve, Camaocup, OidSolicitud, Cmncitmed, OidCerAlmacen, OidDiagnostico, Hcnsolpat, FechaEvento y 22 más. Columnas calculadas: Tiempo, MES, ANO, TiempoEjec, DiferenciaTiempo. Qué representa cada fila: por confirmar.
- **DnCatServicio_new**: Tabla del modelo en modo DirectQuery, con 10 columnas visibles: Oid, CsNombre, NivServicioOid, CsAleatorio, UsuarioOid, TipNecesidadOid, TieneComponentes, UsuarioGlobal, Asignaciones, Estado. Qué representa cada fila: por confirmar.
- **DnNivServicio_new**: Tabla del modelo en modo DirectQuery, con 4 columnas visibles: Oid, NsNombre, TipNecesidadOid, TiempoRespuesta. Qué representa cada fila: por confirmar.
- **DnHistorialSs_new**: Tabla del modelo en modo DirectQuery, con 19 columnas visibles: Oid, SsOid, Hssfecha, UsuarioRegOid, UsuarioAsiOid, UsuarioSolOid, EstadoOid, SsDescripcion, HssObservaciones, HssFechaCambio, DescripCambio, EsExtemporaneo, CamaOid, Inactivo, DiasDesarrollo, PorcentajeDesarrollo, FechaProbableDesarrollo, ValorRecuperado, ValorPrefactura. Qué representa cada fila: por confirmar.
- **DnTipNecesidad_new**: Tabla del modelo en modo DirectQuery, con 5 columnas visibles: Oid, TnDescripcion, UsuarioOid, TnTiempoRes, Activo. Qué representa cada fila: por confirmar.
- **GrlEstado_new**: Tabla del modelo en modo DirectQuery, con 6 columnas visibles: Oid, GeDescripcion, GeNombe, GeColor, GeColorGcCaso, GeNombreGcCaso. Qué representa cada fila: por confirmar.
- **CalificacionServicio_new**: Tabla del modelo en modo DirectQuery, con 6 columnas visibles: Oid, PreguOid, CalRespOid, SoliOid, Respuesta, Observacion. Qué representa cada fila: por confirmar.
- **CalificacionRespuesta_new**: Tabla del modelo en modo DirectQuery, con 3 columnas visibles: Oid, CrNombre, CrCalificacion. Qué representa cada fila: por confirmar.
- **usuario**: Tabla del modelo en modo DirectQuery, con 23 columnas visibles: usu_oid, sus_tipoD, usu_documento, usu_nombres, usu_apellidos, usu_usuario, usu_estado, usu_fecha, usu_tipoUsu, usu_correo, caroid, usu_funcionario, usu_DatosPersonales, TurnoCxAsig, GenUsuario, TratamientoDatos, FechaTratamiento, FecUltimaSesion, Nombres, GendependOid, ObsUsuario, Firma, tipoIngreso. Columnas calculadas: Nombres. Qué representa cada fila: por confirmar.
- **GENDEPEND**: Tabla del modelo en modo DirectQuery, con 8 columnas visibles: Oid, GDPCODIGO, GDPNOMBRE, CTNCENCOS, GDPCEDULA, GDPRESPON, GENMUNICI, OptimisticLockField. Qué representa cada fila: por confirmar.
- **DnNecesidad_new**: Tabla del modelo en modo DirectQuery, con 4 columnas visibles: Oid, TipNecesidadOid, NeDescripcion, TiempoRespuesta. Qué representa cada fila: por confirmar.
- **DnPrioridad_new**: Tabla del modelo en modo DirectQuery, con 4 columnas visibles: Oid, PrNombre, TiempoRespuesta, Color. Qué representa cada fila: por confirmar.
- **usuariosolicitante**: Tabla del modelo en modo DirectQuery, con 23 columnas visibles: usu_oid, sus_tipoD, usu_documento, usu_nombres, usu_apellidos, usu_usuario, usu_estado, usu_fecha, usu_tipoUsu, usu_correo, caroid, usu_funcionario, usu_DatosPersonales, TurnoCxAsig, GenUsuario, TratamientoDatos, FechaTratamiento, FecUltimaSesion, GendependOid, Nombres, ObsUsuario, Firma, tipoIngreso. Columnas calculadas: Nombres. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 13 tablas hay 13 en modo DirectQuery. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Por confirmar qué columnas agrega cada página.
- **Credenciales**: El modelo trae columnas de credenciales (usuario[usu_clave], usuario[usu_password], usuariosolicitante[usu_clave], usuariosolicitante[usu_password]). Solo se deja constancia de que existen: no se listan entre las columnas de sus tablas y sus valores no se documentan.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: DnSoliServicio_new[EmailPaciente], usuario[usu_documento], usuario[usu_correo], usuario[Firma], GENDEPEND[GDPCEDULA], usuariosolicitante[usu_documento], usuariosolicitante[usu_correo], usuariosolicitante[Firma]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
