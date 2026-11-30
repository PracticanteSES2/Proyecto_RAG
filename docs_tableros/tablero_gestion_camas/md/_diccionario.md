---
tablero: TABLERO GESTION CAMAS
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [Consulta1, GESTION_CAMAS_DIA]
actualizado: 2026-11-30
version: 2
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO GESTION CAMAS: qué es cada tabla, medida y columna clave del modelo «TABLERO_GESTION_CAMAS», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **Consulta1**: Tabla del modelo en modo Import, con 6 columnas visibles: OID, HCACODIGO, HCANOMBRE, HPNSUBGRU, ADNINGRESO, HCAESTADO. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: ADNINGRESO, HCACODIGO, HCAESTADO, HCANOMBRE, HPNSUBGRU, OID.
- **GESTION_CAMAS_DIA**: Tabla del modelo en modo DirectQuery, con 17 columnas visibles: OID_ORDEN, OidCama, Estado, FechaCambio, FECHA, usu_nombres, usu_apellidos, carnombre, HCACODIGO, HSUNOMBRE, TIEMPO_ESPERA_ORIENTADOR, TIEMPO_ESPERA_SAMYL, CAMA_ASEADA, NOMBRE_COMP, HCAESTADO, PACIENTE_ACOSTADO, FecAsigCama. Columnas calculadas: NOMBRE_COMP. Qué representa cada fila: por confirmar. Origen: Por confirmar (DirectQuery). Granularidad: Por confirmar. Columnas principales: CAMA_ASEADA, carnombre, Estado, FecAsigCama, FECHA, FechaCambio, HCACODIGO, HCAESTADO y 9 más.

## Columnas calculadas
- **GESTION_CAMAS_DIA[NOMBRE_COMP]**: Por confirmar. Tipo: texto. Cálculo: `UPPER(CONCATENATE(GESTION_CAMAS_DIA[usu_nombres],CONCATENATE(" ",GESTION_CAMAS_DIA[usu_apellidos])))`. Se usa en: Por confirmar.
- **GESTION_CAMAS_DIA[CAMA ASEADA]**: Por confirmar. Tipo: texto. Cálculo: `CONCATENATE(GESTION_CAMAS_DIA[CAMA_ASEADA], " MINUTOS")`. Se usa en: Por confirmar.
- **GESTION_CAMAS_DIA[PACIENTE EN CAMA ASIGNADA]**: Por confirmar. Tipo: texto. Cálculo: `CONCATENATE(GESTION_CAMAS_DIA[PACIENTE_ACOSTADO], " MINUTOS")`. Se usa en: Por confirmar.
- **GESTION_CAMAS_DIA[TIEMPO PARA EL ASEO]**: Por confirmar. Tipo: texto. Cálculo: `CONCATENATE(GESTION_CAMAS_DIA[TIEMPO_ESPERA_SAMYL]," MINUTOS")`. Se usa en: Por confirmar.
- **GESTION_CAMAS_DIA[TIEMPO_ORIENTADOR]**: Por confirmar. Tipo: texto. Cálculo: `CONCATENATE(GESTION_CAMAS_DIA[TIEMPO_ESPERA_ORIENTADOR]," MINUTOS")`. Se usa en: Por confirmar.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_gestion_camas.
- **2026-11-30 · v2**: Esqueleto actualizado con el modelo: 4 entradas nuevas y 0 obsoletas.
