---
tablero: TABLERO CONTROL INVENTARIOS
pagina: HISTORIAL
nombre_funcional: Panel de historial y trazabilidad de equipos tecnológicos
bloque: Histórico
tablas: [GENDEPEND, IF_Equipos, IF_HISTORIAL_EQUIPOS, IF_PropietarioEquipo, IF_TipoEquipo, USUARIOS, USUARIO_SISTEMAS]
actualizado: 2026-11-30
version: 2
id_pagina: 694467e67cda19b83132
---

# HISTORIAL

## Propósito
Panel de historial y trazabilidad de equipos tecnológicos: registra y consulta los cambios de estado que han tenido los activos a lo largo de su ciclo de vida en la institución. Página oculta en el informe; se llega desde GENERAL.

## Fuentes de datos
- **GENDEPEND**: Dependencias de la institución (consulta `select * from dgempres10.dbo.gendepend`, según el Word); GDPNOMBRE es la UBICACIÓN de los visuales. Tabla en Import con consulta SQL a la base DWSES.
- **IF_Equipos**: Equipos tecnológicos del inventario (consulta a planillausuario.dbo.IF_equipos, según el Word): ubicación, servicio, área responsable, marca, tipo, serial, estado, bodega, propietario, nombre del equipo, usuario de directorio activo y fecha del último mantenimiento (la fecha 1900-01-01 se carga vacía). Tabla en Import con consulta SQL a la base DWSES.
- **IF_HISTORIAL_EQUIPOS**: Historial de cambios de estado de cada equipo, accesorio o software (consulta a planillausuario.dbo.if_historialequipos, según el Word). Calcula con LEAD la fecha de fin de mantenimiento (estado 3), préstamo (estado 5) y garantía (estado 7) como la fecha del registro siguiente del mismo equipo, y trae la fecha de recepción y el usuario que asigna de la última solicitud de servicio con necesidad 169 en estado 4. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: b.Oid=IF_HistorialEquipos.OidDnoSoliServicio_newAsig; NecesidadOid in (169); a.EstadoOid=4.
- **IF_PropietarioEquipo**: Catálogo de propietarios de los elementos del inventario (se relaciona con IF_Equipos[OidPropietario] e IF_Accesorios[OIDPROPIETARIO]); el Word no trae su consulta. Tabla en Import con consulta SQL a la base DWSES.
- **IF_TipoEquipo**: Catálogo de tipos de equipo (consulta `select * from planillausuario.dbo.IF_TipoEquipo`, según el Word); su columna Accesorio separa equipo (0), accesorio (1) y software (2). Tabla en Import con consulta SQL a la base DWSES.
- **USUARIOS**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el RESPONSABLE de cada equipo. Tabla en Import con consulta SQL a la base DWSES.
- **USUARIO_SISTEMAS**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el RESPONSABLE SISTEMAS o USUARIO REGISTRA del historial. Tabla en Import con consulta SQL a la base DWSES.

## Visuales
- **Tabla SERIAL**: Información de los equipos que han pasado por el hospital: cada cambio de estado con su fecha, observación y usuario que lo registra. Campos: SERIAL (IF_HISTORIAL_EQUIPOS[SERIAL]), TIPO EQUIPO (IF_TipoEquipo[Es_Accesorio]), NOMBRE EQUIPO (IF_Equipos[NombreEQ]), MODELO (IF_Equipos[Modelo]), ESTADO (IF_HISTORIAL_EQUIPOS[Estado_NOMBRE]), FECHAREGISTRO (IF_HISTORIAL_EQUIPOS[FECHAREGISTRO]), FECHA ÚLTIMO MANTENIMIENTO (IF_HISTORIAL_EQUIPOS[FECHA_FIN_MANTENIMIENTO]), OBSERVACION (IF_HISTORIAL_EQUIPOS[OBSERVACION]), USUARIO REGISTRA (USUARIO_SISTEMAS[NOM_COMPLETO_SIS]).
- **Segmentaciones**: Segmentan por selección o búsqueda. Filtran la página por USUARIO_SISTEMAS[NOM_COMPLETO_SIS], IF_PropietarioEquipo[Nombre], IF_HISTORIAL_EQUIPOS[SERIAL] y IF_TipoEquipo[Nombre].
- **Botones de navegación**: Un botón lleva a GENERAL.

## Reglas de negocio
- **Filtro de página**: IF_TipoEquipo[Es_Accesorio] = 'EQUIPO'.
- **Filtro de página (2)**: IF_Equipos[arearesponsable] = 2.
- **Filtro de página (3)**: IF_TipoEquipo[Activo] = verdadero.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Propósito, fuentes, indicadores, visuales, filtros y semáforos completados desde el PBIP; propósito y descripción de visuales del Word (fuente: Word «8 Documentacion Tablero Historial Equipos.docx» / PBIP «Tablero control inventarios»).
