---
tablero: TABLERO CONTROL INVENTARIOS
pagina: PRESTAMO ACCESORIOS
nombre_funcional: Panel de trazabilidad de accesorios tecnológicos en préstamo
bloque: Histórico
tablas: [GENDEPEND, IF_Accesorios, IF_HISTORIAL_EQUIPOS, IF_MarcaEquipo, IF_PropietarioEquipo, IF_TipoEquipo, USUARIOS, USUARIO_SISTEMAS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection8023824d00967115118d
---

# PRESTAMO ACCESORIOS

## Propósito
Panel de trazabilidad de accesorios tecnológicos en préstamo: seguimiento individual de los accesorios asignados temporalmente a usuarios, servicios o dependencias de la institución. Página oculta en el informe; se llega desde PRESTAMO EQUIPOS.

## Fuentes de datos
- **GENDEPEND**: Dependencias de la institución (consulta `select * from dgempres10.dbo.gendepend`, según el Word); GDPNOMBRE es la UBICACIÓN de los visuales. Tabla en Import con consulta SQL a la base DWSES.
- **IF_Accesorios**: Accesorios y software del inventario (consulta a planillausuario.dbo.IF_equipos unida consigo misma para traer el serial del equipo asociado, serial_acc, y con planillausuario.dbo.Usuario para el encargado de sistemas, según el Word). Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: B.oid IS NOT NULL.
- **IF_HISTORIAL_EQUIPOS**: Historial de cambios de estado de cada equipo, accesorio o software (consulta a planillausuario.dbo.if_historialequipos, según el Word). Calcula con LEAD la fecha de fin de mantenimiento (estado 3), préstamo (estado 5) y garantía (estado 7) como la fecha del registro siguiente del mismo equipo, y trae la fecha de recepción y el usuario que asigna de la última solicitud de servicio con necesidad 169 en estado 4. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: b.Oid=IF_HistorialEquipos.OidDnoSoliServicio_newAsig; NecesidadOid in (169); a.EstadoOid=4.
- **IF_MarcaEquipo**: Catálogo de marcas (consulta `select * from planillausuario.dbo.IF_MarcaEquipo`, según el Word). Tabla en Import con consulta SQL a la base DWSES.
- **IF_PropietarioEquipo**: Catálogo de propietarios de los elementos del inventario (se relaciona con IF_Equipos[OidPropietario] e IF_Accesorios[OIDPROPIETARIO]); el Word no trae su consulta. Tabla en Import con consulta SQL a la base DWSES.
- **IF_TipoEquipo**: Catálogo de tipos de equipo (consulta `select * from planillausuario.dbo.IF_TipoEquipo`, según el Word); su columna Accesorio separa equipo (0), accesorio (1) y software (2). Tabla en Import con consulta SQL a la base DWSES.
- **USUARIOS**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el RESPONSABLE de cada equipo. Tabla en Import con consulta SQL a la base DWSES.
- **USUARIO_SISTEMAS**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el RESPONSABLE SISTEMAS o USUARIO REGISTRA del historial. Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **ACCESORIOS EN PRÉSTAMO**: Accesorios en préstamo, en número de registros distintos del historial en estado 5 (PRÉSTAMO). Cálculo: DISTINCTCOUNT(IF_HISTORIAL_EQUIPOS[OID]).

## Visuales
- **Tarjeta ACCESORIOS EN PRÉSTAMO**: Campos: ACCESORIOS EN PRÉSTAMO (DISTINCTCOUNT(IF_HISTORIAL_EQUIPOS[OID])).
- **Tabla UBICACIÓN**: Campos: UBICACIÓN (GENDEPEND[GDPNOMBRE]), TIPO (IF_TipoEquipo[Nombre]), SERIAL1 (IF_HISTORIAL_EQUIPOS[SERIAL]), MARCA (IF_MarcaEquipo[Nombre]), MODELO (IF_HISTORIAL_EQUIPOS[MODELO]), RESPONSABLE (USUARIOS[NOM_COMPLETO]), FECHA PRÉSTAMO (IF_HISTORIAL_EQUIPOS[FECHA_ESTADO_INICIAL]), DIAS EN PRÉSTAMO (IF_HISTORIAL_EQUIPOS[DIAS EN PRESTAMO]), RESPONSABLE SISTEMAS (USUARIO_SISTEMAS[NOM_COMPLETO_SIS]). Con semáforo en DIAS EN PRÉSTAMO.
- **Segmentaciones**: Filtran la página por USUARIOS[NOM_COMPLETO], IF_HISTORIAL_EQUIPOS[SERIAL] y IF_PropietarioEquipo[Nombre].
- **Botones de navegación**: Un botón lleva a GENERAL.

## Reglas de negocio
- **Semáforo DIAS EN PRÉSTAMO**: Rojo de 20 o más. Unidad: días, contados desde IF_HISTORIAL_EQUIPOS[FECHA_ESTADO_INICIAL] hasta hoy. Se aplica en Tabla UBICACIÓN.
- **Filtro de página**: IF_TipoEquipo[Es_Accesorio] = 'ACCESORIO'.
- **Filtro de página (2)**: IF_HISTORIAL_EQUIPOS[ESTADO] = 5 (PRÉSTAMO).
- **Filtro de página (3)**: IF_HISTORIAL_EQUIPOS[FECHA_FIN_PRESTAMO] = '1900-01-01'. Es la fecha que deja la consulta cuando el estado no tiene un registro posterior: el equipo sigue en ese estado.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.
- **Página del Word**: El Word «7 Documentacion Tablero Prestamos.docx» titula esta sección «TABLERO GARANTIA – ACCESORIOS», pero su propósito es el de accesorios en préstamo; se toma el propósito y no el título.
- **Visuales sin descripción del Word**: El Word solo trae el propósito de esta página; los visuales se describen desde el PBIP.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Propósito, fuentes, indicadores, visuales, filtros y semáforos completados desde el PBIP; propósito y descripción de visuales del Word (fuente: Word «7 Documentacion Tablero Prestamos.docx» / PBIP «Tablero control inventarios»).
