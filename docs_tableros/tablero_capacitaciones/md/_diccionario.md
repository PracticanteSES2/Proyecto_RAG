---
tablero: TABLERO CAPACITACIONES
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [Asistentes, Capacitaciones, Estrategia, EstrategiaEvento, ObjetivoEstrategico, ObjetivoEvento, Tema, TemaEvento]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO CAPACITACIONES: qué es cada tabla, medida y columna clave del modelo «Tablero Capacitaciones», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **Asistentes**: Tabla del modelo en modo Import, con 8 columnas visibles: OidEvento, Nombre, Apellido, Cedula, FechaAsistio, FechaRegistro, TIPO_USUARIO, NOMBRE_COMPLETO. Columnas calculadas: NOMBRE_COMPLETO. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Apellido, Cedula, FechaAsistio, FechaRegistro, Nombre, NOMBRE_COMPLETO, OidEvento, TIPO_USUARIO.
- **Capacitaciones**: Tabla del modelo en modo Import, con 18 columnas visibles: Oid, FechaRealizacion, Nombre, Entidad, FechaRegistro, FechaFinalizo, TodoPersonal, GDPNOMBRE, Origen_Capacitador, Perfil_Dirigido, NOMBRE_CAP, CAPACITADOR_OK, ORIGEN_CAP, DIA, DIA_SEMANA, HoraI, HoraF, DURACION_CAP. Columnas calculadas: NOMBRE_CAP, CAPACITADOR_OK, ORIGEN_CAP, DIA, DIA_SEMANA, DURACION_CAP. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: CAPACITADOR_OK, DIA, DIA_SEMANA, DURACION_CAP, Entidad, FechaFinalizo, FechaRealizacion, FechaRegistro y 10 más.
- **Estrategia**: Tabla del modelo en modo Import, con 4 columnas visibles: Oid, Nombre, NumEstrategia, Activo. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Activo, Nombre, NumEstrategia, Oid.
- **EstrategiaEvento**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, OidEvento, OidEstrategia. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Oid, OidEstrategia, OidEvento.
- **ObjetivoEstrategico**: Tabla del modelo en modo Import, con 4 columnas visibles: Oid, Posicion, Objetivo, Estado. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Estado, Objetivo, Oid, Posicion.
- **ObjetivoEvento**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, OidEvento, OidObjetivoEstrategico. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Oid, OidEvento, OidObjetivoEstrategico.
- **Tema**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, Nombre, Activo. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Activo, Nombre, Oid.
- **TemaEvento**: Tabla del modelo en modo Import, con 3 columnas visibles: Oid, OidEvento, OidTema. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Oid, OidEvento, OidTema.

## Columnas calculadas
- **Asistentes[NOMBRE_COMPLETO]**: Por confirmar. Tipo: texto. Cálculo: `UPPER(CONCATENATE(Asistentes[Nombre],CONCATENATE(" ",Asistentes[Apellido])))`. Se usa en: Por confirmar.
- **Capacitaciones[CAPACITADOR_OK]**: Por confirmar. Tipo: texto. Cálculo: `UPPER(Capacitaciones[Entidad])`. Se usa en: Por confirmar.
- **Capacitaciones[DIA]**: Por confirmar. Tipo: entero. Cálculo: `WEEKDAY(Capacitaciones[FechaRealizacion],2)`. Se usa en: Por confirmar.
- **Capacitaciones[DIA_SEMANA]**: Por confirmar. Tipo: texto. Cálculo: `IF(Capacitaciones[DIA]=1,"1. LUNES")`. Se usa en: Por confirmar.
- **Capacitaciones[DURACION_CAP]**: Por confirmar. Tipo: entero. Cálculo: `DATEDIFF(Capacitaciones[HoraI],Capacitaciones[HoraF],HOUR)`. Se usa en: Por confirmar.
- **Capacitaciones[NOMBRE_CAP]**: Por confirmar. Tipo: texto. Cálculo: `UPPER(Capacitaciones[Nombre])`. Se usa en: Por confirmar.
- **Capacitaciones[ORIGEN_CAP]**: Por confirmar. Tipo: texto. Cálculo: `UPPER(Capacitaciones[Origen_Capacitador])`. Se usa en: Por confirmar.

## Relaciones
- **Capacitaciones[Oid] → ObjetivoEvento[Oid]**: Uno a uno, filtro en ambos sentidos entre Capacitaciones y ObjetivoEvento, activa.
- **Asistentes[OidEvento] → Capacitaciones[Oid]**: Muchos a uno, filtro en ambos sentidos entre Asistentes y Capacitaciones, activa.
- **TemaEvento[OidTema] → Tema[Oid]**: Muchos a uno, filtro en ambos sentidos entre TemaEvento y Tema, activa.
- **TemaEvento[OidEvento] → Capacitaciones[Oid]**: Muchos a uno, filtro en ambos sentidos entre TemaEvento y Capacitaciones, activa.
- **ObjetivoEvento[OidObjetivoEstrategico] → ObjetivoEstrategico[Oid]**: Muchos a uno, filtro en ambos sentidos entre ObjetivoEvento y ObjetivoEstrategico, activa.
- **EstrategiaEvento[OidEvento] → Capacitaciones[Oid]**: Muchos a uno, filtro en ambos sentidos entre EstrategiaEvento y Capacitaciones, activa.
- **EstrategiaEvento[OidEstrategia] → Estrategia[Oid]**: Muchos a uno, filtro en ambos sentidos entre EstrategiaEvento y Estrategia, activa.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_capacitaciones.
