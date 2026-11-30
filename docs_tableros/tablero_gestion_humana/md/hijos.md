---
tablero: TABLERO GESTION HUMANA
pagina: HIJOS
nombre_funcional: Colaboradores con hijos: detalle de hijos y distribución de sus edades
bloque: Histórico
tablas: [CERTIFICADOS, COLABORADORES, DATOS PERSONALES, HIJOS, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectionafc5cc42934d413d18b0
---

# HIJOS

## Propósito
Muestra la información de los colaboradores que tienen hijos junto con la de cada hijo (nombre, edad y fecha de nacimiento) y la distribución de las edades de los hijos. Página oculta en el informe; se llega desde GENERAL, COLABORADORES, CERTIFICACIONES, CONTROL DOCUMENTAL, POLIZAS y VACUNAS; es página de obtener detalles por HIJOS[FechaNacimiento].

## Fuentes de datos
- **CERTIFICADOS**: Estudios y certificaciones de los colaboradores: el registro más reciente de cada colaborador y estudio (por vigencia y fecha); una vigencia 1900-01-01 se toma como vacía. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: rn = 1.
- **COLABORADORES**: Colaboradores activos (usu_estado = 1) con contrato actual: documento, nombres, cargo, área o servicio, fecha de nacimiento, estado civil, profesión, fecha de ingreso (inicio del contrato) y cantidad de hijos registrados. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: E.ContratoActual IN(1); usu_estado in (1)
- **DATOS PERSONALES**: Datos personales de los colaboradores (contacto, nacimiento, estado civil, género y soportes de la hoja de vida); sus valores no se documentan. Tabla en Import con consulta SQL a la base DWSES.
- **HIJOS**: Hijos registrados de los colaboradores con nombres, fecha de nacimiento, documento y género; sus valores no se documentan. Tabla en Import con consulta SQL a la base DWSES.
- **SERVICIOS**: Áreas o servicios del hospital; gdpnombre es el nombre del área o servicio. Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **Recuento de RANGO_EDAD_HIJOS**: Hijos con rango de edad asignado, por rango. Unidad: hijos. Cálculo: COUNT(HIJOS[RANGO_EDAD_HIJOS]); HIJOS[RANGO_EDAD_HIJOS] es una columna calculada: IF(HIJOS[EDAD_HIJO]>=0 && HIJOS[EDAD_HIJO]<=5,"0 A 5 AÑOS",IF(HIJOS[EDAD_HIJO]>=6 && HIJOS[EDAD_HIJO]<=10,"6 A 10 AÑOS",IF(HIJOS[EDAD_HIJO]>=11 && HIJOS[EDAD_HIJO]<=14,"11 A 14 AÑOS",IF(HIJOS[EDAD_HI….

## Visuales
- **Tabla DOCUMENTO COLABORADOR**: Campos: DOCUMENTO COLABORADOR (COLABORADORES[usu_documento]), NOMBRE COLABORADOR (COLABORADORES[NOMBRE_COMPLETO]), ÁREA O SERVICIO (SERVICIOS[GDPNOMBRE]), NOMBRE_HIJO (HIJOS[NOMBRE_HIJO]), EDAD_HIJO (HIJOS[EDAD_HIJO]), FechaNacimiento (HIJOS[FechaNacimiento])
- **Gráfico circular RANGO DE EDAD**: Campos: RANGO_EDAD_HIJOS (HIJOS[RANGO_EDAD_HIJOS]), Recuento de RANGO_EDAD_HIJOS (COUNT(HIJOS[RANGO_EDAD_HIJOS]))
- **Segmentaciones**: Filtran la página por COLABORADORES[usu_documento], COLABORADORES[NOMBRE_COMPLETO] y SERVICIOS[GDPNOMBRE].
- **Botones de navegación**: Un botón lleva a GENERAL, «DETALLE COLABORADORES» lleva a COLABORADORES, «CONTROL DE CERTIFICACIONES» lleva a CERTIFICACIONES, «CONTROL DOCUMENTAL» lleva a CONTROL DOCUMENTAL, «POLIZAS» lleva a POLIZAS y «ESQUEMA VACUNACIÓN» lleva a VACUNAS.

## Reglas de negocio
- **Filtro de página**: COLABORADORES[usu_estado] = '1'.
- **Filtro de página (2)**: COLABORADORES[TIENE_HIJOS] = 1.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «2 Documentacion Tablero Detalle Colaboradores.docx» / PBIP).
