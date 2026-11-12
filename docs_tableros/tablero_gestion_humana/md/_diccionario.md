---
tablero: TABLERO GESTION HUMANA
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [CARGOS, CERTIFICADOS, COLABORADORES, CONTROL DOCUMENTOS, DATOS PERSONALES, ESQUEMAS VACUNACION, HIJOS, POLIZAS, SERVICIOS]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO GESTION HUMANA: qué es cada tabla, medida y columna clave del modelo «TABLERO GESTION HUMANA», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **CARGOS**: Tabla del modelo en modo Import, con 5 columnas visibles: caroid, carnombre, usu_oid, Nombre_OK, Activo. Columnas calculadas: Nombre_OK. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Activo, carnombre, caroid, Nombre_OK, usu_oid.
- **CERTIFICADOS**: Tabla del modelo en modo Import, con 17 columnas visibles: Oid, OidOtroEstudio, OidUsuario, Fecha, Participacion, Lugar, OidDetalleControlHL, Observacion, Horas, EsBecado, EsReconocimiento, nombre, VECES, NOMBRE_MAYUSC, VIGENCIA, VENCIDAS, Color_Vigencia. Columnas calculadas: NOMBRE_MAYUSC, VENCIDAS, Color_Vigencia. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Color_Vigencia, EsBecado, EsReconocimiento, Fecha, Horas, Lugar, nombre, NOMBRE_MAYUSC y 9 más.
- **COLABORADORES**: Tabla del modelo en modo Import, con 24 columnas visibles: usu_oid, sus_tipoD, usu_documento, usu_nombres, usu_apellidos, usu_estado, usu_tipoUsu, caroid, GenUsuario, GendependOid, Estadocivil, profesion, gdpnombre, Cantidad_Hijos, NOMBRE_COMPLETO, TIENE_HIJOS, EDAD, RANGO_EDAD, usu_fecha, FECHA_INGRESO, FECHANACIMIENTO, DIA_CUMPLEAÑOS, FECHA CUMPLEAÑOS, usu_estado2. Columnas calculadas: NOMBRE_COMPLETO, TIENE_HIJOS, EDAD, RANGO_EDAD, DIA_CUMPLEAÑOS. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Cantidad_Hijos, caroid, DIA_CUMPLEAÑOS, EDAD, Estadocivil, FECHA CUMPLEAÑOS, FECHA_INGRESO, FECHANACIMIENTO y 16 más.
- **CONTROL DOCUMENTOS**: Tabla del modelo en modo Import, con 12 columnas visibles: Oid, OidUsuDocu, OidUsuElaboro, OidUsuReviso, OidUsuJefe, FechaRegistro, TIPDOCUMENTO, FOLIOINICIAL, FOLIOFINAL, NOMBRE_ELABORO, APELLIDOS_ELABORO, NOM_COMP_ELABORO. Columnas calculadas: NOM_COMP_ELABORO. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: APELLIDOS_ELABORO, FechaRegistro, FOLIOFINAL, FOLIOINICIAL, NOM_COMP_ELABORO, NOMBRE_ELABORO, Oid, OidUsuDocu y 4 más.
- **DATOS PERSONALES**: Tabla del modelo en modo Import, con 60 columnas visibles: Oid, usuario, Direccion, TelefonoFijo, Celular, TelefonoEmergencia, Email, FECHANACIMIENTO, Barrio, FecExpDocumento, Estado, Anio, FechaActualizacion, Estadocivil, GrpSanguineo, Codigo, Genero, TipoContrato, HvSES, HvPersonal, PruebaPsico, EvaTeoricoPrac, Entrevista, ExamenMedico, CertificadoInduccion, CedulaActualizada, PasadoJudicial, LibretaMilitar, CertificadoLaboral, ObservacionCertificado, DipBachiller, ActaBachiller, Resolucion, Tarjeta, Anec, Anticuerpos, Observacion, Sarlaft, VerificacionRethus, LugarNacimiento y 20 más. Columnas calculadas: GENEROS. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: ActaBachiller, Anec, Anio, Anticuerpos, Barrio, CedulaActualizada, Celular, CertificadoInduccion y 52 más.
- **ESQUEMAS VACUNACION**: Tabla del modelo en modo Import, con 15 columnas visibles: Oid, OidUsuario, OidVacunacion, OidDetalleControlHL, VECES, Nom_vacuna, NOMBREVACUNA, OIDUSU, FECHA_VACUNA, TIPODOCUMENTO, FOLIOINICIAL, FOLIOFINAL, FECHADOCUMENTO, FECHAREGISTRODOCUMENTO, NOMBREDOCUMENTO. Columnas calculadas: Nom_vacuna. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: FECHA_VACUNA, FECHADOCUMENTO, FECHAREGISTRODOCUMENTO, FOLIOFINAL, FOLIOINICIAL, Nom_vacuna, NOMBREDOCUMENTO, NOMBREVACUNA y 7 más.
- **HIJOS**: Tabla del modelo en modo Import, con 12 columnas visibles: DatosPersonales, PrimerNombre, SegundoNombre, PrimerApellido, SegundoApellido, FECHANACIMIENTO, Documento, Genero, NOMBRE_HIJO, EDAD_HIJO, RANGO_EDAD_HIJOS, Oid. Columnas calculadas: NOMBRE_HIJO, EDAD_HIJO, RANGO_EDAD_HIJOS. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: DatosPersonales, Documento, EDAD_HIJO, FECHANACIMIENTO, Genero, NOMBRE_HIJO, Oid, PrimerApellido y 4 más.
- **POLIZAS**: Tabla del modelo en modo Import, con 11 columnas visibles: Oid, OidUsuario, OidEmpresaPoliza, FechaInicio, FechaFin, Observacion, OidDetalleControlHL, POLIZAS, VENCIMIENTO_POLIZA, VENCIMIENTOS_POL, GDENOMBRE. Columnas calculadas: VENCIMIENTO_POLIZA, VENCIMIENTOS_POL. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: FechaFin, FechaInicio, GDENOMBRE, Observacion, Oid, OidDetalleControlHL, OidEmpresaPoliza, OidUsuario y 3 más.
- **SERVICIOS**: Tabla del modelo en modo Import, con 8 columnas visibles: Oid, GDPCODIGO, gdpnombre, CTNCENCOS, GDPCEDULA, GDPRESPON, GENMUNICI, OptimisticLockField. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: CTNCENCOS, GDPCEDULA, GDPCODIGO, gdpnombre, GDPRESPON, GENMUNICI, Oid, OptimisticLockField.

## Columnas calculadas
- **CARGOS[Nombre_OK]**: Por confirmar. Tipo: texto. Cálculo: `UPPER(CARGOS[carnombre])`. Se usa en: Por confirmar.
- **CERTIFICADOS[Color_Vigencia]**: Por confirmar. Tipo: texto. Cálculo: `VAR estado = IF( ISBLANK(CERTIFICADOS[Vigencia]), "Vigente", IF( CERTIFICADOS[Vigencia] < TODAY(), "Vencido", IF( CERTIFICADOS[Vigencia] < TODAY() + 90, "Próximo", "Vigente" ) ) ) RETURN SWITCH( estado, "Vencido", "#F1707A", "Próximo", "#FFD966", BLANK() )`. Se usa en: Por confirmar.
- **CERTIFICADOS[NOMBRE_MAYUSC]**: Por confirmar. Tipo: texto. Cálculo: `UPPER(CERTIFICADOS[nombre])`. Se usa en: Por confirmar.
- **CERTIFICADOS[VENCIDAS]**: Por confirmar. Tipo: texto. Cálculo: `IF(NOT(ISBLANK(CERTIFICADOS[VIGENCIA])) && TODAY()>CERTIFICADOS[VIGENCIA],"VENCIDO","NO VENCIDO")`. Se usa en: Por confirmar.
- **COLABORADORES[DIA_CUMPLEAÑOS]**: Por confirmar. Tipo: entero. Cálculo: `DAY(COLABORADORES[FECHANACIMIENTO])`. Se usa en: Por confirmar.
- **COLABORADORES[EDAD]**: Por confirmar. Tipo: entero. Cálculo: `IF(NOT(ISBLANK(COLABORADORES[FECHANACIMIENTO])),INT(YEARFRAC(COLABORADORES[FECHANACIMIENTO],TODAY())),0)`. Se usa en: Por confirmar.
- **COLABORADORES[NOMBRE_COMPLETO]**: Por confirmar. Tipo: texto. Cálculo: `UPPER(CONCATENATE(COLABORADORES[usu_nombres],CONCATENATE(" ",COLABORADORES[usu_apellidos])))`. Se usa en: Por confirmar.
- **COLABORADORES[RANGO_EDAD]**: Por confirmar. Tipo: texto. Cálculo: `IF(COLABORADORES[EDAD]>=18 && COLABORADORES[EDAD]<=25,"DE 18 A 25 AÑOS", IF(COLABORADORES[EDAD]>=26 && COLABORADORES[EDAD]<=30,"DE 26 A 30 AÑOS", IF(COLABORADORES[EDAD]>=31 && COLABORADORES[EDAD]<=35,"DE 31 A 35 AÑOS",IF(COLABORADORES[EDAD]>=36 && COLABORADORES[EDAD]<=39,"DE 36 A 39 AÑOS",IF(COLABORADORES[EDAD]>=41 && COLABORADORES[EDAD]<=50,"DE 40 A 50 AÑOS",IF(COLABORADORES[EDAD]>50,"MAYORES DE 50 AÑOS"))))))`. Se usa en: Por confirmar.
- **COLABORADORES[TIENE_HIJOS]**: Por confirmar. Tipo: entero. Cálculo: `IF(COLABORADORES[Cantidad_Hijos]>0,1,0)`. Se usa en: Por confirmar.
- **CONTROL DOCUMENTOS[NOM_COMP_ELABORO]**: Por confirmar. Tipo: texto. Cálculo: `UPPER(CONCATENATE('CONTROL DOCUMENTOS'[NOMBRE_ELABORO],CONCATENATE(" ", 'CONTROL DOCUMENTOS'[APELLIDOS_ELABORO])))`. Se usa en: Por confirmar.
- **DATOS PERSONALES[GENEROS]**: Por confirmar. Tipo: texto. Cálculo: `IF('DATOS PERSONALES'[Genero]=1,"HOMBRE",IF('DATOS PERSONALES'[Genero]=2,"MUJER"))`. Se usa en: Por confirmar.
- **ESQUEMAS VACUNACION[Nom_vacuna]**: Por confirmar. Tipo: texto. Cálculo: `UPPER('ESQUEMAS VACUNACION'[NombreVacuna])`. Se usa en: Por confirmar.
- **HIJOS[EDAD_HIJO]**: Por confirmar. Tipo: entero. Cálculo: `INT(YEARFRAC(HIJOS[fechanacimiento],TODAY()))`. Se usa en: Por confirmar.
- **HIJOS[NOMBRE_HIJO]**: Por confirmar. Tipo: texto. Cálculo: `UPPER(CONCATENATE(HIJOS[PrimerNombre],CONCATENATE(" ",CONCATENATE(HIJOS[SegundoNombre],CONCATENATE(" ",CONCATENATE(HIJOS[PrimerApellido],CONCATENATE(" ",HIJOS[SegundoApellido])))))))`. Se usa en: Por confirmar.
- **HIJOS[RANGO_EDAD_HIJOS]**: Por confirmar. Tipo: texto. Cálculo: `IF(HIJOS[EDAD_HIJO]>=0 && HIJOS[EDAD_HIJO]<=5,"0 A 5 AÑOS",IF(HIJOS[EDAD_HIJO]>=6 && HIJOS[EDAD_HIJO]<=10,"6 A 10 AÑOS",IF(HIJOS[EDAD_HIJO]>=11 && HIJOS[EDAD_HIJO]<=14,"11 A 14 AÑOS",IF(HIJOS[EDAD_HIJO]>=15 && HIJOS[EDAD_HIJO]<=17,"15 A 17 AÑOS",IF(HIJOS[EDAD_HIJO]>=18,"MAYORES DE 18 AÑOS")))))`. Se usa en: Por confirmar.
- **POLIZAS[VENCIMIENTO_POLIZA]**: Por confirmar. Tipo: entero. Cálculo: `IF(POLIZAS[FechaFin]<TODAY(),1,IF(DATEDIFF(TODAY(),POLIZAS[FechaFin],MONTH)<2,2,0))`. Se usa en: Por confirmar.
- **POLIZAS[VENCIMIENTOS_POL]**: Por confirmar. Tipo: texto. Cálculo: `IF(POLIZAS[VENCIMIENTO_POLIZA]=0,"VIGENTE",IF(POLIZAS[VENCIMIENTO_POLIZA]=1,"VENCIDA",IF(POLIZAS[VENCIMIENTO_POLIZA]=2,"VENCE EN 2 MESES O MENOS")))`. Se usa en: Por confirmar.

## Relaciones
- **COLABORADORES[usu_oid] → DATOS PERSONALES[usuario]**: Uno a uno, filtro en ambos sentidos entre COLABORADORES y DATOS PERSONALES, activa.
- **COLABORADORES[caroid] → CARGOS[caroid]**: Muchos a uno, filtro en ambos sentidos entre COLABORADORES y CARGOS, activa.
- **COLABORADORES[GendependOid] → SERVICIOS[OID]**: Muchos a uno, filtro en ambos sentidos entre COLABORADORES y SERVICIOS, activa.
- **COLABORADORES[usu_oid] → POLIZAS[OidUsuario]**: Uno a uno, filtro en ambos sentidos entre COLABORADORES y POLIZAS, activa.
- **HIJOS[DatosPersonales] → DATOS PERSONALES[OID]**: Muchos a uno, DATOS PERSONALES filtra a HIJOS, activa.
- **HIJOS[Oid] → SERVICIOS[OID]**: Uno a uno, filtro en ambos sentidos entre HIJOS y SERVICIOS, inactiva.
- **CERTIFICADOS[OidUsuario] → COLABORADORES[usu_oid]**: Muchos a uno, filtro en ambos sentidos entre CERTIFICADOS y COLABORADORES, activa.
- **CONTROL DOCUMENTOS[OidUsuDocu] → COLABORADORES[usu_oid]**: Muchos a uno, COLABORADORES filtra a CONTROL DOCUMENTOS, activa.
- **ESQUEMAS VACUNACION[OidUsuario] → COLABORADORES[usu_oid]**: Muchos a uno, COLABORADORES filtra a ESQUEMAS VACUNACION, activa.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_gestion_humana.
