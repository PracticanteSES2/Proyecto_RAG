---
tablero: TABLERO GESTION HUMANA
pagina: COLABORADORES
nombre_funcional: Detalle de colaboradores: documento, servicio, cargo, hijos, nacimiento, ingreso y rangos de edad
bloque: Histórico
tablas: [CARGOS, CERTIFICADOS, COLABORADORES, DATOS PERSONALES, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection321a96e8c4310b18750b
---

# COLABORADORES

## Propósito
Muestra el detalle de cada colaborador (documento, nombre, si tiene hijos, área o servicio, cargo, fecha de nacimiento, fecha de ingreso al hospital y edad) y la distribución por rangos de edad, con búsqueda por documento, nombre o servicio. Sirve para conocer el personal del hospital. Página oculta en el informe; se llega desde GENERAL, CUMPLEAÑOS, HIJOS, CERTIFICACIONES, CONTROL DOCUMENTAL, POLIZAS y VACUNAS.

## Fuentes de datos
- **CARGOS**: Catálogo de cargos del hospital; Nombre_OK es el nombre del cargo en mayúsculas. Tabla en Import con consulta SQL a la base DWSES.
- **CERTIFICADOS**: Estudios y certificaciones de los colaboradores: el registro más reciente de cada colaborador y estudio (por vigencia y fecha); una vigencia 1900-01-01 se toma como vacía. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: rn = 1.
- **COLABORADORES**: Colaboradores activos (usu_estado = 1) con contrato actual: documento, nombres, cargo, área o servicio, fecha de nacimiento, estado civil, profesión, fecha de ingreso (inicio del contrato) y cantidad de hijos registrados. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: E.ContratoActual IN(1); usu_estado in (1)
- **DATOS PERSONALES**: Datos personales de los colaboradores (contacto, nacimiento, estado civil, género y soportes de la hoja de vida); sus valores no se documentan. Tabla en Import con consulta SQL a la base DWSES.
- **SERVICIOS**: Áreas o servicios del hospital; gdpnombre es el nombre del área o servicio. Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **COLABORADORES CON HIJOS**: Colaboradores con al menos un hijo registrado. Unidad: colaboradores. Cálculo: SUM(COLABORADORES[TIENE_HIJOS]); COLABORADORES[TIENE_HIJOS] es una columna calculada: IF(COLABORADORES[Cantidad_Hijos]>0,1,0)
- **PROMEDIO DE EDAD**: Edad promedio de los colaboradores con edad mayor que 0. Unidad: años. Cálculo: AVERAGE(COLABORADORES[EDAD]); COLABORADORES[EDAD] es una columna calculada: IF(NOT(ISBLANK(COLABORADORES[FECHANACIMIENTO])),INT(YEARFRAC(COLABORADORES[FECHANACIMIENTO],TODAY())),0)
- **HIJOS**: Número de hijos registrados del colaborador. Unidad: hijos. Cálculo: SUM(COLABORADORES[Cantidad_Hijos])
- **CANTIDAD**: Colaboradores con rango de edad asignado, por rango. Unidad: colaboradores. Cálculo: COUNT(COLABORADORES[RANGO_EDAD]); COLABORADORES[RANGO_EDAD] es una columna calculada: IF(COLABORADORES[EDAD]>=18 && COLABORADORES[EDAD]<=25,"DE 18 A 25 AÑOS", IF(COLABORADORES[EDAD]>=26 && COLABORADORES[EDAD]<=30,"DE 26 A 30 AÑOS", IF(COLABORADORES[EDAD]>=31 && COLABORADORES[EDAD]<=35….

## Visuales
- **Tarjeta COLABORADORES CON HIJOS**: Campos: COLABORADORES CON HIJOS (SUM(COLABORADORES[TIENE_HIJOS]))
- **Tarjeta PROMEDIO DE EDAD**: Campos: PROMEDIO DE EDAD (AVERAGE(COLABORADORES[EDAD])). Filtros: COLABORADORES[EDAD] > 0.
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (COLABORADORES[usu_documento]), NOMBRE_COMPLETO (COLABORADORES[NOMBRE_COMPLETO]), HIJOS (SUM(COLABORADORES[Cantidad_Hijos])), ÁREA O SERVICIO (SERVICIOS[GDPNOMBRE]), CARGO (CARGOS[carnombre]), FECHA NACIMIENTO (COLABORADORES[FECHANACIMIENTO]), FECHA INGRESO (COLABORADORES[FECHA_INGRESO]), EDAD (COLABORADORES[EDAD])
- **Gráfico circular RANGOS DE EDAD**: Campos: RANGO_EDAD (COLABORADORES[RANGO_EDAD]), CANTIDAD (COUNT(COLABORADORES[RANGO_EDAD])). Filtros: COLABORADORES[RANGO_EDAD] no está vacío.
- **Segmentaciones**: Filtran la página por COLABORADORES[usu_documento], COLABORADORES[NOMBRE_COMPLETO] y SERVICIOS[GDPNOMBRE].
- **Botones de navegación**: Un botón lleva a GENERAL, «HIJOS» lleva a HIJOS, «CONTROL DE CERTIFICACIONES» lleva a CERTIFICACIONES, «CONTROL DOCUMENTAL» lleva a CONTROL DOCUMENTAL, «POLIZAS» lleva a POLIZAS, «ESQUEMA VACUNACIÓN» lleva a VACUNAS y «CUMPLEAÑOS» lleva a CUMPLEAÑOS.

## Reglas de negocio
- **Filtro de página**: no (COLABORADORES[usu_documento] contiene 'TIC') y COLABORADORES[usu_documento] ≠ ''.
- **Filtro de página (2)**: no (COLABORADORES[NOMBRE_COMPLETO] contiene 'PRACTICANTE') y no (COLABORADORES[NOMBRE_COMPLETO] contiene 'PRUEBA')
- **Filtro de página (3)**: no (COLABORADORES[NOMBRE_COMPLETO] contiene 'TRAZABILIDAD') y no (COLABORADORES[NOMBRE_COMPLETO] contiene 'RONDA')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).
- **Edad de 40 años**: En COLABORADORES[RANGO_EDAD] el rango «DE 40 A 50 AÑOS» empieza en 41: un colaborador de 40 años queda sin rango y no entra en el gráfico RANGOS DE EDAD. Por confirmar si es intencional.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «2 Documentacion Tablero Detalle Colaboradores.docx» / PBIP).
