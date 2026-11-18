---
tablero: SES TE DA MAS
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [Affiliates, Beneficiarios, CALENDARIO, CONSUMOS, PaymentMethods, Titulares, Transactions, UserMemberships, Users]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero SES TE DA MAS: qué es cada tabla, medida y columna clave del modelo «SES_TE_DA_MAS», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **Affiliates**: Tabla del modelo en modo Import, con 21 columnas visibles: Id, AffiliateId, Type, UserId, UserMembershipId, AffiliationDate, ValidityDate, AffiliationStatus, PhysicalCardRequested, PhysicalCardRequestedAt, PhysicalCardAddress, PhysicalCardStatus, PhysicalCardCourier, PhysicalCardTrackingNumber, PhysicalCardDeliveredAt, PhysicalCardNotes, CreatedAt, UpdatedAt, SyncedAt, Tipo, Cantidad_Beneficiarios. Columnas calculadas: Tipo, Cantidad_Beneficiarios. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: AffiliateId, AffiliationDate, AffiliationStatus, Cantidad_Beneficiarios, CreatedAt, Id, PhysicalCardAddress, PhysicalCardCourier y 13 más.
- **Beneficiarios**: Tabla del modelo en modo Import, con 19 columnas visibles: Id, AffiliateId, Type, UserId, UserMembershipId, AffiliationDate, ValidityDate, AffiliationStatus, PhysicalCardRequested, PhysicalCardRequestedAt, PhysicalCardAddress, PhysicalCardStatus, PhysicalCardCourier, PhysicalCardTrackingNumber, PhysicalCardDeliveredAt, PhysicalCardNotes, CreatedAt, UpdatedAt, SyncedAt. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: AffiliateId, AffiliationDate, AffiliationStatus, CreatedAt, Id, PhysicalCardAddress, PhysicalCardCourier, PhysicalCardDeliveredAt y 11 más.
- **CALENDARIO**: Tabla calculada con DAX en modo Import, con 1 columnas visibles: Date. Guarda las medidas TOTAL_RECAUDADO, Promedio Consumo Activos. Qué representa cada fila: por confirmar. Origen: tabla calculada con DAX `CALENDAR("2026-06-01",TODAY())` (Import). Granularidad: Por confirmar. Columnas principales: Date.
- **CONSUMOS**: Tabla del modelo en modo Import, con 7 columnas visibles: SIPCODCUP, SIPDESCUP, PACNUMDOC, GPANOMCOM, FECHA_PROC, VR_ENTIDAD, Fecha. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Fecha, FECHA_PROC, GPANOMCOM, PACNUMDOC, SIPCODCUP, SIPDESCUP, VR_ENTIDAD.
- **PaymentMethods**: Tabla del modelo en modo Import, con 9 columnas visibles: Id, Code, Name, Category, IsActive, ConfigJson, CreatedAt, UpdatedAt, SyncedAt. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Category, Code, ConfigJson, CreatedAt, Id, IsActive, Name, SyncedAt y 1 más.
- **Titulares**: Tabla del modelo en modo Import, con 19 columnas visibles: Id, AffiliateId, Type, UserId, UserMembershipId, AffiliationDate, ValidityDate, AffiliationStatus, PhysicalCardRequested, PhysicalCardRequestedAt, PhysicalCardAddress, PhysicalCardStatus, PhysicalCardCourier, PhysicalCardTrackingNumber, PhysicalCardDeliveredAt, PhysicalCardNotes, CreatedAt, UpdatedAt, SyncedAt. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: AffiliateId, AffiliationDate, AffiliationStatus, CreatedAt, Id, PhysicalCardAddress, PhysicalCardCourier, PhysicalCardDeliveredAt y 11 más.
- **Transactions**: Tabla del modelo en modo Import, con 25 columnas visibles: Id, PaymentMethodId, Reference, AmountInCents, Currency, Status, ItemType, ItemId, ItemName, UserId, CustomerEmail, CustomerName, CustomerPhone, WompiEventId, DetailsJson, UserMembershipId, Code, ExternalTraceabilityCode, VerificationStatus, VerificationNotes, FinancialVerificationNotes, CreatedAt, UpdatedAt, SyncedAt, VALOR_REAL. Columnas calculadas: VALOR_REAL. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: AmountInCents, Code, CreatedAt, Currency, CustomerEmail, CustomerName, CustomerPhone, DetailsJson y 17 más.
- **UserMemberships**: Tabla del modelo en modo Import, con 14 columnas visibles: Id, UserId, MembershipId, Status, TransactionId, ActivatedAt, CancelledAt, CancellationNote, PatientDeletedBeneficiaryCount, DeletedBeneficiaryCount, CreatedAt, UpdatedAt, SyncedAt, Fecha. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: ActivatedAt, CancellationNote, CancelledAt, CreatedAt, DeletedBeneficiaryCount, Fecha, Id, MembershipId y 6 más.
- **Users**: Tabla del modelo en modo Import, con 11 columnas visibles: Id, DocumentType, DocumentNumber, Name, Email, Phone, Address, Status, CreatedAt, UpdatedAt, SyncedAt. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Address, CreatedAt, DocumentNumber, DocumentType, Email, Id, Name, Phone y 3 más.

## Medidas
- **[Promedio Consumo Activos]**: Medida Promedio Consumo Activos. Cálculo compuesto con las funciones AVERAGEX, VALUES, CALCULATE y SUM sobre la tabla CONSUMOS. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: CALENDARIO. Cálculo: `AVERAGEX( VALUES(CONSUMOS[PACNUMDOC]), CALCULATE(SUM(CONSUMOS[VR_ENTIDAD])) )`. Se usa en: Por confirmar.
- **[TOTAL_RECAUDADO]**: Medida TOTAL_RECAUDADO. Calcula la suma de la columna VR_ENTIDAD de CONSUMOS más la suma de la columna VALOR_REAL de Transactions. Significado de negocio por confirmar. Unidad: Por confirmar. Tabla: CALENDARIO. Cálculo: `SUM(CONSUMOS[VR_ENTIDAD])+SUM(Transactions[VALOR_REAL])`. Se usa en: Por confirmar.

## Columnas calculadas
- **Affiliates[Cantidad_Beneficiarios]**: Por confirmar. Tipo: entero. Cálculo: `CALCULATE( COUNT(affiliates[usermembershipid]), ALLEXCEPT(affiliates, affiliates[usermembershipid]), affiliates[tipo] = "beneficiario",UserMemberships[Status]="Active" ) + 1`. Se usa en: Por confirmar.
- **Affiliates[Tipo]**: Por confirmar. Tipo: texto. Cálculo: `IF(Affiliates[Type]="Holder","Titular",IF(Affiliates[Type]="Beneficiary","Beneficiario"))`. Se usa en: Por confirmar.
- **Transactions[VALOR_REAL]**: Por confirmar. Tipo: decimal. Cálculo: `Transactions[AmountInCents]/100`. Se usa en: las medidas [TOTAL_RECAUDADO].

## Relaciones
- **Affiliates[UserMembershipId] → UserMemberships[Id]**: Muchos a uno, filtro en ambos sentidos entre Affiliates y UserMemberships, activa.
- **Affiliates[UserId] → Users[Id]**: Uno a uno, filtro en ambos sentidos entre Affiliates y Users, activa.
- **UserMemberships[TransactionId] → Transactions[Id]**: Uno a uno, filtro en ambos sentidos entre UserMemberships y Transactions, activa.
- **UserMemberships[UserId] → Users[Id]**: Uno a uno, filtro en ambos sentidos entre UserMemberships y Users, inactiva.
- **UserMemberships[Fecha] → CALENDARIO[Date]**: Muchos a uno, CALENDARIO filtra a UserMemberships, activa.
- **Users[Id] → Beneficiarios[UserId]**: Uno a uno, filtro en ambos sentidos entre Users y Beneficiarios, activa.
- **Users[Id] → Titulares[UserId]**: Uno a uno, filtro en ambos sentidos entre Users y Titulares, activa.
- **Transactions[PaymentMethodId] → PaymentMethods[Id]**: Muchos a uno, PaymentMethods filtra a Transactions, activa.
- **CONSUMOS[PACNUMDOC] → Users[DocumentNumber]**: Muchos a uno, Users filtra a CONSUMOS, activa.
- **CONSUMOS[Fecha] → CALENDARIO[Date]**: Muchos a uno, CALENDARIO filtra a CONSUMOS, inactiva.
- **Beneficiarios[UserMembershipId] → Titulares[UserMembershipId]**: Muchos a uno, filtro en ambos sentidos entre Beneficiarios y Titulares, inactiva.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/ses_te_da_mas.
