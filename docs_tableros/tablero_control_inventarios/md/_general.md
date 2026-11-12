---
tablero: TABLERO CONTROL INVENTARIOS
pagina: GENERAL
nombre_funcional: Inventario de equipos, accesorios y software: ubicación, mantenimiento, garantía y préstamo (por confirmar)
bloque: General
tablas: [GENDEPEND, IF_Equipos, IF_MarcaEquipo, IF_TipoEquipo, USUARIOS, IF_PropietarioEquipo, IF_Accesorios, IF_HISTORIAL_EQUIPOS, USUARIO_SISTEMAS, USUARIO_ASIGNA]
actualizado: 2026-11-12
version: 1
---

# GENERAL

## Propósito
Por sus páginas y tablas, controla el inventario de equipos, accesorios y software: ubicación, mantenimientos, garantías, préstamos e historial. Interpretación por confirmar con el área dueña.

El informe TABLERO CONTROL INVENTARIOS del área de trabajo Gestion Clinica usa el modelo semántico «Tablero control inventarios» y tiene 15 páginas en Power BI: GENERAL, EQUIPOS, EQUIPOS POR UBICACION, ACCESORIOS, ACCESORIOS POR UBICACION, SOFTWARE, SOFTWARE POR UBICACION, MANTENIMIENTO EQUIPOS, MANTENIMIENTO ACCESORIOS, GARANTIA EQUIPOS, GARANTIA ACCESORIOS, PRESTAMO EQUIPOS, PRESTAMO ACCESORIOS, MANTENIMIENTOS A PROGRAMAR, HISTORIAL. El modelo tiene 10 tablas, 0 medidas, 14 columnas calculadas y 15 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **GENDEPEND**: Tabla del modelo en modo Import, con 8 columnas visibles: OID, GDPCODIGO, GDPNOMBRE, CTNCENCOS, GDPCEDULA, GDPRESPON, GENMUNICI, OptimisticLockField. Qué representa cada fila: por confirmar.
- **IF_Equipos**: Tabla del modelo en modo Import, con 21 columnas visibles: OID, ubicacion, servicio, arearesponsable, OidMarca, OidTipoEquipo, Serial, FechaRegistro, OidUsuario, OidusuRespo, OidEquipo, Estado, Modelo, Bodega, En_Bodega, Estado_OK, OidPropietario, FECHA_ULT_MANTENIMIENTO, MESES_DESDE_ULT_MANTENIMIENTO, NombreEQ, Usuario. Columnas calculadas: En_Bodega, Estado_OK, MESES_DESDE_ULT_MANTENIMIENTO. Qué representa cada fila: por confirmar.
- **IF_MarcaEquipo**: Tabla del modelo en modo Import, con 7 columnas visibles: OID, Nombre, Caracteres, Activo, Tic, Biomedica, Logistica. Qué representa cada fila: por confirmar.
- **IF_TipoEquipo**: Tabla del modelo en modo Import, con 10 columnas visibles: OID, Nombre, Activo, Accesorio, Tic, Biomedica, Logistica, Es_Accesorio, Humana, Gerencia. Columnas calculadas: Es_Accesorio. Qué representa cada fila: por confirmar.
- **USUARIOS**: Tabla del modelo en modo Import, con 4 columnas visibles: usu_oid, Nombres, usu_apellidos, NOM_COMPLETO. Columnas calculadas: NOM_COMPLETO. Qué representa cada fila: por confirmar.
- **IF_PropietarioEquipo**: Tabla del modelo en modo Import, con 3 columnas visibles: OID, Nombre, Activo. Qué representa cada fila: por confirmar.
- **IF_Accesorios**: Tabla del modelo en modo Import, con 23 columnas visibles: OID, ubicacion, servicio, arearesponsable, OidMarca, OidTipoEquipo, Accesorio, Serial, FechaRegistro, OidUsuario, OidusuRespo, OidEquipo, Estado, Modelo, Bodega, serial_acc, serialok, OidPropietario, En_Bodega_ACC, Estado_OK_ACC, Nombre_ENC_Sis, Apellido_ENC_Sis, NomCompleto_Sis. Columnas calculadas: En_Bodega_ACC, Estado_OK_ACC, NomCompleto_Sis. Qué representa cada fila: por confirmar.
- **IF_HISTORIAL_EQUIPOS**: Tabla del modelo en modo Import, con 18 columnas visibles: OID, OIDIFEQUIPO, Serial, Estado, FECHA_ESTADO_INICIAL, OidUsuario, FECHA_FIN_MANTENIMIENTO, FECHA_FIN_PRESTAMO, FECHA_FIN_GARANTIA, DIAS_EN_MANTENIMIENTO, DIAS EN GARANTIA, Modelo, DIAS EN PRESTAMO, Estado_NOMBRE, FechaRegistro, FECHA_RECEPCION, USUARIO_ASIGNA, OBSERVACION. Columnas calculadas: DIAS_EN_MANTENIMIENTO, DIAS EN GARANTIA, DIAS EN PRESTAMO, Estado_NOMBRE. Qué representa cada fila: por confirmar.
- **USUARIO_SISTEMAS**: Tabla del modelo en modo Import, con 4 columnas visibles: usu_oid, Nombres, usu_apellidos, NOM_COMPLETO_SIS. Columnas calculadas: NOM_COMPLETO_SIS. Qué representa cada fila: por confirmar.
- **USUARIO_ASIGNA**: Tabla del modelo en modo Import, con 4 columnas visibles: usu_oid, Nombres, usu_apellidos, NOM_COMPLETO_ASG. Columnas calculadas: NOM_COMPLETO_ASG. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 10 tablas hay 10 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Por confirmar qué columnas agrega cada página.
- **Datos personales**: Por su nombre, estas columnas pueden identificar personas: GENDEPEND[GDPCEDULA], IF_Equipos[Usuario], IF_MarcaEquipo[Nombre], IF_TipoEquipo[Nombre], USUARIOS[Nombres], USUARIOS[usu_apellidos], IF_PropietarioEquipo[Nombre], IF_Accesorios[Nombre_ENC_Sis], IF_Accesorios[Apellido_ENC_Sis], IF_Accesorios[NomCompleto_Sis], IF_HISTORIAL_EQUIPOS[Estado_NOMBRE], USUARIO_SISTEMAS[Nombres], USUARIO_SISTEMAS[usu_apellidos], USUARIO_ASIGNA[Nombres], USUARIO_ASIGNA[usu_apellidos]. Sus valores no se documentan ni se deben mostrar.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
