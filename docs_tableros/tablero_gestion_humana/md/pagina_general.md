---
tablero: TABLERO GESTION HUMANA
pagina: PÁGINA GENERAL
nombre_funcional: Caracterización general de los colaboradores: cargo, servicio, estudios, género, hijos y edad
bloque: Histórico
tablas: [CARGOS, CERTIFICADOS, COLABORADORES, DATOS PERSONALES, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection
pagina_pbip: GENERAL
---

# PÁGINA GENERAL

## Propósito
Caracteriza a los colaboradores activos: cuántos tienen hijos, su edad promedio y su distribución por cargo, servicio, estudios complementarios y género. Sirve para la gestión del personal, la planeación de beneficios laborales y el bienestar organizacional, y tiene botones a las demás páginas. Página visible del informe; se llega desde COLABORADORES, HIJOS, CERTIFICACIONES, CONTROL DOCUMENTAL, POLIZAS y VACUNAS.

## Fuentes de datos
- **CARGOS**: Catálogo de cargos del hospital; Nombre_OK es el nombre del cargo en mayúsculas. Tabla en Import con consulta SQL a la base DWSES.
- **CERTIFICADOS**: Estudios y certificaciones de los colaboradores: el registro más reciente de cada colaborador y estudio (por vigencia y fecha); una vigencia 1900-01-01 se toma como vacía. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: rn = 1.
- **COLABORADORES**: Colaboradores activos (usu_estado = 1) con contrato actual: documento, nombres, cargo, área o servicio, fecha de nacimiento, estado civil, profesión, fecha de ingreso (inicio del contrato) y cantidad de hijos registrados. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: E.ContratoActual IN(1); usu_estado in (1)
- **DATOS PERSONALES**: Datos personales de los colaboradores (contacto, nacimiento, estado civil, género y soportes de la hoja de vida); sus valores no se documentan. Tabla en Import con consulta SQL a la base DWSES.
- **SERVICIOS**: Áreas o servicios del hospital; gdpnombre es el nombre del área o servicio. Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **COLABORADORES CON HIJOS**: Colaboradores con al menos un hijo registrado. Unidad: colaboradores. Cálculo: SUM(COLABORADORES[TIENE_HIJOS]); COLABORADORES[TIENE_HIJOS] es una columna calculada: IF(COLABORADORES[Cantidad_Hijos]>0,1,0)
- **PROMEDIO DE EDAD**: Edad promedio de los colaboradores con edad mayor que 0. Unidad: años. Cálculo: AVERAGE(COLABORADORES[EDAD]); COLABORADORES[EDAD] es una columna calculada: IF(NOT(ISBLANK(COLABORADORES[FECHANACIMIENTO])),INT(YEARFRAC(COLABORADORES[FECHANACIMIENTO],TODAY())),0)
- **COLABORADORES**: Colaboradores distintos (usu_oid) por cargo o por servicio. Unidad: colaboradores. Cálculo: DISTINCTCOUNT(COLABORADORES[usu_oid])
- **COLABORADORES (2)**: Registros de estudio distintos (CERTIFICADOS[Oid]) por estudio; el título dice colaboradores. Unidad: registros de estudio. Cálculo: DISTINCTCOUNT(CERTIFICADOS[Oid])
- **COLABORADORES (3)**: Colaboradores con género registrado, por género. Unidad: colaboradores. Cálculo: COUNT(DATOS PERSONALES[GENEROS]); DATOS PERSONALES[GENEROS] es una columna calculada: IF('DATOS PERSONALES'[Genero]=1,"HOMBRE",IF('DATOS PERSONALES'[Genero]=2,"MUJER"))

## Visuales
- **Tarjeta COLABORADORES CON HIJOS**: Campos: COLABORADORES CON HIJOS (SUM(COLABORADORES[TIENE_HIJOS]))
- **Tarjeta PROMEDIO DE EDAD**: Campos: PROMEDIO DE EDAD (AVERAGE(COLABORADORES[EDAD])). Filtros: COLABORADORES[EDAD] > 0.
- **Gráfico de barras agrupadas CARGO**: Campos: CARGO (CARGOS[Nombre_OK]), COLABORADORES (DISTINCTCOUNT(COLABORADORES[usu_oid]))
- **Gráfico de barras agrupadas SERVICIO**: Campos: SERVICIO (SERVICIOS[GDPNOMBRE]), COLABORADORES (DISTINCTCOUNT(COLABORADORES[usu_oid])). Filtros: SERVICIOS[GDPNOMBRE] no está vacío.
- **Gráfico de barras agrupadas OTROS ESTUDIOS**: Campos: OTROS ESTUDIOS (CERTIFICADOS[NOMBRE_MAYUSC]), COLABORADORES (DISTINCTCOUNT(CERTIFICADOS[Oid]))
- **Gráfico circular GENERO**: Campos: GENERO (DATOS PERSONALES[GENEROS]), COLABORADORES (COUNT(DATOS PERSONALES[GENEROS]))
- **Botones de navegación**: «DETALLE COLABORADORES» lleva a COLABORADORES, «HIJOS» lleva a HIJOS, «CONTROL DE CERTIFICACIONES» lleva a CERTIFICACIONES, «CONTROL DOCUMENTAL» lleva a CONTROL DOCUMENTAL, «POLIZAS» lleva a POLIZAS y «ESQUEMA VACUNACIÓN» lleva a VACUNAS.

## Reglas de negocio
- **Filtro de página**: COLABORADORES[usu_estado] = verdadero.

## Observaciones
- **Nombre en Power BI**: En Power BI la página se llama «GENERAL»; aquí se nombra PÁGINA GENERAL para no confundirla con la descripción general del tablero ni con otra página.
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).
- **Enfoque según el propietario**: La documentación del propietario describe el tablero como caracterización de los colaboradores que tienen hijos; en el PBIP la página cuenta a todos los colaboradores activos por cargo, servicio, estudios y género, y solo la tarjeta COLABORADORES CON HIJOS se limita a quienes tienen hijos.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «1 Documentacion Tablero Gestion Humana - General.docx» / PBIP).
