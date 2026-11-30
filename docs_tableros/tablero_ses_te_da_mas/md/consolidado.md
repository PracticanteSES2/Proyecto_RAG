---
tablero: SES TE DA MAS
pagina: CONSOLIDADO
nombre_funcional: Consolidado de membresías, afiliados y recaudo del programa SES TE DA MAS
bloque: Histórico
tablas: [Affiliates, CALENDARIO, CONSUMOS, Transactions, UserMemberships]
actualizado: 2026-11-30
version: 2
id_pagina: d5952efead657315607f
---

# CONSOLIDADO

## Propósito
Resume el programa de membresías SES TE DA MAS: membresías vendidas, titulares, beneficiarios y total de afiliados, recaudo por afiliaciones y por servicios utilizados y cantidad de usuarios por membresía, con segmentadores de año y mes. Página visible del informe; se llega desde DETALLE MEMBRESIAS y DETALLE CONSUMOS.

## Fuentes de datos
- **Affiliates**: Afiliados de cada membresía (titulares y beneficiarios) con su tipo, fecha, vigencia y estado de afiliación; tabla dbo.Affiliates de la base AppSESHUC. Tabla en Import con origen Sql.Database.
- **CALENDARIO**: Calendario diario del 01/06/2026 a hoy (CALENDAR); guarda las medidas TOTAL_RECAUDADO y Promedio Consumo Activos. Tabla calculada con DAX: CALENDAR("2026-06-01",TODAY())
- **CONSUMOS**: Servicios prestados (SLNSERPRO) del contrato con código SES01 con su CUPS, paciente, fecha y valor (VR_ENTIDAD = SERVALPRO); excluye órdenes de servicio con estado 2. Tabla en Import con consulta SQL a la base DGEMPRES10. Condiciones SQL: GENDETCON.GDECODIGO = 'SES01'; SLNORDSER.SOSESTADO != '2'.
- **Transactions**: Transacciones de pago con valor en centavos (AmountInCents), moneda, estado, ítem, usuario y membresía; tabla dbo.Transactions de la base AppSESHUC. Tabla en Import con origen Sql.Database.
- **UserMemberships**: Membresías de los usuarios con estado (Status), transacción de pago y fechas de activación y cancelación; Fecha es la fecha de ActivatedAt; tabla dbo.UserMemberships de la base AppSESHUC. Tabla en Import con origen Sql.Database.

## Indicadores
- **Membresias Vendidas**: Membresías distintas (UserMemberships[Id]) con membresía y afiliación activas. Unidad: membresías. Cálculo: DISTINCTCOUNT(UserMemberships[Id])
- **Titulares**: Afiliados de tipo titular (cuenta las filas de Affiliates[Tipo]; la tarjeta filtra Tipo = Titular y membresía activa). Unidad: afiliados. Cálculo: COUNT(Affiliates[Tipo]); Affiliates[Tipo] es una columna calculada: IF(Affiliates[Type]="Holder","Titular",IF(Affiliates[Type]="Beneficiary","Beneficiario"))
- **VALOR RECAUDADO POR AFILIACIONES**: Valor de las transacciones de pago de membresías activas. Unidad: valor monetario. Cálculo: SUM(Transactions[VALOR_REAL]); Transactions[VALOR_REAL] es una columna calculada: Transactions[AmountInCents]/100.
- **USOS**: Servicios consumidos: filas de CONSUMOS (cada servicio prestado cuenta una vez). Unidad: servicios. Cálculo: COUNT(CONSUMOS[PACNUMDOC])
- **RECAUDO**: Valor de los servicios consumidos. Unidad: valor monetario. Cálculo: SUM(CONSUMOS[VR_ENTIDAD])
- **Membresias**: Membresías distintas de los afiliados (UserMembershipId). Unidad: membresías. Cálculo: DISTINCTCOUNT(Affiliates[UserMembershipId])
- **TOTAL_RECAUDADO**: Recaudo total: servicios consumidos más transacciones de afiliación (medida [TOTAL_RECAUDADO]). Unidad: valor monetario con formato $. Cálculo: CALENDARIO[TOTAL_RECAUDADO]; medida: SUM(CONSUMOS[VR_ENTIDAD])+SUM(Transactions[VALOR_REAL])

## Visuales
- **Tarjeta Membresias Vendidas**: Campos: Membresias Vendidas (DISTINCTCOUNT(UserMemberships[Id])). Filtros: UserMemberships[Status] = 'active'; Affiliates[AffiliationStatus] = 'active'.
- **Tarjeta Titulares**: Campos: Titulares (COUNT(Affiliates[Tipo])). Filtros: Affiliates[Tipo] = 'Titular'; UserMemberships[Status] = 'active'.
- **Tarjeta Beneficiarios**: Campos: Beneficiarios (COUNT(Affiliates[Tipo])). Filtros: Affiliates[Tipo] = 'Beneficiario'; UserMemberships[Status] = 'active'.
- **Tarjeta Total Afiliados**: Campos: Total Afiliados (COUNT(Affiliates[Tipo])). Filtros: UserMemberships[Status] = 'active'.
- **Tarjeta VALOR RECAUDADO POR AFILIACIONES**: Campos: VALOR RECAUDADO POR AFILIACIONES (SUM(Transactions[VALOR_REAL])). Filtros: UserMemberships[Status] = 'active'.
- **Tabla RECAUDO POR SERVICIOS UTILIZADOS**: Campos: USOS (COUNT(CONSUMOS[PACNUMDOC])), SERVICIO (CONSUMOS[SIPDESCUP]), RECAUDO (SUM(CONSUMOS[VR_ENTIDAD])). Filtros: CONSUMOS[SIPDESCUP] ≠ 'AFILIACIÓN MEMBRESIA SES TE DA MAS'.
- **Matriz CANTIDAD DE USUARIOS POR MEMBRESIA**: Campos: Cantidad Usuarios (Affiliates[Cantidad_Beneficiarios]), Membresias (DISTINCTCOUNT(Affiliates[UserMembershipId])). Filtros: UserMemberships[Status] = 'active'.
- **Tarjeta TOTAL_RECAUDADO**: Campos: TOTAL_RECAUDADO (CALENDARIO[TOTAL_RECAUDADO]). Filtros: UserMemberships[Status] = 'active'; CONSUMOS[SIPDESCUP] ≠ 'AFILIACIÓN MEMBRESIA SES TE DA MAS'.
- **Gráfico circular CANTIDAD DE USUARIOS POR MEMBRESIA**: Campos: Cantidad Usuarios (Affiliates[Cantidad_Beneficiarios]), Membresias (DISTINCTCOUNT(Affiliates[UserMembershipId])). Filtros: UserMemberships[Status] = 'active'.
- **Segmentaciones**: Filtran la página por CALENDARIO[Date] (Año) y CALENDARIO[Date] (Mes)
- **Botones de navegación**: «DETALLE AFILIADOS» lleva a DETALLE MEMBRESIAS y «DETALLE CONSUMOS» lleva a DETALLE CONSUMOS.

## Reglas de negocio
- **Filtro de página**: UserMemberships[Id] no está vacío.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).
- **Botón DETALLE AFILIADOS**: El botón «DETALLE AFILIADOS» lleva a la página DETALLE MEMBRESIAS.
- **Relación de fechas de consumos**: La relación CONSUMOS[FECHA] → CALENDARIO[Date] está inactiva: por confirmar si los segmentadores de año y mes filtran los consumos por su fecha.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero SES TE DA MAS.docx» / PBIP).
