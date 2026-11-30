---
tablero: TABLERO CONTROL INVENTARIOS
pagina: GENERAL
nombre_funcional: Panel de administración de activos tecnológicos
bloque: General
tablas: [GENDEPEND, IF_Equipos, IF_MarcaEquipo, IF_TipoEquipo, USUARIOS, IF_PropietarioEquipo, IF_Accesorios, IF_HISTORIAL_EQUIPOS, USUARIO_SISTEMAS, USUARIO_ASIGNA]
actualizado: 2026-11-30
version: 3
---

# GENERAL

## Propósito
Panel de administración de activos tecnológicos: controla el inventario de equipos, accesorios y software de la institución, del que depende buena parte de la operación asistencial. Sigue su ubicación, los equipos y accesorios en mantenimiento, en garantía y en préstamo, los mantenimientos por programar y el historial de cambios de estado.

El informe TABLERO CONTROL INVENTARIOS del área de trabajo Gestion Clinica usa el modelo semántico «Tablero control inventarios» y tiene 15 páginas en Power BI: GENERAL, EQUIPOS, EQUIPOS POR UBICACION, ACCESORIOS, ACCESORIOS POR UBICACION, SOFTWARE, SOFTWARE POR UBICACION, MANTENIMIENTO EQUIPOS, MANTENIMIENTO ACCESORIOS, GARANTIA EQUIPOS, GARANTIA ACCESORIOS, PRESTAMO EQUIPOS, PRESTAMO ACCESORIOS, MANTENIMIENTOS A PROGRAMAR, HISTORIAL. El modelo tiene 10 tablas, 0 medidas, 14 columnas calculadas y 15 relaciones. Los visuales y filtros de cada página constan en el PBIP local (tableros/Tablero control inventarios). Solo GENERAL es visible; las demás páginas están ocultas y se navegan con botones.

## Fuentes de datos
- **GENDEPEND**: Tabla del modelo en modo Import, con 8 columnas visibles: OID, GDPCODIGO, GDPNOMBRE, CTNCENCOS, GDPCEDULA, GDPRESPON, GENMUNICI, OptimisticLockField. Una fila por dependencia de la institución (consulta `select * from dgempres10.dbo.gendepend`, según el Word); GDPNOMBRE es la UBICACIÓN de los visuales.
- **IF_Equipos**: Tabla del modelo en modo Import, con 21 columnas visibles: OID, ubicacion, servicio, arearesponsable, OidMarca, OidTipoEquipo, Serial, FechaRegistro, OidUsuario, OidusuRespo, OidEquipo, Estado, Modelo, Bodega, En_Bodega, Estado_OK, OidPropietario, FECHA_ULT_MANTENIMIENTO, MESES_DESDE_ULT_MANTENIMIENTO, NombreEQ, Usuario. Columnas calculadas: En_Bodega, Estado_OK, MESES_DESDE_ULT_MANTENIMIENTO. Equipos tecnológicos del inventario (consulta a planillausuario.dbo.IF_equipos, según el Word; la fecha de mantenimiento 1900-01-01 se carga vacía).
- **IF_MarcaEquipo**: Tabla del modelo en modo Import, con 7 columnas visibles: OID, Nombre, Caracteres, Activo, Tic, Biomedica, Logistica. Catálogo de marcas (consulta `select * from planillausuario.dbo.IF_MarcaEquipo`, según el Word).
- **IF_TipoEquipo**: Tabla del modelo en modo Import, con 10 columnas visibles: OID, Nombre, Activo, Accesorio, Tic, Biomedica, Logistica, Es_Accesorio, Humana, Gerencia. Columnas calculadas: Es_Accesorio. Catálogo de tipos de equipo (consulta `select * from planillausuario.dbo.IF_TipoEquipo`, según el Word); Accesorio separa equipo (0), accesorio (1) y software (2).
- **USUARIOS**: Tabla del modelo en modo Import, con 4 columnas visibles: usu_oid, Nombres, usu_apellidos, NOM_COMPLETO. Columnas calculadas: NOM_COMPLETO. Usuarios (consulta a planillausuario.dbo.usuario, según el Word); da el RESPONSABLE de cada equipo, accesorio o software.
- **IF_PropietarioEquipo**: Tabla del modelo en modo Import, con 3 columnas visibles: OID, Nombre, Activo. Catálogo de propietarios de los elementos del inventario (se relaciona con IF_Equipos[OidPropietario] e IF_Accesorios[OIDPROPIETARIO]); el Word no trae su consulta.
- **IF_Accesorios**: Tabla del modelo en modo Import, con 23 columnas visibles: OID, ubicacion, servicio, arearesponsable, OidMarca, OidTipoEquipo, Accesorio, Serial, FechaRegistro, OidUsuario, OidusuRespo, OidEquipo, Estado, Modelo, Bodega, serial_acc, serialok, OidPropietario, En_Bodega_ACC, Estado_OK_ACC, Nombre_ENC_Sis, Apellido_ENC_Sis, NomCompleto_Sis. Columnas calculadas: En_Bodega_ACC, Estado_OK_ACC, NomCompleto_Sis. Accesorios y software del inventario (consulta a planillausuario.dbo.IF_equipos unida consigo misma para el serial del equipo asociado y con planillausuario.dbo.Usuario para el encargado de sistemas, según el Word).
- **IF_HISTORIAL_EQUIPOS**: Tabla del modelo en modo Import, con 18 columnas visibles: OID, OIDIFEQUIPO, Serial, Estado, FECHA_ESTADO_INICIAL, OidUsuario, FECHA_FIN_MANTENIMIENTO, FECHA_FIN_PRESTAMO, FECHA_FIN_GARANTIA, DIAS_EN_MANTENIMIENTO, DIAS EN GARANTIA, Modelo, DIAS EN PRESTAMO, Estado_NOMBRE, FechaRegistro, FECHA_RECEPCION, USUARIO_ASIGNA, OBSERVACION. Columnas calculadas: DIAS_EN_MANTENIMIENTO, DIAS EN GARANTIA, DIAS EN PRESTAMO, Estado_NOMBRE. Una fila por cambio de estado de un equipo, accesorio o software (consulta a planillausuario.dbo.if_historialequipos, según el Word), con la fecha de fin de mantenimiento, préstamo o garantía tomada del registro siguiente del mismo equipo.
- **USUARIO_SISTEMAS**: Tabla del modelo en modo Import, con 4 columnas visibles: usu_oid, Nombres, usu_apellidos, NOM_COMPLETO_SIS. Columnas calculadas: NOM_COMPLETO_SIS. Usuarios (consulta a planillausuario.dbo.usuario, según el Word); da el RESPONSABLE SISTEMAS o USUARIO REGISTRA del historial.
- **USUARIO_ASIGNA**: Tabla del modelo en modo Import, con 4 columnas visibles: usu_oid, Nombres, usu_apellidos, NOM_COMPLETO_ASG. Columnas calculadas: NOM_COMPLETO_ASG. Usuarios (consulta a planillausuario.dbo.usuario, según el Word); da el USUARIO QUE ASIGNA del historial.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 10 tablas hay 10 en modo Import. Según el PBIP, todas cargan con consulta SQL a la base DWSES; las consultas del Word leen planillausuario.dbo (inventario, historial y usuarios) y dgempres10.dbo.gendepend (dependencias).

## Definiciones
- **Estados del inventario**: Estado de equipos, accesorios e historial: 1 ACTIVO, 2 BAJA, 3 MANTENIMIENTO, 4 PENDIENTE AUTORIZACIÓN BAJA, 5 PRÉSTAMO, 6 PENDIENTE BAJA, 7 EN GARANTÍA (columnas Estado_OK, Estado_OK_ACC y Estado_NOMBRE). Las páginas de inventario excluyen BAJA.
- **Equipo, accesorio o software**: IF_TipoEquipo[Accesorio] vale 0 para equipo, 1 para accesorio y 2 para software (IF_TipoEquipo[Es_Accesorio]). Los equipos se cuentan en IF_Equipos y los accesorios y el software en IF_Accesorios.
- **Días en el estado**: DIAS_EN_MANTENIMIENTO, DIAS EN GARANTIA y DIAS EN PRESTAMO son días desde IF_HISTORIAL_EQUIPOS[FECHA_ESTADO_INICIAL] hasta hoy.
- **Estado vigente**: Un mantenimiento, préstamo o garantía sigue vigente cuando su FECHA_FIN es 1900-01-01: la consulta deja ese valor cuando el estado no tiene un registro posterior del mismo equipo.
- **Meses desde el último mantenimiento**: IF_Equipos[MESES_DESDE_ULT_MANTENIMIENTO] son meses desde FECHA_ULT_MANTENIMIENTO hasta hoy; MANTENIMIENTOS A PROGRAMAR lista los de 6 meses o más.

## Observaciones
- **PBIP**: El PBIP local (tableros/Tablero control inventarios) da los visuales, filtros, segmentadores, semáforos y la navegación de las 15 páginas.
- **Sin medidas**: El modelo no define medidas: los indicadores son agregaciones hechas en los visuales (DISTINCTCOUNT o COUNT de oid y OIDIFEQUIPO), documentadas en cada página.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: GENDEPEND[GDPCEDULA]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Documentación del propietario**: Los Word «Documentacion Tablero Control Inventarios» (Inicio, Equipos, Accesorios, Software, Mantenimiento, Garantias, Prestamos, Historial Equipos) dan el propósito de cada página, las consultas SQL y la descripción de los visuales. El de Préstamos tiene encabezados cruzados con Garantías (ver PRESTAMO EQUIPOS).
- **Área responsable**: Casi todas las páginas filtran IF_Equipos[arearesponsable] = 2 o IF_Accesorios[arearesponsable] = 2. Qué área es el código 2: por confirmar con el propietario.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-30 · v3**: Propósito, origen de las tablas, definiciones y observaciones completados (fuente: Word «1 Documentacion Tablero Control Inventarios - Inicio.docx» y demás Word del tablero / PBIP «Tablero control inventarios»).
