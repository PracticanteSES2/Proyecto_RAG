---
tablero: TABLERO CONTROL INVENTARIOS
pagina: EQUIPOS
nombre_funcional: Panel de control del inventario de equipos tecnológicos
bloque: Histórico
tablas: [IF_Equipos, IF_MarcaEquipo, IF_TipoEquipo]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectione7db89b6aa7503ce2435
---

# EQUIPOS

## Propósito
Panel de control del inventario de equipos tecnológicos: se enfoca en los equipos físicos de la institución y su estado dentro del ciclo de vida de los activos. Muestra cuántos equipos hay registrados, por tipo y por marca. Página oculta en el informe; se llega desde GENERAL y EQUIPOS POR UBICACION.

## Fuentes de datos
- **IF_Equipos**: Equipos tecnológicos del inventario (consulta a planillausuario.dbo.IF_equipos, según el Word): ubicación, servicio, área responsable, marca, tipo, serial, estado, bodega, propietario, nombre del equipo, usuario de directorio activo y fecha del último mantenimiento (la fecha 1900-01-01 se carga vacía). Tabla en Import con consulta SQL a la base DWSES.
- **IF_MarcaEquipo**: Catálogo de marcas (consulta `select * from planillausuario.dbo.IF_MarcaEquipo`, según el Word). Tabla en Import con consulta SQL a la base DWSES.
- **IF_TipoEquipo**: Catálogo de tipos de equipo (consulta `select * from planillausuario.dbo.IF_TipoEquipo`, según el Word); su columna Accesorio separa equipo (0), accesorio (1) y software (2). Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **CANTIDAD EQUIPOS**: Cantidad de equipos registrados en la institución, en número de equipos (oid distintos de IF_Equipos). Cálculo: DISTINCTCOUNT(IF_Equipos[oid]).

## Visuales
- **Tarjeta CANTIDAD EQUIPOS**: Cantidad de equipos registrados en el hospital. Campos: CANTIDAD EQUIPOS (DISTINCTCOUNT(IF_Equipos[oid])). Filtros: IF_TipoEquipo[Accesorio] = 0; IF_Equipos[Estado_OK] ≠ 'BAJA'.
- **Gráfico de anillos TIPO**: Conteo de equipos por tipo de producto. Campos: TIPO (IF_TipoEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Equipos[oid])).
- **Gráfico combinado de líneas y columnas apiladas MARCA**: Cantidad de equipos registrados por marca. Campos: MARCA (IF_MarcaEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Equipos[oid])).
- **Segmentaciones**: Segmentan la información según la selección. Filtran la página por IF_Equipos[En_Bodega] y IF_Equipos[Estado_OK].
- **Botones de navegación**: Un botón lleva a GENERAL y «DETALLE» lleva a EQUIPOS POR UBICACION.

## Reglas de negocio
- **Filtro de página**: IF_TipoEquipo[Es_Accesorio] = 'EQUIPO'.
- **Filtro de página (2)**: IF_Equipos[Estado_OK] ≠ 'BAJA'.
- **Filtro de página (3)**: IF_Equipos[arearesponsable] = 2.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Propósito, fuentes, indicadores, visuales, filtros y semáforos completados desde el PBIP; propósito y descripción de visuales del Word (fuente: Word «2 Documentacion Tablero Equipos.docx» / PBIP «Tablero control inventarios»).
