---
tablero: TABLERO DIETAS
pagina: Duplicado de LIQUIDACION DIETAS
nombre_funcional: Detalle de dietas por orden de servicio con conteo de camas (copia oculta)
bloque: Histórico
tablas: [CAMAS, DIETAS, SERVICIO]
actualizado: 2026-11-30
version: 2
id_pagina: 96e0ace7b472e0398776
---

# Duplicado de LIQUIDACION DIETAS

## Propósito
Copia oculta de LIQUIDACION DIETAS construida sobre la tabla DIETAS: detalle por orden de servicio de alimentación con servicio, dieta, convención, turno, cantidad y valor, y una tarjeta con el número de camas. No tiene botón que llegue a ella; su botón regresa a INICIO.

## Fuentes de datos
- **DIETAS**: Consulta SQL a la base DWSES (Import) con el detalle por orden de servicio de alimentación: turno, dieta o alimento adicional, convención, tipo de dieta, servicio, cantidad, valor total, fecha, ingreso y cama. Une dietas liquidadas, alimentos adicionales y las relaciones de dieta 63, 64 y 65; excluye anuladas y toma fechas desde 2024-01-01.
- **CAMAS**: Consulta SQL a la base DWSES (Import) de la dimensión de camas (dim_camas): código, nombre, subgrupo (servicio), ingreso y estado de la cama.
- **SERVICIO**: Consulta SQL a la base DWSES (Import) de la dimensión de unidades (DIM_UNIDAD): código y nombre del servicio.

## Indicadores
- **CANTIDAD**: Número de dietas o alimentos de la orden. Unidad: dietas. Cálculo: SUM(DIETAS[CANTIDAD]).
- **VALOR TOTAL**: Valor de las dietas y adicionales. Unidad: valor monetario. Cálculo: SUM(DIETAS[ValorTotal]).
- **CAMAS**: Número de camas distintas. Unidad: camas. Cálculo: DISTINCTCOUNT(CAMAS[HCACODIGO]) con CAMAS[HCAESTADO] = 2 y servicio distinto de ATENCION DOMICILIARIA.

## Visuales
- **Tabla NOMBRE PACIENTE**: Detalle por paciente: NOMBRE PACIENTE (DIETAS[GPANOMCOM]), SERVICIO (DIETAS[SERVICIO]), TIPO DIETA (DIETAS[Nombre]), CONVENCIÓN (DIETAS[Convencion]), CANTIDAD (SUM(DIETAS[CANTIDAD])), VALOR TOTAL (SUM(DIETAS[ValorTotal])) y TURNO (DIETAS[TURNO]).
- **Tarjeta CAMAS**: Campo: DISTINCTCOUNT(CAMAS[HCACODIGO]). Filtros: CAMAS[HCAESTADO] = 2; SERVICIO[HSUNOMBRE] distinto de «ATENCION DOMICILIARIA».
- **Segmentaciones**: Año, Mes y Día de DIETAS[FechaOrden], DIETAS[TURNO], DIETAS[Nombre], DIETAS[Convencion] y DIETAS[SERVICIO].
- **Botones de navegación**: Un botón lleva a INICIO.

## Observaciones
- **Sin documentación del propietario**: La página no aparece en los Word del tablero; todo sale del PBIP. Por confirmar si está en uso.
- **Datos personales**: La tabla muestra el nombre del paciente (DIETAS[GPANOMCOM]); sus valores no se documentan ni se consultan.
- **Estado de cama 2**: Por confirmar qué estado de cama representa el valor 2 de CAMAS[HCAESTADO]. En TABLERO FACTURACION URGENCIAS el mismo código (HCAESTADO = 2) se usa para las camas ocupadas.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores, visuales, filtros y navegación; la página no está en los Word (fuente: PBIP).
