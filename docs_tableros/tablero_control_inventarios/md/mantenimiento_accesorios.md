---
tablero: TABLERO CONTROL INVENTARIOS
pagina: MANTENIMIENTO ACCESORIOS
nombre_funcional: Panel de seguimiento de accesorios en mantenimiento
bloque: Histórico
tablas: [GENDEPEND, IF_HISTORIAL_EQUIPOS, IF_MarcaEquipo, IF_PropietarioEquipo, IF_TipoEquipo, USUARIOS, USUARIO_SISTEMAS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection9dfefc9844374980b35e
---

# MANTENIMIENTO ACCESORIOS

## Propósito
Panel de seguimiento de accesorios en mantenimiento: monitorea los accesorios tecnológicos retirados temporalmente de operación por reparación, revisión técnica, garantía o soporte. Página oculta en el informe; se llega desde MANTENIMIENTO EQUIPOS.

## Fuentes de datos
- **GENDEPEND**: Dependencias de la institución (consulta `select * from dgempres10.dbo.gendepend`, según el Word); GDPNOMBRE es la UBICACIÓN de los visuales. Tabla en Import con consulta SQL a la base DWSES.
- **IF_HISTORIAL_EQUIPOS**: Historial de cambios de estado de cada equipo, accesorio o software (consulta a planillausuario.dbo.if_historialequipos, según el Word). Calcula con LEAD la fecha de fin de mantenimiento (estado 3), préstamo (estado 5) y garantía (estado 7) como la fecha del registro siguiente del mismo equipo, y trae la fecha de recepción y el usuario que asigna de la última solicitud de servicio con necesidad 169 en estado 4. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: b.Oid=IF_HistorialEquipos.OidDnoSoliServicio_newAsig; NecesidadOid in (169); a.EstadoOid=4.
- **IF_MarcaEquipo**: Catálogo de marcas (consulta `select * from planillausuario.dbo.IF_MarcaEquipo`, según el Word). Tabla en Import con consulta SQL a la base DWSES.
- **IF_PropietarioEquipo**: Catálogo de propietarios de los elementos del inventario (se relaciona con IF_Equipos[OidPropietario] e IF_Accesorios[OIDPROPIETARIO]); el Word no trae su consulta. Tabla en Import con consulta SQL a la base DWSES.
- **IF_TipoEquipo**: Catálogo de tipos de equipo (consulta `select * from planillausuario.dbo.IF_TipoEquipo`, según el Word); su columna Accesorio separa equipo (0), accesorio (1) y software (2). Tabla en Import con consulta SQL a la base DWSES.
- **USUARIOS**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el RESPONSABLE de cada equipo. Tabla en Import con consulta SQL a la base DWSES.
- **USUARIO_SISTEMAS**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el RESPONSABLE SISTEMAS o USUARIO REGISTRA del historial. Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **ACCESORIOS EN MANTENIMIENTO**: Accesorios en mantenimiento, en número de accesorios distintos del historial en estado 3 (MANTENIMIENTO). Cálculo: DISTINCTCOUNT(IF_HISTORIAL_EQUIPOS[OIDIFEQUIPO]).

## Visuales
- **Tarjeta ACCESORIOS EN MANTENIMIENTO**: Campos: ACCESORIOS EN MANTENIMIENTO (DISTINCTCOUNT(IF_HISTORIAL_EQUIPOS[OIDIFEQUIPO])). Filtros: IF_TipoEquipo[Accesorio] = 1; IF_HISTORIAL_EQUIPOS[ESTADO] = 3.
- **Tabla UBICACIÓN**: Campos: UBICACIÓN (GENDEPEND[GDPNOMBRE]), TIPO (IF_TipoEquipo[Nombre]), SERIAL1 (IF_HISTORIAL_EQUIPOS[SERIAL]), MARCA (IF_MarcaEquipo[Nombre]), RESPONSABLE (USUARIOS[NOM_COMPLETO]), DIAS EN MANTENIMIENTO (IF_HISTORIAL_EQUIPOS[DIAS_EN_MANTENIMIENTO]), RESPONSABLE SISTEMAS (USUARIO_SISTEMAS[NOM_COMPLETO_SIS]). Con semáforo en DIAS EN MANTENIMIENTO.
- **Segmentaciones**: Filtran la página por USUARIOS[NOM_COMPLETO], IF_HISTORIAL_EQUIPOS[SERIAL] y IF_PropietarioEquipo[Nombre].
- **Botones de navegación**: Un botón lleva a GENERAL.

## Reglas de negocio
- **Semáforo DIAS EN MANTENIMIENTO**: Rojo de 3 o más. Unidad: días, contados desde IF_HISTORIAL_EQUIPOS[FECHA_ESTADO_INICIAL] hasta hoy. Se aplica en Tabla UBICACIÓN.
- **Filtro de página**: IF_TipoEquipo[Es_Accesorio] = 'ACCESORIO'.
- **Filtro de página (2)**: IF_HISTORIAL_EQUIPOS[ESTADO] = 3 (MANTENIMIENTO).
- **Filtro de página (3)**: IF_HISTORIAL_EQUIPOS[FECHA_FIN_MANTENIMIENTO] = vacío.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.
- **Fin de mantenimiento distinto**: Esta página exige IF_HISTORIAL_EQUIPOS[FECHA_FIN_MANTENIMIENTO] vacía, mientras MANTENIMIENTO EQUIPOS exige 1900-01-01 (la fecha que deja la consulta cuando el estado 3 no tiene registro posterior). Por confirmar con el propietario cuál es el criterio correcto.
- **Visuales sin descripción del Word**: El Word solo trae el propósito de esta página; los visuales se describen desde el PBIP.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Propósito, fuentes, indicadores, visuales, filtros y semáforos completados desde el PBIP; propósito y descripción de visuales del Word (fuente: Word «5 Documentacion Tablero Mantenimiento.docx» / PBIP «Tablero control inventarios»).
