---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: TIEMPO HOSPI
nombre_funcional: Tiempo para hospitalización, histórico (Sala Tucán)
bloque: Histórico
tablas: [Calendario, HISTORICO_HOSP]
actualizado: 2026-11-30
version: 2
id_pagina: 7ad5946211caf43c7895
---

# TIEMPO HOSPI

## Propósito
Muestra el tiempo promedio, en horas, entre la admisión del paciente en urgencias y la asignación de cama de hospitalización, y su evolución por año y mes desde 2024. Se llega desde RESUMEN.

## Fuentes de datos
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **HISTORICO_HOSP**: Por confirmar. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: OidCatServicio = 188; ServicioOid = 1; FecAsigCama IS NOT NULL; ….

## Indicadores
- **Tiempo promedio para hospitalización**: Horas entre la admisión (AINFECING) y la asignación de cama (FecAsigCama). AVERAGE(HISTORICO_HOSP[TIEMPO_HOSPI]).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran por la fecha de asignación de cama.
- **Tarjeta tiempo para hospitalización**: Tiempo promedio para hospitalización en horas.
- **Gráfico de líneas por mes**: Promedio de HISTORICO_HOSP[TIEMPO_HOSPI] en horas por año y mes.
- **Botón de regreso**: Lleva a RESUMEN.

## Reglas de negocio
- **Intervalo distinto al del día**: Este indicador mide desde la admisión, mientras que HOSPITALIZACION DIA mide desde la solicitud de hospitalización; no son comparables directamente.

## Observaciones
- **Columna en minutos sin uso**: HISTORICO_HOSP[TIEMPO_PARA_HOSPITALIZACION] (solicitud a asignación) está en minutos, a diferencia de la del día, que está en horas; no se usa en visuales.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
