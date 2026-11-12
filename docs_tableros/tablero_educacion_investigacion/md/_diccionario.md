---
tablero: TABLERO EDUCACION INVESTIGACION
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [ESTUDIANTES, HISTORIAL_ROTACION]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO EDUCACION INVESTIGACION: qué es cada tabla, medida y columna clave del modelo «TABLERO_EDUCACION_INVESTIGACION», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **ESTUDIANTES**: Tabla del modelo en modo Import, con 38 columnas visibles: Oid, ProgramaOid, OidTipoDoc, Documento, PrimerNombre, SegundoNombre, PrimerApellido, SegundoApellido, TelefonoFijo, Celular, Email, OidProfesion, NivelFormacionOid, RequiereCertificado, DocenteOid, FechaInduccion, FechaIniRotacion, FechaFinRotacion, OIDGENESPECI, CuentaHvDigital, EAPB, ArlOid, EsquemasVacunacion, Ac, PruebaConocimientos, NotaIngreso, TieneNotaRotacion, NotaRotacion, TienePruebaFinalizar, NotaFinalizacion, TipoSeguridadOid, UsuDinamica, TipoUsuario, PROGRAMA, UNIVERSIDAD, ESPECIALIDAD, Nombre, NOMBRE COMPLETO. Columnas calculadas: NOMBRE COMPLETO. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Ac, ArlOid, Celular, CuentaHvDigital, DocenteOid, Documento, EAPB, Email y 30 más.
- **HISTORIAL_ROTACION**: Tabla del modelo en modo Import, con 13 columnas visibles: Oid, OidEstudiante, OidServicio, OidEspecialidades, FechaInicio, FechaFin, Nota, TieneNota, OidUsuarioRegistro, FechaRegistro, OidDocente, Nombre, Activos. Columnas calculadas: Activos. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: Activos, FechaFin, FechaInicio, FechaRegistro, Nombre, Nota, Oid, OidDocente y 5 más.

## Columnas calculadas
- **ESTUDIANTES[NOMBRE COMPLETO]**: Por confirmar. Tipo: texto. Cálculo: `CONCATENATE(ESTUDIANTES[PrimerNombre],CONCATENATE(" ", ESTUDIANTES[PrimerApellido]))`. Se usa en: Por confirmar.
- **HISTORIAL_ROTACION[Activos]**: Por confirmar. Tipo: texto. Cálculo: `IF(HISTORIAL_ROTACION[FechaFin]>=TODAY()&& HISTORIAL_ROTACION[FechaInicio]<TODAY(),"ACTIVO","INACTIVO")`. Se usa en: Por confirmar.

## Relaciones
- **HISTORIAL_ROTACION[OidEstudiante] → ESTUDIANTES[Oid]**: Muchos a uno, filtro en ambos sentidos entre HISTORIAL_ROTACION y ESTUDIANTES, activa.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_educacion_investigacion.
