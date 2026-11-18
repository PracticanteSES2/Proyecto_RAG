---
tablero: TABLERO DIETAS
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [CAMAS, DIETAS, DIETAS_R, SERVICIO]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO DIETAS: qué es cada tabla, medida y columna clave del modelo «TABLERO DIETAS», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **CAMAS**: Tabla del modelo en modo Import, con 6 columnas visibles: OID, HCACODIGO, HCANOMBRE, HPNSUBGRU, ADNINGRESO, HCAESTADO. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: ADNINGRESO, HCACODIGO, HCAESTADO, HCANOMBRE, HPNSUBGRU, OID.
- **DIETAS**: Tabla del modelo en modo Import, con 18 columnas visibles: Oid_turno, TURNO, CANTIDAD, ValorTotal, Convencion, Nombre, ORDEN, PrecioTotal, TipoDieta, SERVICIO, OID_SERVICIO, GPANOMCOM, PACNUMDOC, FechaOrden, OID_INGRESO, AINCONSEC, OID_ORDEN_SERVICIOS, CamaOid. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: AINCONSEC, CamaOid, CANTIDAD, Convencion, FechaOrden, GPANOMCOM, Nombre, OID_INGRESO y 10 más.
- **DIETAS_R**: Tabla del modelo en modo Import, con 15 columnas visibles: TURNO, DIA_SOLICITUD, FechaOrden, VALOR_RACION, VALOR_RACION_SIN_IVA, VALOR_TOTAL_SIN_IVA, VALOR_TOTAL, VALOR_IVA, VALOR_TOTAL_IVA, IVAPORCEN, IVANOMBRE, CANTIDAD, DIETA_COBRADA, TIPO_DIETA, HSUNOMBRE. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: CANTIDAD, DIA_SOLICITUD, DIETA_COBRADA, FechaOrden, HSUNOMBRE, IVANOMBRE, IVAPORCEN, TIPO_DIETA y 7 más.
- **SERVICIO**: Tabla del modelo en modo Import, con 4 columnas visibles: OID, HSUCODIGO, HSUNOMBRE, GENARESER. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: GENARESER, HSUCODIGO, HSUNOMBRE, OID.

## Relaciones
- **DIETAS[OID_SERVICIO] → SERVICIO[OID]**: Muchos a uno, filtro en ambos sentidos entre DIETAS y SERVICIO, activa.
- **CAMAS[HPNSUBGRU] → SERVICIO[OID]**: Muchos a uno, filtro en ambos sentidos entre CAMAS y SERVICIO, activa.
- **DIETAS_R[HSUNOMBRE] → SERVICIO[HSUNOMBRE]**: Muchos a uno, SERVICIO filtra a DIETAS_R, activa.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_dietas.
