---
tablero: TABLERO CAPACITACIONES
pagina: GENERAL
nombre_funcional: Capacitaciones y asistentes por área, estrategia, objetivo y tema (por confirmar)
bloque: General
tablas: [Capacitaciones, Estrategia, Asistentes, Tema, TemaEvento, ObjetivoEstrategico, ObjetivoEvento, EstrategiaEvento]
actualizado: 2026-11-30
version: 4
---

# GENERAL

## Propósito
Por sus páginas y tablas, resume las capacitaciones y sus asistentes y las desglosa por área, estrategia, objetivo estratégico y tema. Interpretación por confirmar con el área dueña.

El informe TABLERO CAPACITACIONES del área de trabajo Gestion Clinica usa el modelo semántico «Tablero Capacitaciones» y tiene 8 páginas en Power BI: RESUMEN, DETALLE, ASISTENTES, CAPACITACIONES X AREA, CAPACITACIONES X ESTRATEGIA, CAPACITACIONES X OBJETIVO, CAPACITACIONES X TEMA, CAPACITADOS X ESTRATEGIA. El modelo tiene 8 tablas, 0 medidas, 7 columnas calculadas y 7 relaciones. Páginas visibles: RESUMEN; las demás están ocultas y se recorren con botones.

## Fuentes de datos
- **Capacitaciones**: Tabla del modelo en modo Import, con 18 columnas visibles: Oid, FechaRealizacion, Nombre, Entidad, FechaRegistro, FechaFinalizo, TodoPersonal, GDPNOMBRE, Origen_Capacitador, Perfil_Dirigido, NOMBRE_CAP, CAPACITADOR_OK, ORIGEN_CAP, DIA, DIA_SEMANA, HoraI, HoraF, DURACION_CAP. Columnas calculadas: NOMBRE_CAP, CAPACITADOR_OK, ORIGEN_CAP, DIA, DIA_SEMANA, DURACION_CAP. Qué representa cada fila: un evento de planillausuario.dbo.GE_Evento con TipoEvento = 1, con su dependencia (Gendepend.GDPNOMBRE) y el cargo al que va dirigido (gecargo.carnombre). Origen: consulta SQL sobre planillausuario.dbo.GE_Evento, planillausuario.dbo.gecargo, dgempres10.dbo.Gendepend en la base DWSES (Import).
- **Estrategia**: Tabla del modelo en modo Import, con 4 columnas visibles: Oid, Nombre, NumEstrategia, Activo. Qué representa cada fila: un registro de planillausuario.dbo.GE_Estrategia (consulta `select *`). Origen: consulta SQL sobre planillausuario.dbo.GE_Estrategia en la base DWSES (Import).
- **Asistentes**: Tabla del modelo en modo Import, con 8 columnas visibles: OidEvento, Nombre, Apellido, Cedula, FechaAsistio, FechaRegistro, TIPO_USUARIO, NOMBRE_COMPLETO. Columnas calculadas: NOMBRE_COMPLETO. Qué representa cada fila: un registro de asistencia a un evento (planillausuario.dbo.Ge_AsistenteEvento) con el nombre, apellido y documento del usuario interno (tabla usuario, TipoUsuario 1) o externo (Ge_UsuarioExterno, TipoUsuario 2). Origen: consulta SQL sobre planillausuario.dbo.Ge_AsistenteEvento, planillausuario.dbo.usuario, planillausuario.dbo.Ge_UsuarioExterno en la base DWSES (Import).
- **Tema**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, Nombre, Activo. Qué representa cada fila: un registro de planillausuario.dbo.GE_tema (consulta `select *`). Origen: consulta SQL sobre planillausuario.dbo.GE_tema en la base DWSES (Import).
- **TemaEvento**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, OidEvento, OidTema. Qué representa cada fila: un vínculo entre un evento y un tema, de planillausuario.dbo.GE_temaEvento. Origen: consulta SQL sobre planillausuario.dbo.GE_temaEvento en la base DWSES (Import).
- **ObjetivoEstrategico**: Tabla del modelo en modo Import, con 4 columnas visibles: Oid, Posicion, Objetivo, Estado. Qué representa cada fila: un registro de planillausuario.dbo.Ge_ObjetivoEstrategicoIn (consulta `select *`). Origen: consulta SQL sobre planillausuario.dbo.Ge_ObjetivoEstrategicoIn en la base DWSES (Import).
- **ObjetivoEvento**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, OidEvento, OidObjetivoEstrategico. Qué representa cada fila: un vínculo entre un evento y un objetivo estratégico, de planillausuario.dbo.Ge_ObjetivoEvento. Origen: consulta SQL sobre planillausuario.dbo.Ge_ObjetivoEvento en la base DWSES (Import).
- **EstrategiaEvento**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, OidEvento, OidEstrategia. Qué representa cada fila: un vínculo entre un evento (OidEvento) y una estrategia (OidEstrategia), de planillausuario.dbo.Ge_EstrategiaEvento. Origen: consulta SQL sobre planillausuario.dbo.Ge_EstrategiaEvento en la base DWSES (Import).
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 8 tablas hay 8 en modo Import. Según el PBIP, origen de las tablas: SQL Server, base DWSES. La consulta de cada tabla se resume en el diccionario.

## Reglas de negocio
- **Relaciones del modelo**: Asistentes[OidEvento] -> Capacitaciones[Oid] (filtro en ambos sentidos); Capacitaciones[Oid] -> ObjetivoEvento[Oid] (filtro en ambos sentidos); EstrategiaEvento[OidEstrategia] -> Estrategia[Oid] (filtro en ambos sentidos); EstrategiaEvento[OidEvento] -> Capacitaciones[Oid] (filtro en ambos sentidos); ObjetivoEvento[OidObjetivoEstrategico] -> ObjetivoEstrategico[Oid] (filtro en ambos sentidos); TemaEvento[OidEvento] -> Capacitaciones[Oid] (filtro en ambos sentidos); TemaEvento[OidTema] -> Tema[Oid] (filtro en ambos sentidos)
- **Filtro de todo el informe**: Capacitaciones[FechaRealizacion] >= el segundo de '2023-01-01'.

## Observaciones
- **PBIP del informe**: Los visuales, filtros, segmentadores y la navegación de cada página se tomaron del PBIP del informe (carpeta tableros/Tablero Capacitaciones); el diccionario dice dónde se usa cada medida y columna.
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Las columnas que agrega cada página constan en sus Indicadores y Visuales, tomados del PBIP.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: Asistentes[Apellido], Asistentes[Cedula]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: No hay documento del propietario: todo lo descrito sale del PBIP y de los metadatos del modelo. El significado de negocio marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
- **2026-11-30 · v4**: Actualizado con el PBIP: navegación y relaciones, origen SQL de las tablas, frases de las medidas iguales al diccionario y observaciones sin la marca «Sin PBIP» (fuente: PBIP «Tablero Capacitaciones»).
