---
tablero: CASOS SIGIBIOMEDICA
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [CalificacionRespuesta_new, CalificacionServicio_new, DnCatServicio_new, DnHistorialSs_new, DnNecesidad_new, DnNivServicio_new, DnPrioridad_new, DnSoliServicio_new, DnTipNecesidad_new, GENDEPEND, GrlEstado_new, usuario, usuariosolicitante]
actualizado: 2026-11-18
version: 2
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero CASOS SIGIBIOMEDICA: qué es cada tabla, medida y columna clave del modelo «Casos SIGIBIOMEDICA», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **CalificacionRespuesta_new**: Tabla del modelo en modo DirectQuery, con 3 columnas visibles: Oid, CrNombre, CrCalificacion. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: CrCalificacion, CrNombre, Oid.
- **CalificacionServicio_new**: Tabla del modelo en modo DirectQuery, con 6 columnas visibles: Oid, PreguOid, CalRespOid, SoliOid, Respuesta, Observacion. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: CalRespOid, Observacion, Oid, PreguOid, Respuesta, SoliOid.
- **DnCatServicio_new**: Tabla del modelo en modo DirectQuery, con 10 columnas visibles: Oid, CsNombre, NivServicioOid, CsAleatorio, UsuarioOid, TipNecesidadOid, TieneComponentes, UsuarioGlobal, Asignaciones, Estado. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: Asignaciones, CsAleatorio, CsNombre, Estado, NivServicioOid, Oid, TieneComponentes, TipNecesidadOid y 2 más.
- **DnHistorialSs_new**: Tabla del modelo en modo DirectQuery, con 19 columnas visibles: Oid, SsOid, Hssfecha, UsuarioRegOid, UsuarioAsiOid, UsuarioSolOid, EstadoOid, SsDescripcion, HssObservaciones, HssFechaCambio, DescripCambio, EsExtemporaneo, CamaOid, Inactivo, DiasDesarrollo, PorcentajeDesarrollo, FechaProbableDesarrollo, ValorRecuperado, ValorPrefactura. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: CamaOid, DescripCambio, DiasDesarrollo, EsExtemporaneo, EstadoOid, FechaProbableDesarrollo, Hssfecha, HssFechaCambio y 11 más.
- **DnNecesidad_new**: Tabla del modelo en modo DirectQuery, con 4 columnas visibles: Oid, TipNecesidadOid, NeDescripcion, TiempoRespuesta. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: NeDescripcion, Oid, TiempoRespuesta, TipNecesidadOid.
- **DnNivServicio_new**: Tabla del modelo en modo DirectQuery, con 4 columnas visibles: Oid, NsNombre, TipNecesidadOid, TiempoRespuesta. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: NsNombre, Oid, TiempoRespuesta, TipNecesidadOid.
- **DnPrioridad_new**: Tabla del modelo en modo DirectQuery, con 4 columnas visibles: Oid, PrNombre, TiempoRespuesta, Color. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: Color, Oid, PrNombre, TiempoRespuesta.
- **DnSoliServicio_new**: Tabla del modelo en modo DirectQuery, con 62 columnas visibles: Oid, ServicioOid, NecesidadOid, EstadoOid, SsDescripcion, TurnoOid, MecDeteccionOid, PrioridadOid, TipCasoOid, SsFechaC, RDeteccionOid, SsFechaFin, TipoSolicitudOid, TipNecesidadOid, UsuRegOid, UsuSoliOid, UsuAsigOid, SsNecesidadFin, OidCatServicio, EsAsignado, EsPreventivo, EsAutorizado, AmDescripcion, IdEquipo, Criticidad, HorasTrabajo, OidGenPacien, OidSolpro, Ingreso, EsAislado, TipoCama, CamaOid, Pcnpsdeve, Camaocup, OidSolicitud, Cmncitmed, OidCerAlmacen, OidDiagnostico, Hcnsolpat, FechaEvento y 22 más. Columnas calculadas: Tiempo, MES, ANO, TiempoEjec, DiferenciaTiempo. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: AmDescripcion, ANO, Camaocup, CamaOid, CamaUtilizada, Cmncitmed, Criticidad, DiasDesarrollo y 54 más.
- **DnTipNecesidad_new**: Tabla del modelo en modo DirectQuery, con 5 columnas visibles: Oid, TnDescripcion, UsuarioOid, TnTiempoRes, Activo. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: Activo, Oid, TnDescripcion, TnTiempoRes, UsuarioOid.
- **GENDEPEND**: Tabla del modelo en modo DirectQuery, con 8 columnas visibles: Oid, GDPCODIGO, GDPNOMBRE, CTNCENCOS, GDPCEDULA, GDPRESPON, GENMUNICI, OptimisticLockField. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: CTNCENCOS, GDPCEDULA, GDPCODIGO, GDPNOMBRE, GDPRESPON, GENMUNICI, Oid, OptimisticLockField.
- **GrlEstado_new**: Tabla del modelo en modo DirectQuery, con 6 columnas visibles: Oid, GeDescripcion, GeNombe, GeColor, GeColorGcCaso, GeNombreGcCaso. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: GeColor, GeColorGcCaso, GeDescripcion, GeNombe, GeNombreGcCaso, Oid.
- **usuario**: Tabla del modelo en modo DirectQuery, con 23 columnas visibles: usu_oid, sus_tipoD, usu_documento, usu_nombres, usu_apellidos, usu_usuario, usu_estado, usu_fecha, usu_tipoUsu, usu_correo, caroid, usu_funcionario, usu_DatosPersonales, TurnoCxAsig, GenUsuario, TratamientoDatos, FechaTratamiento, FecUltimaSesion, Nombres, GendependOid, ObsUsuario, Firma, tipoIngreso. Columnas calculadas: Nombres. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: caroid, FechaTratamiento, FecUltimaSesion, Firma, GendependOid, GenUsuario, Nombres, ObsUsuario y 15 más.
- **usuariosolicitante**: Tabla del modelo en modo DirectQuery, con 23 columnas visibles: usu_oid, sus_tipoD, usu_documento, usu_nombres, usu_apellidos, usu_usuario, usu_estado, usu_fecha, usu_tipoUsu, usu_correo, caroid, usu_funcionario, usu_DatosPersonales, TurnoCxAsig, GenUsuario, TratamientoDatos, FechaTratamiento, FecUltimaSesion, GendependOid, Nombres, ObsUsuario, Firma, tipoIngreso. Columnas calculadas: Nombres. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: caroid, FechaTratamiento, FecUltimaSesion, Firma, GendependOid, GenUsuario, Nombres, ObsUsuario y 15 más.

## Columnas calculadas
- **DnSoliServicio_new[ANO]**: Por confirmar. Tipo: entero. Cálculo: `YEAR(DnSoliServicio_new[SsFechaC])`. Se usa en: Por confirmar.
- **DnSoliServicio_new[DiferenciaTiempo]**: Por confirmar. Tipo: entero. Cálculo: `RELATED(DnPrioridad_new[TiempoRespuesta])-DnSoliServicio_new[Tiempo]`. Se usa en: Por confirmar.
- **DnSoliServicio_new[MES]**: Por confirmar. Tipo: entero. Cálculo: `MONTH(DnSoliServicio_new[SsFechaC])`. Se usa en: Por confirmar.
- **DnSoliServicio_new[Tiempo]**: Por confirmar. Tipo: entero. Cálculo: `DATEDIFF(DnSoliServicio_new[SsFechaC],NOW(),HOUR)`. Se usa en: Por confirmar.
- **DnSoliServicio_new[TiempoEjec]**: Por confirmar. Tipo: entero. Cálculo: `DATEDIFF(DnSoliServicio_new[FechaEjecucion],NOW(),MINUTE)`. Se usa en: Por confirmar.
- **usuario[Nombres]**: Por confirmar. Tipo: texto. Cálculo: `CONCATENATE(usuario[usu_nombres],usuario[usu_apellidos])`. Se usa en: Por confirmar.
- **usuariosolicitante[Nombres]**: Por confirmar. Tipo: texto. Cálculo: `CONCATENATE(usuariosolicitante[usu_nombres],usuariosolicitante[usu_apellidos])`. Se usa en: Por confirmar.

## Relaciones
- **DnSoliServicio_new[OidCatServicio] → DnCatServicio_new[Oid]**: Muchos a uno, DnCatServicio_new filtra a DnSoliServicio_new, activa.
- **DnSoliServicio_new[TipNecesidadOid] → DnTipNecesidad_new[Oid]**: Muchos a uno, DnTipNecesidad_new filtra a DnSoliServicio_new, activa.
- **DnSoliServicio_new[EstadoOid] → GrlEstado_new[Oid]**: Muchos a uno, GrlEstado_new filtra a DnSoliServicio_new, activa.
- **DnSoliServicio_new[ServicioOid] → GENDEPEND[Oid]**: Muchos a uno, filtro en ambos sentidos entre DnSoliServicio_new y GENDEPEND, activa.
- **DnSoliServicio_new[UsuAsigOid] → usuario[usu_oid]**: Muchos a uno, usuario filtra a DnSoliServicio_new, activa.
- **DnSoliServicio_new[NecesidadOid] → DnNecesidad_new[Oid]**: Muchos a uno, DnNecesidad_new filtra a DnSoliServicio_new, activa.
- **DnSoliServicio_new[PrioridadOid] → DnPrioridad_new[Oid]**: Muchos a uno, DnPrioridad_new filtra a DnSoliServicio_new, activa.
- **DnSoliServicio_new[UsuRegOid] → usuariosolicitante[usu_oid]**: Muchos a uno, usuariosolicitante filtra a DnSoliServicio_new, activa.
- **DnCatServicio_new[NivServicioOid] → DnNivServicio_new[Oid]**: Muchos a uno, DnNivServicio_new filtra a DnCatServicio_new, activa.
- **DnCatServicio_new[TipNecesidadOid] → DnTipNecesidad_new[Oid]**: Muchos a uno, DnTipNecesidad_new filtra a DnCatServicio_new, inactiva.
- **DnNivServicio_new[TipNecesidadOid] → DnTipNecesidad_new[Oid]**: Muchos a uno, DnTipNecesidad_new filtra a DnNivServicio_new, inactiva.
- **DnHistorialSs_new[SsOid] → DnSoliServicio_new[Oid]**: Muchos a uno, DnSoliServicio_new filtra a DnHistorialSs_new, activa.
- **CalificacionServicio_new[SoliOid] → DnSoliServicio_new[Oid]**: Muchos a uno, filtro en ambos sentidos entre CalificacionServicio_new y DnSoliServicio_new, activa.
- **CalificacionServicio_new[CalRespOid] → CalificacionRespuesta_new[Oid]**: Muchos a uno, CalificacionRespuesta_new filtra a CalificacionServicio_new, activa.
- **DnNecesidad_new[TipNecesidadOid] → DnTipNecesidad_new[Oid]**: Muchos a uno, DnTipNecesidad_new filtra a DnNecesidad_new, inactiva.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/casos_sigibiomedica.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
