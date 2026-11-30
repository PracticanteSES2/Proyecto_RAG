---
tablero: TIEMPOS DE ATENCION SALA TUCAN
pagina: TIEMPO ESTANCIA
nombre_funcional: Tiempo total en urgencias, histórico (Sala Tucán)
bloque: Histórico
tablas: [Calendario, TIEMPO_HOSPI, TIEMPO_URGENCIAS]
actualizado: 2026-11-30
version: 2
id_pagina: e847d05c6d285327e842
---

# TIEMPO ESTANCIA

## Propósito
Muestra la permanencia de los pacientes en urgencias, en horas: el tiempo total desde la admisión hasta la orden de salida y el de los pacientes que se hospitalizan, desde la admisión hasta el cierre de la solicitud de hospitalización. En la versión 1 se llamaba «Tiempo total en urgencias». Se llega desde RESUMEN.

## Fuentes de datos
- **Calendario**: Tabla de fechas DAX, CALENDAR del 01/01/2023 a TODAY(). Alimenta los segmentadores Año, Mes y Día del bloque histórico. Según el PBIP de Sala Tucán: Tabla calculada con DAX: CALENDAR("2023-01-01",TODAY())
- **TIEMPO_HOSPI**: Solicitudes de hospitalización de ingresos desde el 01/01/2024; FECHA es la fecha de admisión; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: OidCatServicio IN (188); ServicioOid IN (1); CAST(AINFECING AS DATE) BETWEEN '2024-01-01' AND CAST(GETDATE() AS DATE); ….
- **TIEMPO_URGENCIAS**: Órdenes de salida desde el 01/01/2024 de pacientes de la unidad URGENCIAS; FECHA es la fecha de la orden; tabla en Import. Según el PBIP de Sala Tucán: Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: AA.Ingreso=B.AINCONSEC; OidCatServicio IN (188); ServicioOid IN (1); ….

## Indicadores
- **Tiempo promedio de estancia en urgencias**: Horas entre la admisión y la orden de salida. AVERAGE(TIEMPO_URGENCIAS[TiempoMinutosSalidaUrgencias]).
- **Tiempo promedio en urgencias de hospitalizados**: Horas entre la admisión y el cierre de la solicitud de hospitalización (SsFechaFin). AVERAGE(TIEMPO_HOSPI[TIEMPO_HOSPI]).

## Visuales
- **Segmentadores de fecha**: Año, Mes y Día sobre la jerarquía de Calendario[FECHA]; filtran cada tabla por su propia FECHA.
- **Tarjetas de estancia**: Tiempo promedio de estancia en urgencias y tiempo promedio en urgencias de pacientes hospitalizados, en horas.
- **Gráfico de líneas por mes**: Dos líneas en horas por año y mes: TIEMPO EN URGENCIAS y TIEMPO EN URGENCIAS PACIENTES HOSPITALIZADOS.
- **Botón de regreso**: Lleva a RESUMEN.
- **Nombres de campos**: Nombres de los campos en el informe: segmentadores de Calendario[FECHA] «Date Año», «Date Mes», «Date Día»; tarjeta «TIEMPO PROMEDIO EN URGENCIAS PACIENTES HOSPITALIZADOS».

## Reglas de negocio
- **Fechas distintas por tabla**: El tiempo total se ubica en el mes de la orden de salida; el de hospitalizados, en el mes de la admisión.

## Observaciones
- **Estancia con historia en facturación**: El tiempo total solo tiene valor cuando facturación recibió la historia antes de la orden de salida y vale 0 si enfermería la entregó después; puede sesgar el promedio. Por confirmar la regla.
- **Horas en columna de minutos**: TiempoMinutosSalidaUrgencias está en horas pese a su nombre.
- **Columna sin uso**: TIEMPO_URGENCIAS[TIEMPO_HOSPI] (admisión a solicitud de hospitalización, en minutos) no se usa en visuales.
- **Copia de Tiempos Urgencias**: El Word de Sala Tucán es copia idéntica (mismo hash) del Word de TABLERO TIEMPOS URGENCIAS y el PBIP tiene las mismas páginas, visuales y medidas; por eso Propósito, Indicadores y Visuales se tomaron de esa documentación. Las Fuentes de datos salen del PBIP de Sala Tucán.
- **Alcance Sala Tucán**: Las consultas del PBIP se limitan a Sala Tucán: camas del subgrupo 37 (HPNSUBGRU = 37) en lugar de 16, área de servicio 166 en lugar de 2 y, en algunas tablas, convenios GDECONFAC 125, 126, 127 y 122. Se quitaron de esta página las reglas copiadas que citaban el alcance de urgencias.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, indicadores, visuales y reglas tomados de TABLERO TIEMPOS URGENCIAS (mismo PBIP y mismo Word) y ajustados al alcance de Sala Tucán (fuente: Word «1 Documentacion Tablero Tiempos Urgencias Sala Tucan- Inicio.docx» / PBIP).
