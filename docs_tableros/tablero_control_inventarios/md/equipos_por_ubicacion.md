---
tablero: TABLERO CONTROL INVENTARIOS
pagina: EQUIPOS POR UBICACION
nombre_funcional: Panel de trazabilidad y administración detallada de equipos
bloque: Histórico
tablas: [GENDEPEND, IF_Equipos, IF_HISTORIAL_EQUIPOS, IF_MarcaEquipo, IF_PropietarioEquipo, IF_TipoEquipo, USUARIOS, USUARIO_ASIGNA, USUARIO_SISTEMAS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionc797c2a6327616bf5725
---

# EQUIPOS POR UBICACION

## Propósito
Detalle de equipos: panel de trazabilidad y administración detallada de activos tecnológicos para la gestión individual y el seguimiento de cada equipo de la institución. Página oculta en el informe; se llega desde EQUIPOS.

## Fuentes de datos
- **GENDEPEND**: Dependencias de la institución (consulta `select * from dgempres10.dbo.gendepend`, según el Word); GDPNOMBRE es la UBICACIÓN de los visuales. Tabla en Import con consulta SQL a la base DWSES.
- **IF_Equipos**: Equipos tecnológicos del inventario (consulta a planillausuario.dbo.IF_equipos, según el Word): ubicación, servicio, área responsable, marca, tipo, serial, estado, bodega, propietario, nombre del equipo, usuario de directorio activo y fecha del último mantenimiento (la fecha 1900-01-01 se carga vacía). Tabla en Import con consulta SQL a la base DWSES.
- **IF_HISTORIAL_EQUIPOS**: Historial de cambios de estado de cada equipo, accesorio o software (consulta a planillausuario.dbo.if_historialequipos, según el Word). Calcula con LEAD la fecha de fin de mantenimiento (estado 3), préstamo (estado 5) y garantía (estado 7) como la fecha del registro siguiente del mismo equipo, y trae la fecha de recepción y el usuario que asigna de la última solicitud de servicio con necesidad 169 en estado 4. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: b.Oid=IF_HistorialEquipos.OidDnoSoliServicio_newAsig; NecesidadOid in (169); a.EstadoOid=4.
- **IF_MarcaEquipo**: Catálogo de marcas (consulta `select * from planillausuario.dbo.IF_MarcaEquipo`, según el Word). Tabla en Import con consulta SQL a la base DWSES.
- **IF_PropietarioEquipo**: Catálogo de propietarios de los elementos del inventario (se relaciona con IF_Equipos[OidPropietario] e IF_Accesorios[OIDPROPIETARIO]); el Word no trae su consulta. Tabla en Import con consulta SQL a la base DWSES.
- **IF_TipoEquipo**: Catálogo de tipos de equipo (consulta `select * from planillausuario.dbo.IF_TipoEquipo`, según el Word); su columna Accesorio separa equipo (0), accesorio (1) y software (2). Tabla en Import con consulta SQL a la base DWSES.
- **USUARIOS**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el RESPONSABLE de cada equipo. Tabla en Import con consulta SQL a la base DWSES.
- **USUARIO_ASIGNA**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el USUARIO QUE ASIGNA del historial. Tabla en Import con consulta SQL a la base DWSES.
- **USUARIO_SISTEMAS**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el RESPONSABLE SISTEMAS o USUARIO REGISTRA del historial. Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **CANTIDAD EQUIPOS**: Cantidad de equipos registrados en la institución, en número de equipos (oid distintos de IF_Equipos). Cálculo: DISTINCTCOUNT(IF_Equipos[oid]).

## Visuales
- **Tarjeta CANTIDAD EQUIPOS**: Conteo de equipos registrados. Campos: CANTIDAD EQUIPOS (DISTINCTCOUNT(IF_Equipos[oid])).
- **Matriz TIPO**: Tipos de equipo registrados con su cantidad. Campos: TIPO (IF_TipoEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Equipos[oid])).
- **Tabla UBICACIÓN**: Información de los equipos existentes: tipo, serial, marca, modelo y sus asignaciones. Campos: UBICACIÓN (GENDEPEND[GDPNOMBRE]), TIPO (IF_TipoEquipo[Nombre]), SERIAL (IF_Equipos[Serial]), MARCA (IF_MarcaEquipo[Nombre]), MODELO (IF_Equipos[Modelo]), RESPONSABLE (USUARIOS[NOM_COMPLETO]), RESPONSABLE SISTEMAS (USUARIO_SISTEMAS[NOM_COMPLETO_SIS]), USUARIO DIRECTORIO ACTIVO (IF_Equipos[Usuario]), NOMBRE EQUIPO (IF_Equipos[NombreEQ]), FECHA_RECEPCION (IF_HISTORIAL_EQUIPOS[FECHA_RECEPCION]), USUARIO QUE ASIGNA (USUARIO_ASIGNA[NOM_COMPLETO_ASG]), FECHA CAMBIO DE ESTADO (IF_HISTORIAL_EQUIPOS[FECHAREGISTRO]), ESTADO (IF_HISTORIAL_EQUIPOS[Estado_NOMBRE]).
- **Gráfico de columnas agrupadas UBICACIÓN**: Cantidad de equipos registrados en cada área del hospital. Campos: UBICACIÓN (GENDEPEND[GDPNOMBRE]), CANTIDAD (DISTINCTCOUNT(IF_Equipos[oid])).
- **Gráfico circular MARCA**: Cantidad de equipos registrados por marca. Campos: MARCA (IF_MarcaEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Equipos[oid])).
- **Segmentaciones**: Segmentan por selección y por búsqueda de texto (serial). Filtran la página por IF_Equipos[En_Bodega], IF_Equipos[Estado_OK], USUARIOS[NOM_COMPLETO], IF_Equipos[Serial] y IF_PropietarioEquipo[Nombre].
- **Botones de navegación**: Un botón lleva a EQUIPOS.

## Reglas de negocio
- **Filtro de página**: IF_TipoEquipo[Es_Accesorio] = 'EQUIPO'.
- **Filtro de página (2)**: IF_Equipos[Estado_OK] ≠ 'BAJA'.
- **Filtro de página (3)**: IF_Equipos[arearesponsable] = 2.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.
- **Página del Word**: El Word la documenta como «TABLERO EQUIPOS - DETALLE»; en Power BI se llama EQUIPOS POR UBICACION y se llega con el botón «DETALLE» de EQUIPOS.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Propósito, fuentes, indicadores, visuales, filtros y semáforos completados desde el PBIP; propósito y descripción de visuales del Word (fuente: Word «2 Documentacion Tablero Equipos.docx» / PBIP «Tablero control inventarios»).
