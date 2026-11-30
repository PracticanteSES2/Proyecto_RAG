---
tablero: TABLERO CONTROL INVENTARIOS
pagina: GARANTIA EQUIPOS
nombre_funcional: Panel de seguimiento de equipos tecnológicos en garantía
bloque: Histórico
tablas: [GENDEPEND, IF_Equipos, IF_HISTORIAL_EQUIPOS, IF_MarcaEquipo, IF_PropietarioEquipo, IF_TipoEquipo, USUARIOS, USUARIO_SISTEMAS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectione9e21fc0d00d8ca4e95b
---

# GARANTIA EQUIPOS

## Propósito
Panel de seguimiento de equipos tecnológicos en garantía: monitorea los activos que aún tienen cobertura del fabricante o proveedor y pueden recibir soporte, reparación o reemplazo sin costo adicional para la institución. Página oculta en el informe; se llega desde GENERAL.

## Fuentes de datos
- **GENDEPEND**: Dependencias de la institución (consulta `select * from dgempres10.dbo.gendepend`, según el Word); GDPNOMBRE es la UBICACIÓN de los visuales. Tabla en Import con consulta SQL a la base DWSES.
- **IF_Equipos**: Equipos tecnológicos del inventario (consulta a planillausuario.dbo.IF_equipos, según el Word): ubicación, servicio, área responsable, marca, tipo, serial, estado, bodega, propietario, nombre del equipo, usuario de directorio activo y fecha del último mantenimiento (la fecha 1900-01-01 se carga vacía). Tabla en Import con consulta SQL a la base DWSES.
- **IF_HISTORIAL_EQUIPOS**: Historial de cambios de estado de cada equipo, accesorio o software (consulta a planillausuario.dbo.if_historialequipos, según el Word). Calcula con LEAD la fecha de fin de mantenimiento (estado 3), préstamo (estado 5) y garantía (estado 7) como la fecha del registro siguiente del mismo equipo, y trae la fecha de recepción y el usuario que asigna de la última solicitud de servicio con necesidad 169 en estado 4. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: b.Oid=IF_HistorialEquipos.OidDnoSoliServicio_newAsig; NecesidadOid in (169); a.EstadoOid=4.
- **IF_MarcaEquipo**: Catálogo de marcas (consulta `select * from planillausuario.dbo.IF_MarcaEquipo`, según el Word). Tabla en Import con consulta SQL a la base DWSES.
- **IF_PropietarioEquipo**: Catálogo de propietarios de los elementos del inventario (se relaciona con IF_Equipos[OidPropietario] e IF_Accesorios[OIDPROPIETARIO]); el Word no trae su consulta. Tabla en Import con consulta SQL a la base DWSES.
- **IF_TipoEquipo**: Catálogo de tipos de equipo (consulta `select * from planillausuario.dbo.IF_TipoEquipo`, según el Word); su columna Accesorio separa equipo (0), accesorio (1) y software (2). Tabla en Import con consulta SQL a la base DWSES.
- **USUARIOS**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el RESPONSABLE de cada equipo. Tabla en Import con consulta SQL a la base DWSES.
- **USUARIO_SISTEMAS**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el RESPONSABLE SISTEMAS o USUARIO REGISTRA del historial. Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **EQUIPOS EN GARANTÍA**: Equipos que están actualmente en garantía, en número de registros del historial en estado 7 (EN GARANTÍA). Cálculo: COUNT(IF_HISTORIAL_EQUIPOS[OIDIFEQUIPO]).

## Visuales
- **Tarjeta EQUIPOS EN GARANTÍA**: Conteo de los equipos que están actualmente en garantía. Campos: EQUIPOS EN GARANTÍA (COUNT(IF_HISTORIAL_EQUIPOS[OIDIFEQUIPO])). Filtros: IF_TipoEquipo[Accesorio] = 0.
- **Tabla UBICACIÓN**: Detalle de los equipos en garantía con sus identificadores y su responsable. Campos: UBICACIÓN (GENDEPEND[GDPNOMBRE]), TIPO (IF_TipoEquipo[Nombre]), SERIAL1 (IF_HISTORIAL_EQUIPOS[SERIAL]), MARCA (IF_MarcaEquipo[Nombre]), MODELO (IF_Equipos[Modelo]), RESPONSABLE (USUARIOS[NOM_COMPLETO]), FECHA INICIO GARANTÍA (IF_HISTORIAL_EQUIPOS[FECHA_ESTADO_INICIAL]), DIAS EN GARANTIA (IF_HISTORIAL_EQUIPOS[DIAS EN GARANTIA]), RESPONSABLE SISTEMAS (USUARIO_SISTEMAS[NOM_COMPLETO_SIS]). Con semáforo en DIAS EN GARANTIA.
- **Segmentaciones**: Segmentan por selección o búsqueda. Filtran la página por USUARIOS[NOM_COMPLETO], IF_HISTORIAL_EQUIPOS[SERIAL] y IF_PropietarioEquipo[Nombre].
- **Botones de navegación**: Cada botón lleva a la página que nombra. Un botón lleva a GENERAL y «ACCESORIOS» lleva a GARANTIA ACCESORIOS.

## Reglas de negocio
- **Semáforo DIAS EN GARANTIA**: Rojo de 20 o más. Unidad: días, contados desde IF_HISTORIAL_EQUIPOS[FECHA_ESTADO_INICIAL] hasta hoy. Se aplica en Tabla UBICACIÓN.
- **Filtro de página**: IF_TipoEquipo[Es_Accesorio] = 'EQUIPO'.
- **Filtro de página (2)**: IF_HISTORIAL_EQUIPOS[ESTADO] = 7 (EN GARANTÍA).
- **Filtro de página (3)**: IF_HISTORIAL_EQUIPOS[FECHA_FIN_GARANTIA] = '1900-01-01'. Es la fecha que deja la consulta cuando el estado no tiene un registro posterior: el equipo sigue en ese estado.
- **Filtro de página (4)**: IF_Equipos[arearesponsable] = 2.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Propósito, fuentes, indicadores, visuales, filtros y semáforos completados desde el PBIP; propósito y descripción de visuales del Word (fuente: Word «6 Documentacion Tablero Garantias.docx» / PBIP «Tablero control inventarios»).
