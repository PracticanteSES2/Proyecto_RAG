---
tablero: TABLERO CONTROL INVENTARIOS
pagina: ACCESORIOS POR UBICACION
nombre_funcional: Panel de administración detallada de accesorios tecnológicos
bloque: Histórico
tablas: [GENDEPEND, IF_Accesorios, IF_MarcaEquipo, IF_PropietarioEquipo, IF_TipoEquipo, USUARIOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection704efc04cf512cc355fb
---

# ACCESORIOS POR UBICACION

## Propósito
Detalle de accesorios: panel de administración detallada para controlar individualmente cada accesorio del inventario institucional y hacer su trazabilidad. Página oculta en el informe; se llega desde ACCESORIOS.

## Fuentes de datos
- **GENDEPEND**: Dependencias de la institución (consulta `select * from dgempres10.dbo.gendepend`, según el Word); GDPNOMBRE es la UBICACIÓN de los visuales. Tabla en Import con consulta SQL a la base DWSES.
- **IF_Accesorios**: Accesorios y software del inventario (consulta a planillausuario.dbo.IF_equipos unida consigo misma para traer el serial del equipo asociado, serial_acc, y con planillausuario.dbo.Usuario para el encargado de sistemas, según el Word). Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: B.oid IS NOT NULL.
- **IF_MarcaEquipo**: Catálogo de marcas (consulta `select * from planillausuario.dbo.IF_MarcaEquipo`, según el Word). Tabla en Import con consulta SQL a la base DWSES.
- **IF_PropietarioEquipo**: Catálogo de propietarios de los elementos del inventario (se relaciona con IF_Equipos[OidPropietario] e IF_Accesorios[OIDPROPIETARIO]); el Word no trae su consulta. Tabla en Import con consulta SQL a la base DWSES.
- **IF_TipoEquipo**: Catálogo de tipos de equipo (consulta `select * from planillausuario.dbo.IF_TipoEquipo`, según el Word); su columna Accesorio separa equipo (0), accesorio (1) y software (2). Tabla en Import con consulta SQL a la base DWSES.
- **USUARIOS**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el RESPONSABLE de cada equipo. Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **CANTIDAD ACCESORIOS**: Cantidad de accesorios registrados, en número de accesorios (oid distintos de IF_Accesorios de tipo accesorio). Cálculo: DISTINCTCOUNT(IF_Accesorios[oid]).

## Visuales
- **Tarjeta CANTIDAD ACCESORIOS**: Conteo de accesorios registrados en las instalaciones. Campos: CANTIDAD ACCESORIOS (DISTINCTCOUNT(IF_Accesorios[oid])). Filtros: IF_TipoEquipo[Accesorio] = 1.
- **Matriz TIPO**: Cada tipo de accesorio registrado con su cantidad. Campos: TIPO (IF_TipoEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Accesorios[oid])).
- **Tabla UBICACIÓN**: Detalle de los accesorios: tipo, serial, serial del equipo asociado, marca y asignación a cada colaborador. Campos: UBICACIÓN (GENDEPEND[GDPNOMBRE]), TIPO (IF_TipoEquipo[Nombre]), SERIAL (IF_Accesorios[Serial]), SERIAL EQUPO ASOCIADO (IF_Accesorios[serial_acc]), MARCA (IF_MarcaEquipo[Nombre]), MODELO (IF_Accesorios[Modelo]), RESPONSABLE (USUARIOS[NOM_COMPLETO]), RESPONSABLE SISTEMAS (IF_Accesorios[NomCompleto_Sis]).
- **Gráfico de columnas agrupadas UBICACIÓN**: Cantidad de accesorios registrados en cada área del hospital. Campos: UBICACIÓN (GENDEPEND[GDPNOMBRE]), CANTIDAD (DISTINCTCOUNT(IF_Accesorios[oid])).
- **Gráfico circular MARCA**: Cantidad y porcentaje de accesorios por marca. Campos: MARCA (IF_MarcaEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Accesorios[oid])).
- **Segmentaciones**: Segmentan por selección y por búsqueda de texto (serial del accesorio y del equipo). Filtran la página por IF_Accesorios[En_Bodega_ACC], IF_Accesorios[Estado_OK_ACC], IF_Accesorios[Serial], USUARIOS[NOM_COMPLETO], IF_Accesorios[serial_acc] y IF_PropietarioEquipo[Nombre].
- **Botones de navegación**: Un botón lleva a ACCESORIOS.

## Reglas de negocio
- **Filtro de página**: IF_TipoEquipo[Es_Accesorio] = 'ACCESORIO'.
- **Filtro de página (2)**: IF_Accesorios[Estado_OK_ACC] ≠ 'BAJA'.
- **Filtro de página (3)**: IF_Accesorios[arearesponsable] = 2.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.
- **Página del Word**: El Word la documenta como «TABLERO DETALLE – ACCESORIOS»; en Power BI se llama ACCESORIOS POR UBICACION y se llega con el botón «DETALLE» de ACCESORIOS.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Propósito, fuentes, indicadores, visuales, filtros y semáforos completados desde el PBIP; propósito y descripción de visuales del Word (fuente: Word «3 Documentacion Tablero Accesorios.docx» / PBIP «Tablero control inventarios»).
