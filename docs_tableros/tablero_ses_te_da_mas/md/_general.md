---
tablero: SES TE DA MAS
pagina: GENERAL
nombre_funcional: Seguimiento de membresías SES TE DA MAS: afiliados, beneficiarios, recaudo y servicios consumidos
bloque: General
tablas: [Affiliates, PaymentMethods, UserMemberships, Users, Transactions, CONSUMOS, CALENDARIO, Titulares, Beneficiarios]
actualizado: 2026-11-30
version: 4
---

# GENERAL

## Propósito
Panel de seguimiento de membresías institucionales: monitorea el comportamiento de los afiliados, los beneficiarios asociados, el recaudo generado y los servicios consumidos por los usuarios adscritos al programa de membresía o beneficios especiales del hospital (SES TE DA MAS).

El informe SES TE DA MAS del área de trabajo Gestion Clinica usa el modelo semántico «SES_TE_DA_MAS» y tiene 3 páginas en Power BI: CONSOLIDADO (visible), DETALLE MEMBRESIAS y DETALLE CONSUMOS (ocultas, se llega con botones). El modelo tiene 9 tablas, 2 medidas, 3 columnas calculadas y 11 relaciones.

## Fuentes de datos
- **Affiliates**: Tabla del modelo en modo Import, con 21 columnas visibles: Id, AffiliateId, Type, UserId, UserMembershipId, AffiliationDate, ValidityDate, AffiliationStatus, PhysicalCardRequested, PhysicalCardRequestedAt, PhysicalCardAddress, PhysicalCardStatus, PhysicalCardCourier, PhysicalCardTrackingNumber, PhysicalCardDeliveredAt, PhysicalCardNotes, CreatedAt, UpdatedAt, SyncedAt, Tipo, Cantidad_Beneficiarios. Columnas calculadas: Tipo, Cantidad_Beneficiarios. Afiliados de cada membresía (titulares y beneficiarios) con tipo, fecha, vigencia y estado de afiliación.
- **PaymentMethods**: Tabla del modelo en modo Import, con 9 columnas visibles: Id, Code, Name, Category, IsActive, ConfigJson, CreatedAt, UpdatedAt, SyncedAt. Medios de pago.
- **UserMemberships**: Tabla del modelo en modo Import, con 14 columnas visibles: Id, UserId, MembershipId, Status, TransactionId, ActivatedAt, CancelledAt, CancellationNote, PatientDeletedBeneficiaryCount, DeletedBeneficiaryCount, CreatedAt, UpdatedAt, SyncedAt, Fecha. Membresías de los usuarios con estado, transacción y fechas de activación y cancelación.
- **Users**: Tabla del modelo en modo Import, con 11 columnas visibles: Id, DocumentType, DocumentNumber, Name, Email, Phone, Address, Status, CreatedAt, UpdatedAt, SyncedAt. Usuarios del programa con documento, nombre, contacto y estado (datos personales).
- **Transactions**: Tabla del modelo en modo Import, con 25 columnas visibles: Id, PaymentMethodId, Reference, AmountInCents, Currency, Status, ItemType, ItemId, ItemName, UserId, CustomerEmail, CustomerName, CustomerPhone, WompiEventId, DetailsJson, UserMembershipId, Code, ExternalTraceabilityCode, VerificationStatus, VerificationNotes, FinancialVerificationNotes, CreatedAt, UpdatedAt, SyncedAt, VALOR_REAL. Columnas calculadas: VALOR_REAL. Transacciones de pago (valor en centavos, moneda, estado, ítem, usuario y membresía).
- **CONSUMOS**: Tabla del modelo en modo Import, con 7 columnas visibles: SIPCODCUP, SIPDESCUP, PACNUMDOC, GPANOMCOM, FECHA_PROC, VR_ENTIDAD, Fecha. Servicios prestados del contrato con código SES01, con CUPS, paciente, fecha y valor.
- **CALENDARIO**: Tabla calculada con DAX en modo Import, con 1 columnas visibles: Date. Guarda las medidas TOTAL_RECAUDADO, Promedio Consumo Activos. Calendario diario del 01/06/2026 a hoy; guarda las medidas del modelo.
- **Titulares**: Tabla del modelo en modo Import, con 19 columnas visibles: Id, AffiliateId, Type, UserId, UserMembershipId, AffiliationDate, ValidityDate, AffiliationStatus, PhysicalCardRequested, PhysicalCardRequestedAt, PhysicalCardAddress, PhysicalCardStatus, PhysicalCardCourier, PhysicalCardTrackingNumber, PhysicalCardDeliveredAt, PhysicalCardNotes, CreatedAt, UpdatedAt, SyncedAt. Afiliados de tipo titular (Affiliates con Type = holder).
- **Beneficiarios**: Tabla del modelo en modo Import, con 19 columnas visibles: Id, AffiliateId, Type, UserId, UserMembershipId, AffiliationDate, ValidityDate, AffiliationStatus, PhysicalCardRequested, PhysicalCardRequestedAt, PhysicalCardAddress, PhysicalCardStatus, PhysicalCardCourier, PhysicalCardTrackingNumber, PhysicalCardDeliveredAt, PhysicalCardNotes, CreatedAt, UpdatedAt, SyncedAt. Afiliados de tipo beneficiario (Affiliates con Type = beneficiary).
- **Origen de los datos**: Según el PBIP, las tablas de afiliados, membresías, usuarios, transacciones y medios de pago vienen de la base AppSESHUC (aplicación del programa) en modo Import; CONSUMOS es una consulta SQL a la base DGEMPRES10 (servicios del contrato SES01); Titulares y Beneficiarios son consultas de referencia sobre Affiliates y CALENDARIO es una tabla DAX.

## Definiciones
- **Medida TOTAL_RECAUDADO**: Calcula la suma de la columna VR_ENTIDAD de CONSUMOS más la suma de la columna VALOR_REAL de Transactions. Recaudo total: valor de los servicios consumidos (CONSUMOS[VR_ENTIDAD]) más el valor de las transacciones (Transactions[VALOR_REAL]). Medida [TOTAL_RECAUDADO] de la tabla CALENDARIO; la fórmula DAX literal está en el diccionario.
- **Medida Promedio Consumo Activos**: Cálculo compuesto con las funciones AVERAGEX, VALUES, CALCULATE y SUM sobre la tabla CONSUMOS. Consumo promedio por paciente: suma de CONSUMOS[VR_ENTIDAD] de cada documento de paciente, promediada entre los pacientes. Medida [Promedio Consumo Activos] de la tabla CALENDARIO; la fórmula DAX literal está en el diccionario.

## Observaciones
- **Qué se puede consultar**: Constan las 2 medidas del modelo con su fórmula y, desde el PBIP, los indicadores, visuales, filtros y navegación de las 3 páginas (ver cada página y el diccionario).
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: Users[Email], Transactions[CustomerEmail], CONSUMOS[PACNUMDOC], CONSUMOS[GPANOMCOM]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Fuentes de la documentación**: Propósito tomado de la documentación del propietario; su apartado de consultas (QUERY 1 a 4) y de visualizaciones está vacío, así que tablas, visuales y filtros salen del PBIP.
- **Relación de fechas de consumos**: La relación CONSUMOS[FECHA] → CALENDARIO[Date] está inactiva: por confirmar si los segmentadores de año y mes filtran los consumos por su fecha.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-18 · v3**: Actualizado con la versión actual del generador (solo lo que seguía sin revisar).
- **2026-11-30 · v4**: Propósito, fuentes y observaciones completados con la documentación del propietario y el PBIP (fuente: Word «1 Documentacion Tablero SES TE DA MAS.docx» / PBIP).
