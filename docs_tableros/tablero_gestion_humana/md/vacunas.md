---
tablero: TABLERO GESTION HUMANA
pagina: VACUNAS
nombre_funcional: Esquema de vacunación de los colaboradores
bloque: Histórico
tablas: [COLABORADORES, ESQUEMAS VACUNACION, POLIZAS, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection607108821dddba916f08
---

# VACUNAS

## Propósito
Muestra las vacunas de cada colaborador con la fecha y los folios del soporte archivado, con búsqueda por documento, nombre y área o servicio. Sirve para controlar la vacunación exigida para trabajar en el hospital. Página oculta en el informe; se llega desde GENERAL, COLABORADORES, HIJOS, CERTIFICACIONES, CONTROL DOCUMENTAL y POLIZAS.

## Fuentes de datos
- **COLABORADORES**: Colaboradores activos (usu_estado = 1) con contrato actual: documento, nombres, cargo, área o servicio, fecha de nacimiento, estado civil, profesión, fecha de ingreso (inicio del contrato) y cantidad de hijos registrados. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: E.ContratoActual IN(1); usu_estado in (1)
- **ESQUEMAS VACUNACION**: Vacunas registradas de cada colaborador con la vacuna, su fecha y el documento soporte archivado (tipo y folios). Tabla en Import con consulta SQL a la base DWSES.
- **POLIZAS**: Pólizas de los colaboradores con aseguradora (GDENOMBRE), fechas de inicio y fin y estado de vencimiento. Tabla en Import con consulta SQL a la base DWSES.
- **SERVICIOS**: Áreas o servicios del hospital; gdpnombre es el nombre del área o servicio. Tabla en Import con consulta SQL a la base DWSES.

## Visuales
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (COLABORADORES[usu_documento]), NOMBRE COMPLETO (COLABORADORES[NOMBRE_COMPLETO]), ÁREA O SERVICIO (SERVICIOS[GDPNOMBRE]), VACUNA (ESQUEMAS VACUNACION[Nom_vacuna]), FECHA_VACUNA (ESQUEMAS VACUNACION[FECHA_VACUNA]), FOLIOINICIAL (ESQUEMAS VACUNACION[FOLIOINICIAL]), FOLIOFINAL (ESQUEMAS VACUNACION[FOLIOFINAL])
- **Segmentaciones**: Filtran la página por SERVICIOS[GDPNOMBRE], COLABORADORES[usu_documento] y COLABORADORES[NOMBRE_COMPLETO].
- **Botones de navegación**: Un botón lleva a GENERAL, «DETALLE COLABORADORES» lleva a COLABORADORES, «HIJOS» lleva a HIJOS, «CONTROL DOCUMENTAL» lleva a CONTROL DOCUMENTAL, «CERTIFICACIONES» lleva a CERTIFICACIONES y «POLIZAS» lleva a POLIZAS.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «6 Documentacion Tablero Vacunas.docx» / PBIP).
