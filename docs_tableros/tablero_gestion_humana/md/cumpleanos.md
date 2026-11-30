---
tablero: TABLERO GESTION HUMANA
pagina: CUMPLEAÑOS
nombre_funcional: Calendario de cumpleaños de los colaboradores del mes actual
bloque: Histórico
tablas: [COLABORADORES]
actualizado: 2026-11-30
version: 2
id_pagina: c397943b890e0511340d
---

# CUMPLEAÑOS

## Propósito
Muestra un calendario con el nombre de los colaboradores en el día del mes en que cumplen años (mes actual). Página oculta en el informe; se llega desde COLABORADORES.

## Fuentes de datos
- **COLABORADORES**: Colaboradores activos (usu_estado = 1) con contrato actual: documento, nombres, cargo, área o servicio, fecha de nacimiento, estado civil, profesión, fecha de ingreso (inicio del contrato) y cantidad de hijos registrados. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: E.ContratoActual IN(1); usu_estado in (1)

## Visuales
- **Visual personalizado (calendarVisual) CUMPLEAÑOS DEL MES**: Campos: FECHA CUMPLEAÑOS (COLABORADORES[FECHA CUMPLEAÑOS]), COLABORADOR (COLABORADORES[NOMBRE_COMPLETO]). Filtros: COLABORADORES[FECHA CUMPLEAÑOS] es el mes actual.
- **Botones de navegación**: Un botón lleva a COLABORADORES.

## Reglas de negocio
- **Filtro de página**: COLABORADORES[usu_estado] = '1'.
- **Filtro de página (2)**: no (COLABORADORES[usu_documento] contiene 'TIC') y COLABORADORES[usu_documento] ≠ ''.
- **Filtro de página (3)**: no (COLABORADORES[NOMBRE_COMPLETO] contiene 'PRACTICANTE') y no (COLABORADORES[NOMBRE_COMPLETO] contiene 'PRUEBA')
- **Filtro de página (4)**: no (COLABORADORES[NOMBRE_COMPLETO] contiene 'TRAZABILIDAD') y no (COLABORADORES[NOMBRE_COMPLETO] contiene 'RONDA')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «2 Documentacion Tablero Detalle Colaboradores.docx» / PBIP).
