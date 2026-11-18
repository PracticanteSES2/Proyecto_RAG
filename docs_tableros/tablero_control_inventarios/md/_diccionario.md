---
tablero: TABLERO CONTROL INVENTARIOS
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [GENDEPEND, IF_Accesorios, IF_Equipos, IF_HISTORIAL_EQUIPOS, IF_MarcaEquipo, IF_PropietarioEquipo, IF_TipoEquipo, USUARIO_ASIGNA, USUARIO_SISTEMAS, USUARIOS]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO CONTROL INVENTARIOS: qué es cada tabla, medida y columna clave del modelo «Tablero control inventarios», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **GENDEPEND**: Tabla del modelo en modo Import, con 8 columnas visibles: OID, GDPCODIGO, GDPNOMBRE, CTNCENCOS, GDPCEDULA, GDPRESPON, GENMUNICI, OptimisticLockField. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: CTNCENCOS, GDPCEDULA, GDPCODIGO, GDPNOMBRE, GDPRESPON, GENMUNICI, OID, OptimisticLockField.
- **IF_Accesorios**: Tabla del modelo en modo Import, con 23 columnas visibles: OID, ubicacion, servicio, arearesponsable, OidMarca, OidTipoEquipo, Accesorio, Serial, FechaRegistro, OidUsuario, OidusuRespo, OidEquipo, Estado, Modelo, Bodega, serial_acc, serialok, OidPropietario, En_Bodega_ACC, Estado_OK_ACC, Nombre_ENC_Sis, Apellido_ENC_Sis, NomCompleto_Sis. Columnas calculadas: En_Bodega_ACC, Estado_OK_ACC, NomCompleto_Sis. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Accesorio, Apellido_ENC_Sis, arearesponsable, Bodega, En_Bodega_ACC, Estado, Estado_OK_ACC, FechaRegistro y 15 más.
- **IF_Equipos**: Tabla del modelo en modo Import, con 21 columnas visibles: OID, ubicacion, servicio, arearesponsable, OidMarca, OidTipoEquipo, Serial, FechaRegistro, OidUsuario, OidusuRespo, OidEquipo, Estado, Modelo, Bodega, En_Bodega, Estado_OK, OidPropietario, FECHA_ULT_MANTENIMIENTO, MESES_DESDE_ULT_MANTENIMIENTO, NombreEQ, Usuario. Columnas calculadas: En_Bodega, Estado_OK, MESES_DESDE_ULT_MANTENIMIENTO. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: arearesponsable, Bodega, En_Bodega, Estado, Estado_OK, FECHA_ULT_MANTENIMIENTO, FechaRegistro, MESES_DESDE_ULT_MANTENIMIENTO y 13 más.
- **IF_HISTORIAL_EQUIPOS**: Tabla del modelo en modo Import, con 18 columnas visibles: OID, OIDIFEQUIPO, Serial, Estado, FECHA_ESTADO_INICIAL, OidUsuario, FECHA_FIN_MANTENIMIENTO, FECHA_FIN_PRESTAMO, FECHA_FIN_GARANTIA, DIAS_EN_MANTENIMIENTO, DIAS EN GARANTIA, Modelo, DIAS EN PRESTAMO, Estado_NOMBRE, FechaRegistro, FECHA_RECEPCION, USUARIO_ASIGNA, OBSERVACION. Columnas calculadas: DIAS_EN_MANTENIMIENTO, DIAS EN GARANTIA, DIAS EN PRESTAMO, Estado_NOMBRE. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: DIAS EN GARANTIA, DIAS EN PRESTAMO, DIAS_EN_MANTENIMIENTO, Estado, Estado_NOMBRE, FECHA_ESTADO_INICIAL, FECHA_FIN_GARANTIA, FECHA_FIN_MANTENIMIENTO y 10 más.
- **IF_MarcaEquipo**: Tabla del modelo en modo Import, con 7 columnas visibles: OID, Nombre, Caracteres, Activo, Tic, Biomedica, Logistica. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Activo, Biomedica, Caracteres, Logistica, Nombre, OID, Tic.
- **IF_PropietarioEquipo**: Tabla del modelo en modo Import, con 3 columnas visibles: OID, Nombre, Activo. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Activo, Nombre, OID.
- **IF_TipoEquipo**: Tabla del modelo en modo Import, con 10 columnas visibles: OID, Nombre, Activo, Accesorio, Tic, Biomedica, Logistica, Es_Accesorio, Humana, Gerencia. Columnas calculadas: Es_Accesorio. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Accesorio, Activo, Biomedica, Es_Accesorio, Gerencia, Humana, Logistica, Nombre y 2 más.
- **USUARIO_ASIGNA**: Tabla del modelo en modo Import, con 4 columnas visibles: usu_oid, Nombres, usu_apellidos, NOM_COMPLETO_ASG. Columnas calculadas: NOM_COMPLETO_ASG. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: NOM_COMPLETO_ASG, Nombres, usu_apellidos, usu_oid.
- **USUARIO_SISTEMAS**: Tabla del modelo en modo Import, con 4 columnas visibles: usu_oid, Nombres, usu_apellidos, NOM_COMPLETO_SIS. Columnas calculadas: NOM_COMPLETO_SIS. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: NOM_COMPLETO_SIS, Nombres, usu_apellidos, usu_oid.
- **USUARIOS**: Tabla del modelo en modo Import, con 4 columnas visibles: usu_oid, Nombres, usu_apellidos, NOM_COMPLETO. Columnas calculadas: NOM_COMPLETO. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: NOM_COMPLETO, Nombres, usu_apellidos, usu_oid.

## Columnas calculadas
- **IF_Accesorios[En_Bodega_ACC]**: Por confirmar. Tipo: texto. Cálculo: `IF(IF_Accesorios[Bodega]=TRUE(),"En Bodega","No Está En Bodega")`. Se usa en: Por confirmar.
- **IF_Accesorios[Estado_OK_ACC]**: Por confirmar. Tipo: texto. Cálculo: `IF(IF_Accesorios[Estado]=1,"ACTIVO",IF(IF_Accesorios[Estado]=2,"BAJA",IF(IF_Accesorios[Estado]=3,"MANTEMIENTO",IF(IF_Accesorios[Estado]=4,"PENDIENTE AUTORIZACIÓN BAJA",IF(IF_Accesorios[Estado]=5,"PRÉSTAMO",IF(IF_Accesorios[Estado]=6,"PENDIENTE BAJA",IF(IF_Accesorios[Estado]=7,"EN GARANTÍA")))))))`. Se usa en: Por confirmar.
- **IF_Accesorios[NomCompleto_Sis]**: Por confirmar. Tipo: texto. Cálculo: `CONCATENATE(IF_Accesorios[Nombre_ENC_Sis],CONCATENATE(" ",IF_Accesorios[Apellido_ENC_Sis]))`. Se usa en: Por confirmar.
- **IF_Equipos[En_Bodega]**: Por confirmar. Tipo: texto. Cálculo: `IF(IF_Equipos[Bodega]=TRUE(),"En Bodega","No Está En Bodega")`. Se usa en: Por confirmar.
- **IF_Equipos[Estado_OK]**: Por confirmar. Tipo: texto. Cálculo: `IF(IF_Equipos[Estado]=1,"ACTIVO",IF(IF_Equipos[Estado]=2,"BAJA",IF(IF_Equipos[Estado]=3,"MANTEMIENTO",IF(IF_Equipos[Estado]=4,"PENDIENTE AUTORIZACIÓN BAJA",IF(IF_Equipos[Estado]=5,"PRÉSTAMO",IF(IF_Equipos[Estado]=6,"PENDIENTE BAJA",IF(IF_Equipos[Estado]=7,"EN GARANTÍA")))))))`. Se usa en: Por confirmar.
- **IF_Equipos[MESES_DESDE_ULT_MANTENIMIENTO]**: Por confirmar. Tipo: entero. Cálculo: `DATEDIFF(IF_Equipos[FECHA_ULT_MANTENIMIENTO],TODAY(),MONTH)`. Se usa en: Por confirmar.
- **IF_HISTORIAL_EQUIPOS[DIAS EN GARANTIA]**: Por confirmar. Tipo: entero. Cálculo: `DATEDIFF(IF_HISTORIAL_EQUIPOS[FECHA_ESTADO_INICIAL],TODAY(),DAY)`. Se usa en: Por confirmar.
- **IF_HISTORIAL_EQUIPOS[DIAS EN PRESTAMO]**: Por confirmar. Tipo: entero. Cálculo: `DATEDIFF(IF_HISTORIAL_EQUIPOS[FECHA_ESTADO_INICIAL],TODAY(),DAY)`. Se usa en: Por confirmar.
- **IF_HISTORIAL_EQUIPOS[DIAS_EN_MANTENIMIENTO]**: Por confirmar. Tipo: entero. Cálculo: `DATEDIFF(IF_HISTORIAL_EQUIPOS[FECHA_ESTADO_INICIAL],TODAY(),DAY)`. Se usa en: Por confirmar.
- **IF_HISTORIAL_EQUIPOS[Estado_NOMBRE]**: Por confirmar. Tipo: texto. Cálculo: `IF(IF_HISTORIAL_EQUIPOS[Estado]=1,"ACTIVO",IF(IF_HISTORIAL_EQUIPOS[Estado]=2,"BAJA",IF(IF_HISTORIAL_EQUIPOS[Estado]=3,"MANTEMIENTO",IF(IF_HISTORIAL_EQUIPOS[Estado]=4,"PENDIENTE AUTORIZACIÓN BAJA",IF(IF_HISTORIAL_EQUIPOS[Estado]=5,"PRÉSTAMO",IF(IF_HISTORIAL_EQUIPOS[Estado]=6,"PENDIENTE BAJA",IF(IF_HISTORIAL_EQUIPOS[Estado]=7,"EN GARANTÍA")))))))`. Se usa en: Por confirmar.
- **IF_TipoEquipo[Es_Accesorio]**: Por confirmar. Tipo: texto. Cálculo: `IF(IF_TipoEquipo[Accesorio]=1,"ACCESORIO",IF(IF_TipoEquipo[Accesorio]=2,"SOFTWARE",IF(IF_TipoEquipo[Accesorio]=0,"EQUIPO")))`. Se usa en: Por confirmar.
- **USUARIO_ASIGNA[NOM_COMPLETO_ASG]**: Por confirmar. Tipo: texto. Cálculo: `CONCATENATE(USUARIO_ASIGNA[Nombres],CONCATENATE(" ",USUARIO_ASIGNA[usu_apellidos]))`. Se usa en: Por confirmar.
- **USUARIO_SISTEMAS[NOM_COMPLETO_SIS]**: Por confirmar. Tipo: texto. Cálculo: `CONCATENATE(USUARIO_SISTEMAS[Nombres],CONCATENATE(" ",USUARIO_SISTEMAS[usu_apellidos]))`. Se usa en: Por confirmar.
- **USUARIOS[NOM_COMPLETO]**: Por confirmar. Tipo: texto. Cálculo: `CONCATENATE(USUARIOS[Nombres],CONCATENATE(" ",USUARIOS[usu_apellidos]))`. Se usa en: Por confirmar.

## Relaciones
- **IF_Equipos[OidMarca] → IF_MarcaEquipo[Oid]**: Muchos a uno, IF_MarcaEquipo filtra a IF_Equipos, activa.
- **IF_Equipos[OidTipoEquipo] → IF_TipoEquipo[Oid]**: Muchos a uno, IF_TipoEquipo filtra a IF_Equipos, activa.
- **IF_Equipos[OidusuRespo] → USUARIOS[usu_oid]**: Muchos a uno, USUARIOS filtra a IF_Equipos, activa.
- **IF_Equipos[OidPropietario] → IF_PropietarioEquipo[Oid]**: Muchos a uno, IF_PropietarioEquipo filtra a IF_Equipos, activa.
- **IF_Equipos[servicio] → GENDEPEND[Oid]**: Muchos a uno, GENDEPEND filtra a IF_Equipos, activa.
- **IF_Equipos[Serial] → IF_Accesorios[serial_acc]**: Muchos a muchos, filtro en ambos sentidos entre IF_Equipos y IF_Accesorios, activa.
- **IF_Accesorios[OidMarca] → IF_MarcaEquipo[Oid]**: Muchos a uno, IF_MarcaEquipo filtra a IF_Accesorios, activa.
- **IF_Accesorios[OidTipoEquipo] → IF_TipoEquipo[Oid]**: Muchos a uno, IF_TipoEquipo filtra a IF_Accesorios, activa.
- **IF_Accesorios[OidusuRespo] → USUARIOS[usu_oid]**: Muchos a uno, USUARIOS filtra a IF_Accesorios, activa.
- **IF_Accesorios[OidPropietario] → IF_PropietarioEquipo[Oid]**: Muchos a uno, IF_PropietarioEquipo filtra a IF_Accesorios, activa.
- **IF_Accesorios[servicio] → GENDEPEND[Oid]**: Muchos a uno, GENDEPEND filtra a IF_Accesorios, activa.
- **IF_Accesorios[OidEquipo] → IF_HISTORIAL_EQUIPOS[OIDIFEQUIPO]**: Muchos a muchos, filtro en ambos sentidos entre IF_Accesorios y IF_HISTORIAL_EQUIPOS, inactiva.
- **IF_HISTORIAL_EQUIPOS[OIDIFEQUIPO] → IF_Equipos[Oid]**: Muchos a uno, filtro en ambos sentidos entre IF_HISTORIAL_EQUIPOS y IF_Equipos, activa.
- **IF_HISTORIAL_EQUIPOS[OIDUSUARIO] → USUARIO_SISTEMAS[usu_oid]**: Muchos a uno, USUARIO_SISTEMAS filtra a IF_HISTORIAL_EQUIPOS, activa.
- **IF_HISTORIAL_EQUIPOS[USUARIO_ASIGNA] → USUARIO_ASIGNA[usu_oid]**: Muchos a uno, USUARIO_ASIGNA filtra a IF_HISTORIAL_EQUIPOS, activa.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_control_inventarios.
