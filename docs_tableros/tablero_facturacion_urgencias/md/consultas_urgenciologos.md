---
tablero: TABLERO FACTURACION URGENCIAS
pagina: CONSULTAS URGENCIOLOGOS
nombre_funcional: Consultas y procedimientos de urgenciólogos por mes
bloque: Histórico
tablas: [CALENDARIO, CONSULTAS_URGENCIOLOGOS]
actualizado: 2026-11-30
version: 2
id_pagina: cedfad8cd29611dbc820
---

# CONSULTAS URGENCIOLOGOS

## Propósito
Muestra cuántas consultas y procedimientos registraron los urgenciólogos por mes y por médico, desde 2025. Página oculta; se llega con el botón «CONSULTAS URGENCIOLOGIA» de INICIO.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX `CALENDAR("2024-01-01",TODAY())`: un día por fila desde 2024-01-01 hasta hoy; filtra las demás tablas por su fecha.
- **CONSULTAS_URGENCIOLOGOS**: Consulta SQL en Import a la base DWSES: folios de historia clínica de 6 médicos (por código) desde 2025-01-01 con tipos de historia 6, 80 y 81, clasificados como consulta o procedimiento.

## Indicadores
- **Recuento de AINCONSEC**: Número de folios (consultas o procedimientos) registrados. Unidad: folios. Cálculo: COUNT(CONSULTAS_URGENCIOLOGOS[AINCONSEC]).

## Visuales
- **Gráfico de líneas TIEMPO PROMEDIO PARA CIERRE FACTURA (DÍAS)**: Recuento de AINCONSEC por año y mes de CALENDARIO[Date], una línea por TIPO_CONSULTA; filtro: TIPO_CONSULTA no vacío.
- **Matriz TIPO_CONSULTA**: Recuento de AINCONSEC por TIPO_CONSULTA y URGENCIOLOGO (GMENOMCOM); filtro: TIPO_CONSULTA no vacío.
- **Segmentaciones**: Año, Mes y Día de CALENDARIO[Date].
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Tipo de consulta**: CONSULTA si el tipo de historia es INSTITUCIONAL y PROCEDIMIENTO si es NOTA PROCEDIMIENTO; los demás quedan vacíos y se excluyen de los visuales.
- **Médicos incluidos**: Solo los 6 médicos cuyos códigos están en la consulta SQL, desde 2025-01-01.

## Observaciones
- **Título heredado**: El gráfico de líneas se titula «TIEMPO PROMEDIO PARA CIERRE FACTURA (DÍAS)», pero muestra el conteo de consultas y procedimientos; el título parece copiado de otra página.
- **Sin documentación del propietario**: La página no está en el Word ni en el catálogo de páginas publicado; todo sale del PBIP local.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Página creada desde el PBIP local (no está en el Word ni en el catálogo publicado): propósito, fuente, indicador, visuales y reglas (fuente: PBIP).
