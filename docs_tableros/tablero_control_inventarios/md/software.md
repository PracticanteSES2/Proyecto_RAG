---
tablero: TABLERO CONTROL INVENTARIOS
pagina: SOFTWARE
nombre_funcional: Panel de administración de software institucional
bloque: Histórico
tablas: [IF_Accesorios, IF_MarcaEquipo, IF_TipoEquipo]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionfe654ccf7e2b776beba1
---

# SOFTWARE

## Propósito
Panel de administración de software institucional: controla los programas, sistemas operativos, aplicaciones y licencias usados en la organización. Muestra cuánto software hay desplegado, por tipo y por marca. Página oculta en el informe; se llega desde GENERAL y SOFTWARE POR UBICACION.

## Fuentes de datos
- **IF_Accesorios**: Accesorios y software del inventario (consulta a planillausuario.dbo.IF_equipos unida consigo misma para traer el serial del equipo asociado, serial_acc, y con planillausuario.dbo.Usuario para el encargado de sistemas, según el Word). Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: B.oid IS NOT NULL.
- **IF_MarcaEquipo**: Catálogo de marcas (consulta `select * from planillausuario.dbo.IF_MarcaEquipo`, según el Word). Tabla en Import con consulta SQL a la base DWSES.
- **IF_TipoEquipo**: Catálogo de tipos de equipo (consulta `select * from planillausuario.dbo.IF_TipoEquipo`, según el Word); su columna Accesorio separa equipo (0), accesorio (1) y software (2). Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **CANTIDAD SOFTWARE**: Cantidad de software registrado y desplegado en los equipos, en número de registros (oid distintos de IF_Accesorios de tipo software). Cálculo: DISTINCTCOUNT(IF_Accesorios[oid]).

## Visuales
- **Tarjeta CANTIDAD SOFTWARE**: Cantidad de software desplegado en los equipos del hospital. Campos: CANTIDAD SOFTWARE (DISTINCTCOUNT(IF_Accesorios[oid])). Filtros: IF_TipoEquipo[Accesorio] = 2.
- **Gráfico de anillos TIPO**: Cantidad de software instalado según su tipo. Campos: TIPO (IF_TipoEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Accesorios[oid])).
- **Gráfico combinado de líneas y columnas apiladas MARCA**: Cantidad de licencias de software por marca. Campos: MARCA (IF_MarcaEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Accesorios[oid])).
- **Segmentaciones**: Segmentan la información según la selección. Filtran la página por IF_Accesorios[En_Bodega_ACC] y IF_Accesorios[Estado_OK_ACC].
- **Botones de navegación**: Un botón lleva a GENERAL y «DETALLE» lleva a SOFTWARE POR UBICACION.

## Reglas de negocio
- **Filtro de página**: IF_TipoEquipo[Es_Accesorio] = 'SOFTWARE'.
- **Filtro de página (2)**: IF_Accesorios[Estado_OK_ACC] ≠ 'BAJA'.
- **Filtro de página (3)**: IF_Accesorios[arearesponsable] = 2.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.
- **Marca del software o del equipo**: El Word dice que el gráfico MARCA muestra la marca de los equipos donde se desplegó el software; en el PBIP la marca sale de IF_Accesorios[OidMarca], la del propio registro de software. Se documenta lo del PBIP; por confirmar con el propietario.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Propósito, fuentes, indicadores, visuales, filtros y semáforos completados desde el PBIP; propósito y descripción de visuales del Word (fuente: Word «4 Documentacion Tablero Software.docx» / PBIP «Tablero control inventarios»).
