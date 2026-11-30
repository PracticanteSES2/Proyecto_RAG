---
tablero: SES TE DA MAS
pagina: DETALLE CONSUMOS
nombre_funcional: Detalle de consumos de los afiliados de SES TE DA MAS
bloque: Histórico
tablas: [CALENDARIO, CONSUMOS, Transactions, UserMemberships]
actualizado: 2026-11-30
version: 2
id_pagina: b123377572da7e0d3821
---

# DETALLE CONSUMOS

## Propósito
Detalla los servicios consumidos por los usuarios del programa: total consumido, consumo promedio por afiliado, pacientes que han usado la membresía y recaudo por paciente y servicio, con segmentadores de año y mes. Página oculta en el informe; se llega desde CONSOLIDADO.

## Fuentes de datos
- **CALENDARIO**: Calendario diario del 01/06/2026 a hoy (CALENDAR); guarda las medidas TOTAL_RECAUDADO y Promedio Consumo Activos. Tabla calculada con DAX: CALENDAR("2026-06-01",TODAY())
- **CONSUMOS**: Servicios prestados (SLNSERPRO) del contrato con código SES01 con su CUPS, paciente, fecha y valor (VR_ENTIDAD = SERVALPRO); excluye órdenes de servicio con estado 2. Tabla en Import con consulta SQL a la base DGEMPRES10. Condiciones SQL: GENDETCON.GDECODIGO = 'SES01'; SLNORDSER.SOSESTADO != '2'.
- **Transactions**: Transacciones de pago con valor en centavos (AmountInCents), moneda, estado, ítem, usuario y membresía; tabla dbo.Transactions de la base AppSESHUC. Tabla en Import con origen Sql.Database.
- **UserMemberships**: Membresías de los usuarios con estado (Status), transacción de pago y fechas de activación y cancelación; Fecha es la fecha de ActivatedAt; tabla dbo.UserMemberships de la base AppSESHUC. Tabla en Import con origen Sql.Database.

## Indicadores
- **TOTAL CONSUMOS**: Valor de los servicios consumidos (sin la afiliación a la membresía). Unidad: valor monetario. Cálculo: SUM(CONSUMOS[VR_ENTIDAD])
- **CONSUMO PROMEDIO POR AFILIADO**: Consumo promedio por paciente (medida [Promedio Consumo Activos]). Unidad: valor monetario con formato $ por paciente. Cálculo: CALENDARIO[Promedio Consumo Activos]; medida: AVERAGEX( VALUES(CONSUMOS[PACNUMDOC]), CALCULATE(SUM(CONSUMOS[VR_ENTIDAD])) )
- **PACIENTES QUE HAN USADO LA MEMBRESIA**: Pacientes distintos (por documento) con al menos un servicio consumido. Unidad: pacientes. Cálculo: DISTINCTCOUNT(CONSUMOS[PACNUMDOC])
- **USOS**: Servicios consumidos: filas de CONSUMOS. Unidad: servicios. Cálculo: COUNT(CONSUMOS[PACNUMDOC])

## Visuales
- **Tarjeta TOTAL CONSUMOS**: Campos: TOTAL CONSUMOS (SUM(CONSUMOS[VR_ENTIDAD])). Filtros: UserMemberships[Status] = 'active'; CONSUMOS[SIPDESCUP] ≠ 'AFILIACIÓN MEMBRESIA SES TE DA MAS'.
- **Tarjeta CONSUMO PROMEDIO POR AFILIADO**: Campos: CONSUMO PROMEDIO POR AFILIADO (CALENDARIO[Promedio Consumo Activos]). Filtros: UserMemberships[Status] = 'active'; CONSUMOS[SIPDESCUP] ≠ 'AFILIACIÓN MEMBRESIA SES TE DA MAS'.
- **Tarjeta PACIENTES QUE HAN USADO LA MEMBRESIA**: Campos: PACIENTES QUE HAN USADO LA MEMBRESIA (DISTINCTCOUNT(CONSUMOS[PACNUMDOC])). Filtros: UserMemberships[Status] = 'active'; CONSUMOS[SIPDESCUP] ≠ 'AFILIACIÓN MEMBRESIA SES TE DA MAS'.
- **Tabla RECAUDO POR SERVICIOS UTILIZADOS**: Campos: ID Afiliado (CONSUMOS[PACNUMDOC]), PACIENTE (CONSUMOS[GPANOMCOM]), USOS (COUNT(CONSUMOS[PACNUMDOC])), SERVICIO (CONSUMOS[SIPDESCUP]), RECAUDO (SUM(CONSUMOS[VR_ENTIDAD])), (UserMemberships[Id]). Filtros: CONSUMOS[SIPDESCUP] ≠ 'AFILIACIÓN MEMBRESIA SES TE DA MAS'.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año) y CALENDARIO[Date] (Mes)
- **Botones de navegación**: Un botón lleva a CONSOLIDADO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).
- **Relación de fechas de consumos**: La relación CONSUMOS[FECHA] → CALENDARIO[Date] está inactiva: por confirmar si los segmentadores de año y mes filtran los consumos por su fecha.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero SES TE DA MAS.docx» / PBIP).
