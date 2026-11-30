---
tablero: TABLERO CONTROL INVENTARIOS
pagina: MANTENIMIENTOS A PROGRAMAR
nombre_funcional: Panel de seguimiento de equipos pendientes de mantenimiento
bloque: Histórico
tablas: [GENDEPEND, IF_Equipos, IF_HISTORIAL_EQUIPOS, IF_MarcaEquipo, IF_PropietarioEquipo, IF_TipoEquipo, USUARIOS]
actualizado: 2026-11-30
version: 2
id_pagina: a8b314005eb00a000576
---

# MANTENIMIENTOS A PROGRAMAR

## Propósito
Panel de seguimiento de equipos pendientes de mantenimiento: controla los activos tecnológicos que requieren revisión, reparación o mantenimiento preventivo o correctivo y que aún no ha intervenido el área de Tecnología. Página oculta en el informe; se llega desde MANTENIMIENTO EQUIPOS; es página de obtener detalles por IF_Equipos[MESES_DESDE_ULT_MANTENIMIENTO].

## Fuentes de datos
- **GENDEPEND**: Dependencias de la institución (consulta `select * from dgempres10.dbo.gendepend`, según el Word); GDPNOMBRE es la UBICACIÓN de los visuales. Tabla en Import con consulta SQL a la base DWSES.
- **IF_Equipos**: Equipos tecnológicos del inventario (consulta a planillausuario.dbo.IF_equipos, según el Word): ubicación, servicio, área responsable, marca, tipo, serial, estado, bodega, propietario, nombre del equipo, usuario de directorio activo y fecha del último mantenimiento (la fecha 1900-01-01 se carga vacía). Tabla en Import con consulta SQL a la base DWSES.
- **IF_HISTORIAL_EQUIPOS**: Historial de cambios de estado de cada equipo, accesorio o software (consulta a planillausuario.dbo.if_historialequipos, según el Word). Calcula con LEAD la fecha de fin de mantenimiento (estado 3), préstamo (estado 5) y garantía (estado 7) como la fecha del registro siguiente del mismo equipo, y trae la fecha de recepción y el usuario que asigna de la última solicitud de servicio con necesidad 169 en estado 4. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: b.Oid=IF_HistorialEquipos.OidDnoSoliServicio_newAsig; NecesidadOid in (169); a.EstadoOid=4.
- **IF_MarcaEquipo**: Catálogo de marcas (consulta `select * from planillausuario.dbo.IF_MarcaEquipo`, según el Word). Tabla en Import con consulta SQL a la base DWSES.
- **IF_PropietarioEquipo**: Catálogo de propietarios de los elementos del inventario (se relaciona con IF_Equipos[OidPropietario] e IF_Accesorios[OIDPROPIETARIO]); el Word no trae su consulta. Tabla en Import con consulta SQL a la base DWSES.
- **IF_TipoEquipo**: Catálogo de tipos de equipo (consulta `select * from planillausuario.dbo.IF_TipoEquipo`, según el Word); su columna Accesorio separa equipo (0), accesorio (1) y software (2). Tabla en Import con consulta SQL a la base DWSES.
- **USUARIOS**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el RESPONSABLE de cada equipo. Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **MESES DESDE ULTIMO MANTENIMIENTO**: Meses transcurridos desde el último mantenimiento del equipo hasta hoy, en meses; la tabla la suma por fila. Cálculo: SUM(IF_Equipos[MESES_DESDE_ULT_MANTENIMIENTO]); IF_Equipos[MESES_DESDE_ULT_MANTENIMIENTO] es una columna calculada: DATEDIFF(IF_Equipos[FECHA_ULT_MANTENIMIENTO],TODAY(),MONTH).

## Visuales
- **Tabla UBICACIÓN**: Campos: UBICACIÓN (GENDEPEND[GDPNOMBRE]), NOMBRE EQUIPO (IF_Equipos[NombreEQ]), USUARIO DIRECTORIO ACTIVO (IF_Equipos[Usuario]), TIPO (IF_TipoEquipo[Nombre]), SERIAL1 (IF_HISTORIAL_EQUIPOS[SERIAL]), MARCA (IF_MarcaEquipo[Nombre]), MODELO (IF_Equipos[Modelo]), RESPONSABLE (USUARIOS[NOM_COMPLETO]), ULTIMO MANTENIMIENTO (IF_Equipos[FECHA_ULT_MANTENIMIENTO]), MESES DESDE ULTIMO MANTENIMIENTO (SUM(IF_Equipos[MESES_DESDE_ULT_MANTENIMIENTO])). Filtros: IF_HISTORIAL_EQUIPOS[ESTADO] = 1; IF_Equipos[MESES_DESDE_ULT_MANTENIMIENTO] >= 6; IF_TipoEquipo[Nombre] en ('Equipo de Escritorio', 'Portatil').
- **Segmentaciones**: Filtran la página por USUARIOS[NOM_COMPLETO], IF_Equipos[Serial] y IF_PropietarioEquipo[Nombre].
- **Botones de navegación**: Un botón lleva a MANTENIMIENTO EQUIPOS.

## Reglas de negocio
- **Filtro de página**: IF_TipoEquipo[Es_Accesorio] = 'EQUIPO'.
- **Filtro de página (2)**: IF_Equipos[arearesponsable] = 2.
- **Criterio de programación**: La tabla muestra equipos de escritorio y portátiles con estado 1 (ACTIVO) en el historial y 6 meses o más desde el último mantenimiento (IF_Equipos[MESES_DESDE_ULT_MANTENIMIENTO] >= 6).

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.
- **Visuales sin descripción del Word**: El Word solo trae el propósito de esta página; los visuales se describen desde el PBIP.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Propósito, fuentes, indicadores, visuales, filtros y semáforos completados desde el PBIP; propósito y descripción de visuales del Word (fuente: Word «5 Documentacion Tablero Mantenimiento.docx» / PBIP «Tablero control inventarios»).
