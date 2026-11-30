---
tablero: TABLERO CONTROL INVENTARIOS
pagina: SOFTWARE POR UBICACION
nombre_funcional: Panel de inventario detallado de software
bloque: Histórico
tablas: [GENDEPEND, IF_Accesorios, IF_MarcaEquipo, IF_PropietarioEquipo, IF_TipoEquipo, USUARIOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection0c0c88674296d7a35a33
---

# SOFTWARE POR UBICACION

## Propósito
Detalle de software: panel de inventario detallado para administrar, controlar y hacer trazabilidad de las aplicaciones instaladas en la infraestructura tecnológica de la institución. Página oculta en el informe; se llega desde SOFTWARE.

## Fuentes de datos
- **GENDEPEND**: Dependencias de la institución (consulta `select * from dgempres10.dbo.gendepend`, según el Word); GDPNOMBRE es la UBICACIÓN de los visuales. Tabla en Import con consulta SQL a la base DWSES.
- **IF_Accesorios**: Accesorios y software del inventario (consulta a planillausuario.dbo.IF_equipos unida consigo misma para traer el serial del equipo asociado, serial_acc, y con planillausuario.dbo.Usuario para el encargado de sistemas, según el Word). Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: B.oid IS NOT NULL.
- **IF_MarcaEquipo**: Catálogo de marcas (consulta `select * from planillausuario.dbo.IF_MarcaEquipo`, según el Word). Tabla en Import con consulta SQL a la base DWSES.
- **IF_PropietarioEquipo**: Catálogo de propietarios de los elementos del inventario (se relaciona con IF_Equipos[OidPropietario] e IF_Accesorios[OIDPROPIETARIO]); el Word no trae su consulta. Tabla en Import con consulta SQL a la base DWSES.
- **IF_TipoEquipo**: Catálogo de tipos de equipo (consulta `select * from planillausuario.dbo.IF_TipoEquipo`, según el Word); su columna Accesorio separa equipo (0), accesorio (1) y software (2). Tabla en Import con consulta SQL a la base DWSES.
- **USUARIOS**: Usuarios (consulta a planillausuario.dbo.usuario con nombres y apellidos, según el Word); da el RESPONSABLE de cada equipo. Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **CANTIDAD SOFTWARE**: Cantidad de software registrado y desplegado en los equipos, en número de registros (oid distintos de IF_Accesorios de tipo software). Cálculo: DISTINCTCOUNT(IF_Accesorios[oid]).

## Visuales
- **Tarjeta CANTIDAD SOFTWARE**: Cantidad de software registrado desplegado en los equipos. Campos: CANTIDAD SOFTWARE (DISTINCTCOUNT(IF_Accesorios[oid])). Filtros: IF_TipoEquipo[Accesorio] = 2.
- **Matriz TIPO**: Tipo de software que está en los equipos. Campos: TIPO (IF_TipoEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Accesorios[oid])).
- **Tabla UBICACIÓN**: Tipo de software con su serial, serial del equipo, marca y colaborador al que se asignó. Campos: UBICACIÓN (GENDEPEND[GDPNOMBRE]), TIPO (IF_TipoEquipo[Nombre]), SERIAL (IF_Accesorios[Serial]), SERIAL EQUIPO (IF_Accesorios[serial_acc]), MARCA (IF_MarcaEquipo[Nombre]), MODELO (IF_Accesorios[Modelo]), RESPONSABLE (USUARIOS[NOM_COMPLETO]).
- **Gráfico de columnas agrupadas UBICACIÓN**: Cantidad de software desplegado por área de servicio. Campos: UBICACIÓN (GENDEPEND[GDPNOMBRE]), CANTIDAD (DISTINCTCOUNT(IF_Accesorios[oid])).
- **Gráfico circular MARCA**: Cantidad de software desplegado por marca. Campos: MARCA (IF_MarcaEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Accesorios[oid])).
- **Segmentaciones**: Segmentan por selección y por búsqueda de texto (serial). Filtran la página por IF_Accesorios[En_Bodega_ACC], IF_Accesorios[Estado_OK_ACC], USUARIOS[NOM_COMPLETO], IF_Accesorios[Serial] y IF_PropietarioEquipo[Nombre].
- **Botones de navegación**: Un botón lleva a SOFTWARE.

## Reglas de negocio
- **Filtro de página**: IF_TipoEquipo[Es_Accesorio] = 'SOFTWARE'.
- **Filtro de página (2)**: IF_Accesorios[Estado_OK_ACC] ≠ 'BAJA'.
- **Filtro de página (3)**: IF_Accesorios[arearesponsable] = 2.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.
- **Página del Word**: El Word la documenta como «TABLERO DETALLES – SOFTWARE»; en Power BI se llama SOFTWARE POR UBICACION y se llega con el botón «DETALLE» de SOFTWARE.
- **Marca del software o del equipo**: El Word dice que el gráfico circular muestra la marca de los equipos; en el PBIP la marca sale de IF_Accesorios[OidMarca], la del propio registro de software. Se documenta lo del PBIP; por confirmar con el propietario.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Propósito, fuentes, indicadores, visuales, filtros y semáforos completados desde el PBIP; propósito y descripción de visuales del Word (fuente: Word «4 Documentacion Tablero Software.docx» / PBIP «Tablero control inventarios»).
