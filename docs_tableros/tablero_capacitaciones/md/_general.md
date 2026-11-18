---
tablero: TABLERO CAPACITACIONES
pagina: GENERAL
nombre_funcional: Capacitaciones y asistentes por área, estrategia, objetivo y tema (por confirmar)
bloque: General
tablas: [Capacitaciones, Estrategia, Asistentes, Tema, TemaEvento, ObjetivoEstrategico, ObjetivoEvento, EstrategiaEvento]
actualizado: 2026-11-18
version: 3
---

# GENERAL

## Propósito
Por sus páginas y tablas, resume las capacitaciones y sus asistentes y las desglosa por área, estrategia, objetivo estratégico y tema. Interpretación por confirmar con el área dueña.

El informe TABLERO CAPACITACIONES del área de trabajo Gestion Clinica usa el modelo semántico «Tablero Capacitaciones» y tiene 8 páginas en Power BI: RESUMEN, DETALLE, ASISTENTES, CAPACITACIONES X AREA, CAPACITACIONES X ESTRATEGIA, CAPACITACIONES X OBJETIVO, CAPACITACIONES X TEMA, CAPACITADOS X ESTRATEGIA. El modelo tiene 8 tablas, 0 medidas, 7 columnas calculadas y 7 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **Capacitaciones**: Tabla del modelo en modo Import, con 18 columnas visibles: Oid, FechaRealizacion, Nombre, Entidad, FechaRegistro, FechaFinalizo, TodoPersonal, GDPNOMBRE, Origen_Capacitador, Perfil_Dirigido, NOMBRE_CAP, CAPACITADOR_OK, ORIGEN_CAP, DIA, DIA_SEMANA, HoraI, HoraF, DURACION_CAP. Columnas calculadas: NOMBRE_CAP, CAPACITADOR_OK, ORIGEN_CAP, DIA, DIA_SEMANA, DURACION_CAP. Qué representa cada fila: por confirmar.
- **Estrategia**: Tabla del modelo en modo Import, con 4 columnas visibles: Oid, Nombre, NumEstrategia, Activo. Qué representa cada fila: por confirmar.
- **Asistentes**: Tabla del modelo en modo Import, con 8 columnas visibles: OidEvento, Nombre, Apellido, Cedula, FechaAsistio, FechaRegistro, TIPO_USUARIO, NOMBRE_COMPLETO. Columnas calculadas: NOMBRE_COMPLETO. Qué representa cada fila: por confirmar.
- **Tema**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, Nombre, Activo. Qué representa cada fila: por confirmar.
- **TemaEvento**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, OidEvento, OidTema. Qué representa cada fila: por confirmar.
- **ObjetivoEstrategico**: Tabla del modelo en modo Import, con 4 columnas visibles: Oid, Posicion, Objetivo, Estado. Qué representa cada fila: por confirmar.
- **ObjetivoEvento**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, OidEvento, OidObjetivoEstrategico. Qué representa cada fila: por confirmar.
- **EstrategiaEvento**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, OidEvento, OidEstrategia. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 8 tablas hay 8 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Sin medidas**: El modelo no define medidas: no hay indicadores con fórmula que consultar. Solo constan sus tablas, columnas, columnas calculadas y relaciones; las cifras del informe salen de agregaciones hechas en los visuales, que no constan. Por confirmar qué columnas agrega cada página.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: Asistentes[Apellido], Asistentes[Cedula]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
