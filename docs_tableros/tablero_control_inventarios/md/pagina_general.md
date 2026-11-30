---
tablero: TABLERO CONTROL INVENTARIOS
pagina: PÁGINA GENERAL
nombre_funcional: Panel de administración de activos tecnológicos
bloque: Histórico
tablas: [IF_Accesorios, IF_Equipos, IF_MarcaEquipo, IF_PropietarioEquipo, IF_TipoEquipo]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection
pagina_pbip: GENERAL
---

# PÁGINA GENERAL

## Propósito
Página de inicio del tablero: panel de administración de activos tecnológicos para controlar el inventario de equipos, accesorios y software de la institución, del que depende buena parte de la operación asistencial. Muestra el conteo actual de cada uno y su distribución por tipo y marca, y lleva con botones a cada sección. Página visible del informe; se llega desde EQUIPOS, ACCESORIOS, SOFTWARE, MANTENIMIENTO EQUIPOS, MANTENIMIENTO ACCESORIOS, GARANTIA EQUIPOS, GARANTIA ACCESORIOS, PRESTAMO EQUIPOS, PRESTAMO ACCESORIOS y HISTORIAL.

## Fuentes de datos
- **IF_Accesorios**: Accesorios y software del inventario (consulta a planillausuario.dbo.IF_equipos unida consigo misma para traer el serial del equipo asociado, serial_acc, y con planillausuario.dbo.Usuario para el encargado de sistemas, según el Word). Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: B.oid IS NOT NULL.
- **IF_Equipos**: Equipos tecnológicos del inventario (consulta a planillausuario.dbo.IF_equipos, según el Word): ubicación, servicio, área responsable, marca, tipo, serial, estado, bodega, propietario, nombre del equipo, usuario de directorio activo y fecha del último mantenimiento (la fecha 1900-01-01 se carga vacía). Tabla en Import con consulta SQL a la base DWSES.
- **IF_MarcaEquipo**: Catálogo de marcas (consulta `select * from planillausuario.dbo.IF_MarcaEquipo`, según el Word). Tabla en Import con consulta SQL a la base DWSES.
- **IF_PropietarioEquipo**: Catálogo de propietarios de los elementos del inventario (se relaciona con IF_Equipos[OidPropietario] e IF_Accesorios[OIDPROPIETARIO]); el Word no trae su consulta. Tabla en Import con consulta SQL a la base DWSES.
- **IF_TipoEquipo**: Catálogo de tipos de equipo (consulta `select * from planillausuario.dbo.IF_TipoEquipo`, según el Word); su columna Accesorio separa equipo (0), accesorio (1) y software (2). Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **CANTIDAD EQUIPOS**: Cantidad de equipos registrados en la institución, en número de equipos (oid distintos de IF_Equipos). Cálculo: DISTINCTCOUNT(IF_Equipos[oid]).
- **CANTIDAD ACCESORIOS**: Cantidad de accesorios registrados, en número de accesorios (oid distintos de IF_Accesorios de tipo accesorio). Cálculo: DISTINCTCOUNT(IF_Accesorios[oid]).

## Visuales
- **Tarjeta CANTIDAD EQUIPOS**: Conteo actual de equipos registrados. Campos: CANTIDAD EQUIPOS (DISTINCTCOUNT(IF_Equipos[oid])). Filtros: IF_TipoEquipo[Accesorio] = 0; IF_TipoEquipo[Es_Accesorio] = 'EQUIPO'; IF_Equipos[Estado_OK] ≠ 'BAJA'; IF_Equipos[arearesponsable] = 2.
- **Tarjeta CANTIDAD ACCESORIOS**: Conteo actual de accesorios registrados. Campos: CANTIDAD ACCESORIOS (DISTINCTCOUNT(IF_Accesorios[oid])). Filtros: IF_TipoEquipo[Accesorio] = 1; IF_Accesorios[Estado_OK_ACC] ≠ 'BAJA'.
- **Tarjeta CANTIDAD SOFTWARE**: Conteo actual de software registrado. Campos: CANTIDAD SOFTWARE (DISTINCTCOUNT(IF_Accesorios[oid])). Filtros: IF_TipoEquipo[Accesorio] = 2; IF_Accesorios[Estado_OK_ACC] ≠ 'BAJA'.
- **Gráfico de barras agrupadas EQUIPOS**: Conteo de equipos por tipo. Campos: TIPO (IF_TipoEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Equipos[oid])). Filtros: IF_TipoEquipo[Nombre] no está vacío; IF_TipoEquipo[Accesorio] = 0; IF_Equipos[Estado_OK] ≠ 'BAJA'; IF_Equipos[arearesponsable] = 2.
- **Gráfico de barras agrupadas CANTIDAD por MARCA (EQUIPOS)**: Conteo de equipos por marca. Campos: MARCA (IF_MarcaEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Equipos[oid])). Filtros: IF_MarcaEquipo[Nombre] no está vacío; IF_TipoEquipo[Accesorio] = 0; IF_Equipos[Estado_OK] ≠ 'BAJA'; IF_Equipos[arearesponsable] = 2.
- **Gráfico de barras agrupadas ACCESORIOS Y SOFTWARE**: Conteo de accesorios y software por tipo. Campos: TIPO (IF_TipoEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Accesorios[oid])). Filtros: IF_TipoEquipo[Accesorio] en (1, 2); IF_Accesorios[Estado_OK_ACC] ≠ 'BAJA'; IF_Accesorios[arearesponsable] = 2.
- **Gráfico de barras agrupadas CANTIDAD por MARCA (ACCESORIOS Y SOFTWARE)**: Conteo de accesorios y software por marca. Campos: MARCA (IF_MarcaEquipo[Nombre]), CANTIDAD (DISTINCTCOUNT(IF_Accesorios[oid])). Filtros: IF_TipoEquipo[Accesorio] en (1, 2); IF_Accesorios[Estado_OK_ACC] ≠ 'BAJA'; IF_Accesorios[arearesponsable] = 2.
- **Segmentaciones**: Casillas de selección que segmentan la información. Filtran la página por IF_TipoEquipo[Es_Accesorio] y IF_PropietarioEquipo[Nombre].
- **Botones de navegación**: Cada botón lleva a la página que nombra. «EQUIPOS» lleva a EQUIPOS, «ACCESORIOS» lleva a ACCESORIOS, «SOFTWARE» lleva a SOFTWARE, «MANTENIMIENTO» lleva a MANTENIMIENTO EQUIPOS, «GARANTÍAS» lleva a GARANTIA EQUIPOS, «PRÉSTAMOS» lleva a PRESTAMO EQUIPOS y «HISTORIAL EQUIPOS» lleva a HISTORIAL.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.
- **Nombre en Power BI**: En Power BI la página se llama «GENERAL»; aquí se nombra PÁGINA GENERAL para no confundirla con la descripción general del tablero ni con otra página.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Propósito, fuentes, indicadores, visuales, filtros y semáforos completados desde el PBIP; propósito y descripción de visuales del Word (fuente: Word «1 Documentacion Tablero Control Inventarios - Inicio.docx» / PBIP «Tablero control inventarios»).
