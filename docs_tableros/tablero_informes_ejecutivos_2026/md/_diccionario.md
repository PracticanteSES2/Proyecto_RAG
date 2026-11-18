---
tablero: INFORMES EJECUTIVOS 2026
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [Eventos, Fechas]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero INFORMES EJECUTIVOS 2026: qué es cada tabla, medida y columna clave del modelo «Informes ejecutivos 2026», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **Eventos**: Tabla del modelo en modo Import, con 57 columnas visibles: MES, ID, Usuario Registrador, Consecutivo, Estado, Fecha reporte(AAAA-MM-DD), Fecha del evento(AAAA-MM-DD), Hora de ocurrencia(hh:mm AM/PM), Evento, Localización, Empresa, Unidad, Planes de mejora, Descripción plan de mejora, Análisis del Evento, Tipo de lesión, Categorización de la Lesión, Área corporal, Lateralidad, Región, Accion insegura detectadas en ecopiel, Factores de riesgo intrinsecos, Tipo de Acciones inseguras detectadas de ecopiel, Tipo de variable, Categorización de la variable (Factor Humano - Equipo de trabajo - Individuo), Categorización de la variable (Proceso - tarea), Categorización de la variable (paciente y familia), Categorización de la variable (medio ambiente y entorno hospitalario), Categorización de la variable (equipo - tecnología), Medicamento relacionado con el evento, Nombres, Tipo de documento, Documento de Identidad, Género, Edad, Unidad_1, Clase, Agente, Tipo, Unidad Reportante y 17 más. Guarda las medidas Medida, N. Eventos. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Accion insegura detectadas en ecopiel, Adjunto, Agente, Análisis del Evento, Archivos, Canal de reporte, Cargo, Categorización de la Lesión y 49 más.
- **Fechas**: Tabla calculada con DAX en modo Import, con 1 columnas visibles: Date. Qué representa cada fila: por confirmar. Origen: tabla calculada con DAX `CALENDARAUTO()` (Import). Granularidad: Por confirmar. Columnas principales: Date.

## Medidas
- **[Medida]**: Medida Medida. Devuelve siempre vacío (BLANK); no calcula nada. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: Eventos. Cálculo: `BLANK()`. Se usa en: Por confirmar.
- **[N. Eventos]**: Medida N. Eventos. Calcula el conteo de valores distintos de la columna Clase de Eventos. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: Eventos. Cálculo: `DISTINCTCOUNT(Eventos[Clase])`. Se usa en: Por confirmar.

## Relaciones
- **Eventos[Fecha del evento(AAAA-MM-DD)] → Fechas[Date]**: Muchos a uno, Fechas filtra a Eventos, activa.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/informes_ejecutivos_2026.
