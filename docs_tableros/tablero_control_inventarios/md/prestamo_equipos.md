---
tablero: TABLERO CONTROL INVENTARIOS
pagina: PRESTAMO EQUIPOS
nombre_funcional: Seguimiento de equipos en préstamo
bloque: Histórico
tablas: [GENDEPEND, IF_Equipos, IF_HISTORIAL_EQUIPOS, IF_MarcaEquipo, IF_PropietarioEquipo, IF_TipoEquipo, USUARIOS, USUARIO_SISTEMAS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection68bf27c29d7b49d0162a
---

# PRESTAMO EQUIPOS

## Propósito
Seguimiento de los equipos en préstamo (estado 5 del historial, sin registro posterior): cuántos hay y su detalle con serial, marca, responsable, fecha del préstamo y días que lleva. Página oculta en el informe; se llega desde GENERAL.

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
- **EQUIPOS EN PRÉSTAMO**: Equipos en préstamo, en número de registros del historial en estado 5 (PRÉSTAMO). Cálculo: COUNT(IF_HISTORIAL_EQUIPOS[OIDIFEQUIPO]).

## Visuales
- **Tarjeta EQUIPOS EN PRÉSTAMO**: Campos: EQUIPOS EN PRÉSTAMO (COUNT(IF_HISTORIAL_EQUIPOS[OIDIFEQUIPO])). Filtros: IF_TipoEquipo[Accesorio] = 0; IF_HISTORIAL_EQUIPOS[ESTADO] = 5.
- **Tabla UBICACIÓN**: Campos: UBICACIÓN (GENDEPEND[GDPNOMBRE]), TIPO (IF_TipoEquipo[Nombre]), SERIAL1 (IF_HISTORIAL_EQUIPOS[SERIAL]), MARCA (IF_MarcaEquipo[Nombre]), MODELO (IF_Equipos[Modelo]), RESPONSABLE (USUARIOS[NOM_COMPLETO]), FECHA PRÉSTAMO (IF_HISTORIAL_EQUIPOS[FECHA_ESTADO_INICIAL]), DIAS EN PRESTAMO (IF_HISTORIAL_EQUIPOS[DIAS EN PRESTAMO]), RESPONSABLE SISTEMAS (USUARIO_SISTEMAS[NOM_COMPLETO_SIS]). Con semáforo en DIAS EN PRESTAMO.
- **Segmentaciones**: Filtran la página por USUARIOS[NOM_COMPLETO], IF_HISTORIAL_EQUIPOS[SERIAL] y IF_PropietarioEquipo[Nombre].
- **Botones de navegación**: Un botón lleva a GENERAL y «ACCESORIOS» lleva a PRESTAMO ACCESORIOS.

## Reglas de negocio
- **Semáforo DIAS EN PRESTAMO**: Fondo rojo y texto blanco cuando SUM(IF_HISTORIAL_EQUIPOS[DIAS EN PRESTAMO]) es mayor o igual que el mínimo más el 8 % del rango (mínimo a máximo de la tabla) y menor que 2000; el corte es relativo a los datos mostrados, no un número fijo de días. Unidad: días, contados desde IF_HISTORIAL_EQUIPOS[FECHA_ESTADO_INICIAL] hasta hoy. Se aplica en Tabla UBICACIÓN.
- **Filtro de página**: IF_TipoEquipo[Es_Accesorio] = 'EQUIPO'.
- **Filtro de página (2)**: IF_HISTORIAL_EQUIPOS[ESTADO] = 5 (PRÉSTAMO).
- **Filtro de página (3)**: IF_HISTORIAL_EQUIPOS[FECHA_FIN_PRESTAMO] = '1900-01-01'. Es la fecha que deja la consulta cuando el estado no tiene un registro posterior: el equipo sigue en ese estado.
- **Filtro de página (4)**: IF_Equipos[arearesponsable] = 2.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.
- **Word con encabezados cruzados**: El Word «7 Documentacion Tablero Prestamos.docx» titula esta sección «TABLERO GARANTIA», con propósito de accesorios en garantía, y su tarjeta dice «equipos en mantenimiento». No se usa su texto: el propósito y los visuales salen del PBIP (estado 5 = PRÉSTAMO). Por confirmar con el propietario.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Propósito, fuentes, indicadores, visuales, filtros y semáforos completados desde el PBIP; propósito y descripción de visuales del Word (fuente: Word «7 Documentacion Tablero Prestamos.docx» / PBIP «Tablero control inventarios»).
