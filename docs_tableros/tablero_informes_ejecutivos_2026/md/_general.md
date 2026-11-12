---
tablero: INFORMES EJECUTIVOS 2026
pagina: GENERAL
nombre_funcional: Distribución y clasificación de eventos (por confirmar)
bloque: General
tablas: [Eventos, Fechas]
actualizado: 2026-11-12
version: 1
---

# GENERAL

## Propósito
Por sus páginas (DISTRIBUCION Y CLASIFICACION, CONSOLIDADO) y su tabla Eventos, presenta la distribución y la clasificación de eventos; de qué eventos se trata está por confirmar con el área dueña.

El informe INFORMES EJECUTIVOS 2026 del área de trabajo Gestion Clinica usa el modelo semántico «Informes ejecutivos 2026» y tiene 2 páginas en Power BI: DISTRIBUCION Y CLASIFICACION, CONSOLIDADO. El modelo tiene 2 tablas, 2 medidas, 0 columnas calculadas y 1 relación. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **Eventos**: Tabla del modelo en modo Import, con 57 columnas visibles: MES, ID, Usuario Registrador, Consecutivo, Estado, Fecha reporte(AAAA-MM-DD), Fecha del evento(AAAA-MM-DD), Hora de ocurrencia(hh:mm AM/PM), Evento, Localización, Empresa, Unidad, Planes de mejora, Descripción plan de mejora, Análisis del Evento, Tipo de lesión, Categorización de la Lesión, Área corporal, Lateralidad, Región, Accion insegura detectadas en ecopiel, Factores de riesgo intrinsecos, Tipo de Acciones inseguras detectadas de ecopiel, Tipo de variable, Categorización de la variable (Factor Humano - Equipo de trabajo - Individuo), Categorización de la variable (Proceso - tarea), Categorización de la variable (paciente y familia), Categorización de la variable (medio ambiente y entorno hospitalario), Categorización de la variable (equipo - tecnología), Medicamento relacionado con el evento, Nombres, Tipo de documento, Documento de Identidad, Género, Edad, Unidad_1, Clase, Agente, Tipo, Unidad Reportante y 17 más. Guarda las medidas Medida, N. Eventos. Qué representa cada fila: por confirmar.
- **Fechas**: Tabla calculada con DAX en modo Import, con 1 columnas visibles: Date. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 2 tablas hay 2 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Definiciones
- **Medida Medida**: Devuelve siempre vacío (BLANK); no calcula nada. Significado de negocio por confirmar. Medida [Medida] de la tabla Eventos; la fórmula DAX literal está en el diccionario.
- **Medida N. Eventos**: Calcula el conteo de valores distintos de la columna Clase de Eventos. Significado de negocio por confirmar. Medida [N. Eventos] de la tabla Eventos; la fórmula DAX literal está en el diccionario.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Qué se puede consultar**: Constan las 2 medidas del modelo con su fórmula (Definiciones y diccionario) y las tablas, columnas y relaciones. No consta qué medida o columna muestra cada página: por confirmar.
- **Datos personales**: Por su nombre, estas columnas pueden identificar personas: Eventos[Categorización de la variable (paciente y familia)], Eventos[Nombres], Eventos[Tipo de documento], Eventos[Documento de Identidad], Eventos[Seguimiento, Intervención y Registro realizado por el Área de Seguridad del Paciente], Eventos[Otros seguimientos (ejem: accesos vasculares, medico de calidad)], Eventos[Envío Médicos y Coordinaciones], Eventos[Nombre de colaborador]. Sus valores no se documentan ni se deben mostrar.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
