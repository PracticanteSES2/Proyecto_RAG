---
tablero: TABLERO CAPACITACIONES
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [Asistentes, Capacitaciones, Estrategia, EstrategiaEvento, ObjetivoEstrategico, ObjetivoEvento, Tema, TemaEvento]
actualizado: 2026-11-30
version: 3
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO CAPACITACIONES: qué es cada tabla, medida y columna clave del modelo «Tablero Capacitaciones», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **Asistentes**: Tabla del modelo en modo Import, con 8 columnas visibles: OidEvento, Nombre, Apellido, Cedula, FechaAsistio, FechaRegistro, TIPO_USUARIO, NOMBRE_COMPLETO. Columnas calculadas: NOMBRE_COMPLETO. Qué representa cada fila: un registro de asistencia a un evento (planillausuario.dbo.Ge_AsistenteEvento) con el nombre, apellido y documento del usuario interno (tabla usuario, TipoUsuario 1) o externo (Ge_UsuarioExterno, TipoUsuario 2). Origen: consulta SQL sobre planillausuario.dbo.Ge_AsistenteEvento, planillausuario.dbo.usuario, planillausuario.dbo.Ge_UsuarioExterno en la base DWSES (Import). Granularidad: una fila por registro de Ge_AsistenteEvento. Columnas principales: Apellido, Cedula, FechaAsistio, FechaRegistro, Nombre, NOMBRE_COMPLETO, OidEvento, TIPO_USUARIO.
- **Capacitaciones**: Tabla del modelo en modo Import, con 18 columnas visibles: Oid, FechaRealizacion, Nombre, Entidad, FechaRegistro, FechaFinalizo, TodoPersonal, GDPNOMBRE, Origen_Capacitador, Perfil_Dirigido, NOMBRE_CAP, CAPACITADOR_OK, ORIGEN_CAP, DIA, DIA_SEMANA, HoraI, HoraF, DURACION_CAP. Columnas calculadas: NOMBRE_CAP, CAPACITADOR_OK, ORIGEN_CAP, DIA, DIA_SEMANA, DURACION_CAP. Qué representa cada fila: un evento de planillausuario.dbo.GE_Evento con TipoEvento = 1, con su dependencia (Gendepend.GDPNOMBRE) y el cargo al que va dirigido (gecargo.carnombre). Origen: consulta SQL sobre planillausuario.dbo.GE_Evento, planillausuario.dbo.gecargo, dgempres10.dbo.Gendepend en la base DWSES (Import). Granularidad: una fila por evento (Oid). Columnas principales: CAPACITADOR_OK, DIA, DIA_SEMANA, DURACION_CAP, Entidad, FechaFinalizo, FechaRealizacion, FechaRegistro y 10 más.
- **Estrategia**: Tabla del modelo en modo Import, con 4 columnas visibles: Oid, Nombre, NumEstrategia, Activo. Qué representa cada fila: un registro de planillausuario.dbo.GE_Estrategia (consulta `select *`). Origen: consulta SQL sobre planillausuario.dbo.GE_Estrategia en la base DWSES (Import). Granularidad: una fila por estrategia (Oid). Columnas principales: Activo, Nombre, NumEstrategia, Oid.
- **EstrategiaEvento**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, OidEvento, OidEstrategia. Qué representa cada fila: un vínculo entre un evento (OidEvento) y una estrategia (OidEstrategia), de planillausuario.dbo.Ge_EstrategiaEvento. Origen: consulta SQL sobre planillausuario.dbo.Ge_EstrategiaEvento en la base DWSES (Import). Granularidad: una fila por par evento-estrategia. Columnas principales: Oid, OidEstrategia, OidEvento.
- **ObjetivoEstrategico**: Tabla del modelo en modo Import, con 4 columnas visibles: Oid, Posicion, Objetivo, Estado. Qué representa cada fila: un registro de planillausuario.dbo.Ge_ObjetivoEstrategicoIn (consulta `select *`). Origen: consulta SQL sobre planillausuario.dbo.Ge_ObjetivoEstrategicoIn en la base DWSES (Import). Granularidad: una fila por objetivo (Oid). Columnas principales: Estado, Objetivo, Oid, Posicion.
- **ObjetivoEvento**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, OidEvento, OidObjetivoEstrategico. Qué representa cada fila: un vínculo entre un evento y un objetivo estratégico, de planillausuario.dbo.Ge_ObjetivoEvento. Origen: consulta SQL sobre planillausuario.dbo.Ge_ObjetivoEvento en la base DWSES (Import). Granularidad: una fila por par evento-objetivo. Columnas principales: Oid, OidEvento, OidObjetivoEstrategico.
- **Tema**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, Nombre, Activo. Qué representa cada fila: un registro de planillausuario.dbo.GE_tema (consulta `select *`). Origen: consulta SQL sobre planillausuario.dbo.GE_tema en la base DWSES (Import). Granularidad: una fila por tema (Oid). Columnas principales: Activo, Nombre, Oid.
- **TemaEvento**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, OidEvento, OidTema. Qué representa cada fila: un vínculo entre un evento y un tema, de planillausuario.dbo.GE_temaEvento. Origen: consulta SQL sobre planillausuario.dbo.GE_temaEvento en la base DWSES (Import). Granularidad: una fila por par evento-tema. Columnas principales: Oid, OidEvento, OidTema.

## Columnas calculadas
- **Asistentes[NOMBRE_COMPLETO]**: Nombre y apellido del asistente unidos con un espacio y en mayúsculas. Tipo: texto. Cálculo: `UPPER(CONCATENATE(Asistentes[Nombre],CONCATENATE(" ",Asistentes[Apellido])))`. Se usa en: ASISTENTES › Tabla «NOMBRE».
- **Capacitaciones[CAPACITADOR_OK]**: Capacitaciones[Entidad] en mayúsculas; en la consulta SQL, toda entidad que contiene «SES» o «S.E.S» queda como «SES HUC». En DETALLE se rotula «ENTIDAD». Tipo: texto. Cálculo: `UPPER(Capacitaciones[Entidad])`. Se usa en: DETALLE › Tabla «NOMBRE».
- **Capacitaciones[DIA]**: Número del día de la semana de Capacitaciones[FechaRealizacion], con lunes = 1 y domingo = 7 (WEEKDAY tipo 2). Tipo: entero. Cálculo: `WEEKDAY(Capacitaciones[FechaRealizacion],2)`. Se usa en: no aparece en visuales ni filtros del informe.
- **Capacitaciones[DIA_SEMANA]**: Texto «1. LUNES» cuando Capacitaciones[DIA] = 1; los demás días quedan vacíos porque el IF no tiene más ramas. Tipo: texto. Cálculo: `IF(Capacitaciones[DIA]=1,"1. LUNES")`. Se usa en: no aparece en visuales ni filtros del informe.
- **Capacitaciones[DURACION_CAP]**: Horas enteras entre Capacitaciones[HoraI] y Capacitaciones[HoraF] (DATEDIFF en horas). Tipo: entero. Cálculo: `DATEDIFF(Capacitaciones[HoraI],Capacitaciones[HoraF],HOUR)`. Se usa en: no aparece en visuales ni filtros del informe.
- **Capacitaciones[NOMBRE_CAP]**: Capacitaciones[Nombre] en mayúsculas; en DETALLE y ASISTENTES se rotula «NOMBRE» o «CAPACITACIÓN». Tipo: texto. Cálculo: `UPPER(Capacitaciones[Nombre])`. Se usa en: DETALLE › Tabla «NOMBRE»; ASISTENTES › Tabla «NOMBRE».
- **Capacitaciones[ORIGEN_CAP]**: Capacitaciones[Origen_Capacitador] en mayúsculas: INTERNO (OrigenCapacitador 1) o EXTERNO (OrigenCapacitador 2) según la consulta SQL; en DETALLE se rotula «ORIGEN». Tipo: texto. Cálculo: `UPPER(Capacitaciones[Origen_Capacitador])`. Se usa en: DETALLE › Tabla «NOMBRE».

## Columnas clave
- **Asistentes[Cedula]**: Documento del asistente: usu_documento del usuario interno o Documento del usuario externo (consulta SQL); se cuenta con DISTINCTCOUNT para obtener personas capacitadas. Sus valores no se documentan (dato personal). Tipo: texto. Valores: no se documentan (dato personal). Se usa en: RESUMEN › Gráfico circular «TIPO PERSONA»; RESUMEN › Tarjeta «COLABORADORES CAPACITADOS»; RESUMEN › Tarjeta «EXTERNOS CAPACITADOS»; DETALLE › Tabla «NOMBRE»; ASISTENTES › Tarjeta «COLABORADORES CAPACITADOS»; ASISTENTES › Tarjeta «EXTERNOS CAPACITADOS» y 3 más.
- **Asistentes[Nombre]**: Nombre del asistente: usu_nombres del usuario interno o Nombre del usuario externo (consulta SQL). Sus valores no se documentan (dato personal). Tipo: texto. Valores: no se documentan (dato personal). Se usa en: ASISTENTES › Tabla «NOMBRE».
- **Asistentes[TIPO_USUARIO]**: Tipo de asistente según la consulta SQL: INTERNO si TipoUsuario = 1 (usuario de planillausuario) y EXTERNO si TipoUsuario = 2 (Ge_UsuarioExterno). Las tarjetas COLABORADORES CAPACITADOS y EXTERNOS CAPACITADOS filtran por este valor. Tipo: texto. Valores: INTERNO, EXTERNO. Se usa en: RESUMEN › Gráfico circular «TIPO PERSONA»; RESUMEN › Tarjeta «COLABORADORES CAPACITADOS»; RESUMEN › Tarjeta «EXTERNOS CAPACITADOS»; ASISTENTES › Tarjeta «COLABORADORES CAPACITADOS»; ASISTENTES › Tarjeta «EXTERNOS CAPACITADOS».
- **Capacitaciones[FechaRealizacion]**: Fecha de realización del evento en GE_Evento; alimenta los segmentadores de año, mes y día de todas las páginas. Tipo: fecha. Se usa en: TODO EL INFORME › Filtro del informe; RESUMEN › Segmentación de Capacitaciones[FechaRealizacion] (Año); RESUMEN › Segmentación de Capacitaciones[FechaRealizacion] (Mes); RESUMEN › Segmentación de Capacitaciones[FechaRealizacion] (Día); DETALLE › Segmentación de Capacitaciones[FechaRealizacion] (Año); DETALLE › Segmentación de Capacitaciones[FechaRealizacion] (Mes) y 21 más.
- **Capacitaciones[GDPNOMBRE]**: Nombre de la dependencia (dgempres10.dbo.Gendepend.GDPNOMBRE) del evento; en RESUMEN y CAPACITACIONES X AREA se rotula «ÁREA». Tipo: texto. Valores: Por confirmar. Se usa en: RESUMEN › Gráfico de columnas agrupadas «ÁREA»; CAPACITACIONES X AREA › Gráfico de barras agrupadas «ÁREA»; CAPACITACIONES X ESTRATEGIA › Embudo «ESTRATEGIA»; CAPACITADOS X ESTRATEGIA › Embudo «ESTRATEGIA».
- **Capacitaciones[Oid]**: Identificador del evento (GE_Evento.Oid); DISTINCTCOUNT de esta columna es el total de capacitaciones. Tipo: entero. Se usa en: RESUMEN › Tarjeta «TOTAL DE CAPACITACIONES»; RESUMEN › Gráfico de columnas agrupadas «ÁREA»; DETALLE › Tarjeta «TOTAL DE CAPACITACIONES»; CAPACITACIONES X AREA › Gráfico de barras agrupadas «ÁREA»; CAPACITACIONES X ESTRATEGIA › Embudo «ESTRATEGIA»; CAPACITACIONES X OBJETIVO › Embudo «OBJETIVO» y 1 más.
- **Estrategia[Nombre]**: Nombre de la estrategia (GE_Estrategia); eje del embudo ESTRATEGIA. Tipo: texto. Valores: Por confirmar. Se usa en: CAPACITACIONES X ESTRATEGIA › Embudo «ESTRATEGIA»; CAPACITADOS X ESTRATEGIA › Embudo «ESTRATEGIA».
- **ObjetivoEstrategico[Objetivo]**: Texto del objetivo estratégico (Ge_ObjetivoEstrategicoIn); eje del embudo OBJETIVO. Tipo: texto. Valores: Por confirmar. Se usa en: CAPACITACIONES X OBJETIVO › Embudo «OBJETIVO».
- **Tema[Nombre]**: Nombre del tema (GE_tema); eje del embudo TEMA. Tipo: texto. Valores: Por confirmar. Se usa en: CAPACITACIONES X TEMA › Embudo «TEMA».

## Relaciones
- **Capacitaciones[Oid] → ObjetivoEvento[Oid]**: Uno a uno, filtro en ambos sentidos entre Capacitaciones y ObjetivoEvento, activa.
- **Asistentes[OidEvento] → Capacitaciones[Oid]**: Muchos a uno, filtro en ambos sentidos entre Asistentes y Capacitaciones, activa.
- **TemaEvento[OidTema] → Tema[Oid]**: Muchos a uno, filtro en ambos sentidos entre TemaEvento y Tema, activa.
- **TemaEvento[OidEvento] → Capacitaciones[Oid]**: Muchos a uno, filtro en ambos sentidos entre TemaEvento y Capacitaciones, activa.
- **ObjetivoEvento[OidObjetivoEstrategico] → ObjetivoEstrategico[Oid]**: Muchos a uno, filtro en ambos sentidos entre ObjetivoEvento y ObjetivoEstrategico, activa.
- **EstrategiaEvento[OidEvento] → Capacitaciones[Oid]**: Muchos a uno, filtro en ambos sentidos entre EstrategiaEvento y Capacitaciones, activa.
- **EstrategiaEvento[OidEstrategia] → Estrategia[Oid]**: Muchos a uno, filtro en ambos sentidos entre EstrategiaEvento y Estrategia, activa.

## Observaciones
- **DIA_SEMANA incompleta**: Capacitaciones[DIA_SEMANA] solo asigna «1. LUNES»; los demás días quedan vacíos. Por confirmar si la fórmula está incompleta.

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_capacitaciones.
- **2026-11-30 · v2**: Esqueleto actualizado con el modelo: 9 entradas nuevas y 0 obsoletas.
- **2026-11-30 · v3**: Se completaron desde el PBIP 26 entradas: dónde se usa cada medida y columna, unidades con evidencia (formato o DATEDIFF), origen SQL de las tablas y lo que calculan las columnas derivadas; el significado de negocio sigue por confirmar (fuente: PBIP «Tablero Capacitaciones»).
