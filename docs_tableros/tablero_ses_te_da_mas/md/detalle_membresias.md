---
tablero: SES TE DA MAS
pagina: DETALLE MEMBRESIAS
nombre_funcional: Detalle de afiliados y membresías de SES TE DA MAS
bloque: Histórico
tablas: [Affiliates, UserMemberships, Users]
actualizado: 2026-11-30
version: 2
id_pagina: 3a4b1783c9d2d885807d
---

# DETALLE MEMBRESIAS

## Propósito
Detalla los afiliados del programa: titulares, beneficiarios y total de afiliados, listado de afiliados con tipo y fecha de afiliación, cantidad de usuarios por membresía y distribución por tipo de afiliado. Página oculta en el informe; se llega desde CONSOLIDADO.

## Fuentes de datos
- **Affiliates**: Afiliados de cada membresía (titulares y beneficiarios) con su tipo, fecha, vigencia y estado de afiliación; tabla dbo.Affiliates de la base AppSESHUC. Tabla en Import con origen Sql.Database.
- **UserMemberships**: Membresías de los usuarios con estado (Status), transacción de pago y fechas de activación y cancelación; Fecha es la fecha de ActivatedAt; tabla dbo.UserMemberships de la base AppSESHUC. Tabla en Import con origen Sql.Database.
- **Users**: Usuarios del programa con tipo y número de documento, nombre, contacto y estado (datos personales: no se documentan valores); tabla dbo.Users de la base AppSESHUC. Tabla en Import con origen Sql.Database.

## Indicadores
- **Titulares**: Afiliados de tipo titular (cuenta las filas de Affiliates[Tipo]; la tarjeta filtra Tipo = Titular y membresía activa). Unidad: afiliados. Cálculo: COUNT(Affiliates[Tipo]); Affiliates[Tipo] es una columna calculada: IF(Affiliates[Type]="Holder","Titular",IF(Affiliates[Type]="Beneficiary","Beneficiario"))
- **Membresias**: Membresías distintas de los afiliados (UserMembershipId). Unidad: membresías. Cálculo: DISTINCTCOUNT(Affiliates[UserMembershipId])
- **CANTIDAD**: Afiliados distintos (AffiliateId) por tipo de afiliado. Unidad: afiliados. Cálculo: DISTINCTCOUNT(Affiliates[AffiliateId])

## Visuales
- **Tarjeta Titulares**: Campos: Titulares (COUNT(Affiliates[Tipo])). Filtros: Affiliates[Tipo] = 'Titular'; UserMemberships[Status] = 'active'.
- **Tarjeta Beneficiarios**: Campos: Beneficiarios (COUNT(Affiliates[Tipo])). Filtros: Affiliates[Tipo] = 'Beneficiario'; UserMemberships[Status] = 'active'.
- **Tarjeta Total Afiliados**: Campos: Total Afiliados (COUNT(Affiliates[Tipo])). Filtros: UserMemberships[Status] = 'active'.
- **Tabla ID Afiliado**: Campos: ID Afiliado (Affiliates[AffiliateId]), Documento (Users[DocumentNumber]), Nombre (Users[Name]), Tipo (Affiliates[Tipo]), Fecha de Afiliación (Affiliates[AffiliationDate]), (UserMemberships[Id]). Filtros: Affiliates[AffiliationDate] no está vacío.
- **Matriz CANTIDAD DE USUARIOS POR MEMBRESIA**: Campos: Cantidad Usuarios (Affiliates[Cantidad_Beneficiarios]), Membresias (DISTINCTCOUNT(Affiliates[UserMembershipId])). Filtros: UserMemberships[Status] = 'active'.
- **Gráfico circular TIPO AFILIADO**: Campos: TIPO AFILIADO (Affiliates[Tipo]), CANTIDAD (DISTINCTCOUNT(Affiliates[AffiliateId]))
- **Botones de navegación**: Un botón lleva a CONSOLIDADO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero SES TE DA MAS.docx» / PBIP).
