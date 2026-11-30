---
tablero: TABLERO FACTURACION URGENCIAS
pagina: TIEMPO INICIO TRATAMIENTO
nombre_funcional: Tiempo promedio para el inicio del tratamiento por mes, comparado por año
bloque: Histórico
tablas: [CALENDARIO, INGRESOS, INICIO_TRATAMIENTO]
actualizado: 2026-11-30
version: 2
id_pagina: 48a399ba33a185422489
---

# TIEMPO INICIO TRATAMIENTO

## Propósito
Muestra el tiempo promedio, en minutos, para dar inicio al tratamiento de los usuarios, por mes y comparado entre los últimos 3 años. Página oculta; se llega con el botón «INICIO DEL TRATAMIENTO» de INICIO.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX `CALENDAR("2024-01-01",TODAY())`: un día por fila desde 2024-01-01 hasta hoy; filtra las demás tablas por su fecha.
- **INGRESOS**: Consulta SQL en Import a la base DWSES (ADNINGRESO con factura, egreso, usuario del ingreso, usuario de la factura y orden de salida): ingresos desde 2024-01-01 hasta hoy, con estado, anulación y tiempos de cierre.
- **INICIO_TRATAMIENTO**: Consulta SQL en Import a la base DWSES: ingresos desde 2024-01-01 con su primer folio de historia clínica del área de servicio 2 y su primera estancia, y los minutos entre ambos.

## Indicadores
- **Promedio de TIEMPO_INGRESO**: Minutos promedio entre el primer folio de historia clínica (consulta) y el ingreso a la primera estancia. Unidad: minutos. Cálculo: AVERAGE(INICIO_TRATAMIENTO[TIEMPO_INGRESO]).

## Visuales
- **Gráfico de líneas TIEMPO PROMEDIO PARA INICIO DE TRATAMIENTO (MINUTOS)**: Promedio de TIEMPO_INGRESO por mes, una línea por año de CALENDARIO[Date]; filtro: INGRESOS[FECHA_FACTURA] no vacía.
- **Segmentaciones**: Año, Mes y Día de CALENDARIO[Date].
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Ingresos medidos**: Ingresos desde 2024-01-01 con primer folio del área de servicio 2 y con fecha de estancia.

## Observaciones
- **Filtro en otra tabla**: El filtro del gráfico está sobre INGRESOS, que no se relaciona directamente con INICIO_TRATAMIENTO. Por confirmar si es intencional.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, filtros y navegación (fuente: Word «1 Documentacion Tablero Facturación Urgencias - Inicio.docx» / PBIP).
