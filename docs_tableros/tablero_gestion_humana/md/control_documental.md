---
tablero: TABLERO GESTION HUMANA
pagina: CONTROL DOCUMENTAL
nombre_funcional: Control documental: documentos archivados de cada colaborador y quién los archivó
bloque: Histórico
tablas: [COLABORADORES, CONTROL DOCUMENTOS, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection7d0af2b9f5666bcc0343
---

# CONTROL DOCUMENTAL

## Propósito
Muestra el control de los documentos archivados de cada colaborador: propietario del documento, área a la que pertenece, tipo de documento, folios, fecha y usuario que archiva. Sirve para la gestión documental y la trazabilidad de los archivos. Página oculta en el informe; se llega desde GENERAL, COLABORADORES, HIJOS, CERTIFICACIONES, POLIZAS y VACUNAS.

## Fuentes de datos
- **COLABORADORES**: Colaboradores activos (usu_estado = 1) con contrato actual: documento, nombres, cargo, área o servicio, fecha de nacimiento, estado civil, profesión, fecha de ingreso (inicio del contrato) y cantidad de hijos registrados. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: E.ContratoActual IN(1); usu_estado in (1)
- **CONTROL DOCUMENTOS**: Control de documentos archivados de cada colaborador: tipo de documento, folio inicial y final, fecha de registro y usuario que elaboró el registro. Tabla en Import con consulta SQL a la base DWSES.
- **SERVICIOS**: Áreas o servicios del hospital; gdpnombre es el nombre del área o servicio. Tabla en Import con consulta SQL a la base DWSES.

## Visuales
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (COLABORADORES[usu_documento]), NOMBRE_COMPLETO (COLABORADORES[NOMBRE_COMPLETO]), ÁREA O SERVICIO (SERVICIOS[GDPNOMBRE]), NOMBRE DOCUMENTO (CONTROL DOCUMENTOS[TIPDOCUMENTO]), FOLIO INICIAL (CONTROL DOCUMENTOS[FOLIOINICIAL]), FOLIO FINAL (CONTROL DOCUMENTOS[FOLIOFINAL]), USUARIO ELABORO (CONTROL DOCUMENTOS[NOM_COMP_ELABORO]), FECHA (CONTROL DOCUMENTOS[FechaRegistro])
- **Segmentaciones**: Filtran la página por COLABORADORES[usu_documento], COLABORADORES[NOMBRE_COMPLETO], SERVICIOS[GDPNOMBRE] y CONTROL DOCUMENTOS[TIPDOCUMENTO].
- **Botones de navegación**: Un botón lleva a GENERAL, «DETALLE COLABORADORES» lleva a COLABORADORES, «HIJOS» lleva a HIJOS, «CONTROL DE CERTIFICACIONES» lleva a CERTIFICACIONES, «POLIZAS» lleva a POLIZAS y «ESQUEMA VACUNACIÓN» lleva a VACUNAS.

## Reglas de negocio
- **Filtro de página**: COLABORADORES[usu_estado] = '1'.
- **Filtro de página (2)**: CONTROL DOCUMENTOS[TIPDOCUMENTO] no está vacío.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).
- **Nombres en la documentación del propietario**: La documentación del propietario llama a la tabla CONTROL DOCUMENTAL y a la columna NOM_COMPLETO_ELABORO; en el PBIP son CONTROL DOCUMENTOS[NOM_COMP_ELABORO].

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «4 Documentacion Tablero Control Documental.docx» / PBIP).
