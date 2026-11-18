---
tablero: SES TE DA MAS
pagina: GENERAL
nombre_funcional: Programa SES TE DA MAS: membresías, afiliados, transacciones y consumos (por confirmar)
bloque: General
tablas: [Affiliates, PaymentMethods, UserMemberships, Users, Transactions, CONSUMOS, CALENDARIO, Titulares, Beneficiarios]
actualizado: 2026-11-18
version: 3
---

# GENERAL

## Propósito
Por sus páginas (CONSOLIDADO, DETALLE MEMBRESIAS, DETALLE CONSUMOS) y sus tablas, sigue el programa SES TE DA MAS: afiliados, titulares y beneficiarios, membresías, medios de pago, transacciones y consumos, con el total recaudado y el promedio de consumo. Interpretación por confirmar con el área dueña.

El informe SES TE DA MAS del área de trabajo Gestion Clinica usa el modelo semántico «SES_TE_DA_MAS» y tiene 3 páginas en Power BI: CONSOLIDADO, DETALLE MEMBRESIAS, DETALLE CONSUMOS. El modelo tiene 9 tablas, 2 medidas, 3 columnas calculadas y 11 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **Affiliates**: Tabla del modelo en modo Import, con 21 columnas visibles: Id, AffiliateId, Type, UserId, UserMembershipId, AffiliationDate, ValidityDate, AffiliationStatus, PhysicalCardRequested, PhysicalCardRequestedAt, PhysicalCardAddress, PhysicalCardStatus, PhysicalCardCourier, PhysicalCardTrackingNumber, PhysicalCardDeliveredAt, PhysicalCardNotes, CreatedAt, UpdatedAt, SyncedAt, Tipo, Cantidad_Beneficiarios. Columnas calculadas: Tipo, Cantidad_Beneficiarios. Qué representa cada fila: por confirmar.
- **PaymentMethods**: Tabla del modelo en modo Import, con 9 columnas visibles: Id, Code, Name, Category, IsActive, ConfigJson, CreatedAt, UpdatedAt, SyncedAt. Qué representa cada fila: por confirmar.
- **UserMemberships**: Tabla del modelo en modo Import, con 14 columnas visibles: Id, UserId, MembershipId, Status, TransactionId, ActivatedAt, CancelledAt, CancellationNote, PatientDeletedBeneficiaryCount, DeletedBeneficiaryCount, CreatedAt, UpdatedAt, SyncedAt, Fecha. Qué representa cada fila: por confirmar.
- **Users**: Tabla del modelo en modo Import, con 11 columnas visibles: Id, DocumentType, DocumentNumber, Name, Email, Phone, Address, Status, CreatedAt, UpdatedAt, SyncedAt. Qué representa cada fila: por confirmar.
- **Transactions**: Tabla del modelo en modo Import, con 25 columnas visibles: Id, PaymentMethodId, Reference, AmountInCents, Currency, Status, ItemType, ItemId, ItemName, UserId, CustomerEmail, CustomerName, CustomerPhone, WompiEventId, DetailsJson, UserMembershipId, Code, ExternalTraceabilityCode, VerificationStatus, VerificationNotes, FinancialVerificationNotes, CreatedAt, UpdatedAt, SyncedAt, VALOR_REAL. Columnas calculadas: VALOR_REAL. Qué representa cada fila: por confirmar.
- **CONSUMOS**: Tabla del modelo en modo Import, con 7 columnas visibles: SIPCODCUP, SIPDESCUP, PACNUMDOC, GPANOMCOM, FECHA_PROC, VR_ENTIDAD, Fecha. Qué representa cada fila: por confirmar.
- **CALENDARIO**: Tabla calculada con DAX en modo Import, con 1 columnas visibles: Date. Guarda las medidas TOTAL_RECAUDADO, Promedio Consumo Activos. Qué representa cada fila: por confirmar.
- **Titulares**: Tabla del modelo en modo Import, con 19 columnas visibles: Id, AffiliateId, Type, UserId, UserMembershipId, AffiliationDate, ValidityDate, AffiliationStatus, PhysicalCardRequested, PhysicalCardRequestedAt, PhysicalCardAddress, PhysicalCardStatus, PhysicalCardCourier, PhysicalCardTrackingNumber, PhysicalCardDeliveredAt, PhysicalCardNotes, CreatedAt, UpdatedAt, SyncedAt. Qué representa cada fila: por confirmar.
- **Beneficiarios**: Tabla del modelo en modo Import, con 19 columnas visibles: Id, AffiliateId, Type, UserId, UserMembershipId, AffiliationDate, ValidityDate, AffiliationStatus, PhysicalCardRequested, PhysicalCardRequestedAt, PhysicalCardAddress, PhysicalCardStatus, PhysicalCardCourier, PhysicalCardTrackingNumber, PhysicalCardDeliveredAt, PhysicalCardNotes, CreatedAt, UpdatedAt, SyncedAt. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 9 tablas hay 9 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Definiciones
- **Medida TOTAL_RECAUDADO**: Calcula la suma de la columna VR_ENTIDAD de CONSUMOS más la suma de la columna VALOR_REAL de Transactions. Significado de negocio por confirmar. Medida [TOTAL_RECAUDADO] de la tabla CALENDARIO; la fórmula DAX literal está en el diccionario.
- **Medida Promedio Consumo Activos**: Cálculo compuesto con las funciones AVERAGEX, VALUES, CALCULATE y SUM sobre la tabla CONSUMOS. Significado de negocio por confirmar. Medida [Promedio Consumo Activos] de la tabla CALENDARIO; la fórmula DAX literal está en el diccionario.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Qué se puede consultar**: Constan las 2 medidas del modelo con su fórmula (Definiciones y diccionario) y las tablas, columnas y relaciones. No consta qué medida o columna muestra cada página: por confirmar.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: Users[Email], Transactions[CustomerEmail], CONSUMOS[PACNUMDOC], CONSUMOS[GPANOMCOM]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
