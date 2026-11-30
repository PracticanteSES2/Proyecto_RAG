---
tablero: TABLERO GESTION HUMANA
pagina: CERTIFICACIONES
nombre_funcional: Control de certificaciones de los colaboradores y su vigencia
bloque: Histórico
tablas: [CERTIFICADOS, COLABORADORES, DATOS PERSONALES, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSectione107f82005d0d74e8c31
---

# CERTIFICACIONES

## Propósito
Muestra el detalle de los colaboradores con certificaciones o cursos realizados y su vigencia, con la distribución de certificaciones vencidas y no vencidas, y filtros por documento, nombre, estado, certificado y área o servicio. Página oculta en el informe; se llega desde GENERAL, COLABORADORES, HIJOS, CONTROL DOCUMENTAL, POLIZAS y VACUNAS.

## Fuentes de datos
- **CERTIFICADOS**: Estudios y certificaciones de los colaboradores: el registro más reciente de cada colaborador y estudio (por vigencia y fecha); una vigencia 1900-01-01 se toma como vacía. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: rn = 1.
- **COLABORADORES**: Colaboradores activos (usu_estado = 1) con contrato actual: documento, nombres, cargo, área o servicio, fecha de nacimiento, estado civil, profesión, fecha de ingreso (inicio del contrato) y cantidad de hijos registrados. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: E.ContratoActual IN(1); usu_estado in (1)
- **DATOS PERSONALES**: Datos personales de los colaboradores (contacto, nacimiento, estado civil, género y soportes de la hoja de vida); sus valores no se documentan. Tabla en Import con consulta SQL a la base DWSES.
- **SERVICIOS**: Áreas o servicios del hospital; gdpnombre es el nombre del área o servicio. Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **Recuento de VENCIDAS**: Certificaciones por estado de vencimiento (VENCIDO o NO VENCIDO). Unidad: certificaciones. Cálculo: COUNT(CERTIFICADOS[VENCIDAS]); CERTIFICADOS[VENCIDAS] es una columna calculada: IF(NOT(ISBLANK(CERTIFICADOS[VIGENCIA])) && TODAY()>CERTIFICADOS[VIGENCIA],"VENCIDO","NO VENCIDO")

## Visuales
- **Tabla DOCUMENTO**: Campos: DOCUMENTO (COLABORADORES[usu_documento]), NOMBRE_COMPLETO (COLABORADORES[NOMBRE_COMPLETO]), ÁREA O SERVICIO (SERVICIOS[GDPNOMBRE]), CERTIFICADO (CERTIFICADOS[NOMBRE_MAYUSC]), VIGENCIA (CERTIFICADOS[VIGENCIA]), Fecha (CERTIFICADOS[Fecha]), Horas1 (CERTIFICADOS[Horas]). Con semáforo en CERTIFICADO, DOCUMENTO, Fecha, Horas1, NOMBRE_COMPLETO, VIGENCIA y ÁREA O SERVICIO.
- **Gráfico circular VENCIMIENTO DE CERTIFICACIONES**: Campos: (CERTIFICADOS[VENCIDAS]), Recuento de VENCIDAS (COUNT(CERTIFICADOS[VENCIDAS]))
- **Segmentaciones**: Filtran la página por SERVICIOS[GDPNOMBRE], COLABORADORES[NOMBRE_COMPLETO], CERTIFICADOS[VENCIDAS], CERTIFICADOS[nombre] y COLABORADORES[usu_documento].
- **Botones de navegación**: Un botón lleva a GENERAL, «DETALLE COLABORADORES» lleva a COLABORADORES, «HIJOS» lleva a HIJOS, «CONTROL DOCUMENTAL» lleva a CONTROL DOCUMENTAL, «POLIZAS» lleva a POLIZAS y «ESQUEMA VACUNACIÓN» lleva a VACUNAS.

## Reglas de negocio
- **Semáforo DOCUMENTO**: El color se toma del campo MIN(CERTIFICADOS[Color_Vigencia]). Sin unidad: el color sale de CERTIFICADOS[Color_Vigencia] (rojo si la certificación venció, amarillo si vence en menos de 90 días). Se aplica en Tabla DOCUMENTO.
- **Semáforo VIGENCIA**: El color se toma del campo MIN(CERTIFICADOS[Color_Vigencia]). Sin unidad: el color sale de CERTIFICADOS[Color_Vigencia] (rojo si la certificación venció, amarillo si vence en menos de 90 días). Se aplica en Tabla DOCUMENTO.
- **Semáforo NOMBRE_COMPLETO**: El color se toma del campo MIN(CERTIFICADOS[Color_Vigencia]). Sin unidad: el color sale de CERTIFICADOS[Color_Vigencia] (rojo si la certificación venció, amarillo si vence en menos de 90 días). Se aplica en Tabla DOCUMENTO.
- **Semáforo ÁREA O SERVICIO**: El color se toma del campo MIN(CERTIFICADOS[Color_Vigencia]). Sin unidad: el color sale de CERTIFICADOS[Color_Vigencia] (rojo si la certificación venció, amarillo si vence en menos de 90 días). Se aplica en Tabla DOCUMENTO.
- **Semáforo CERTIFICADO**: El color se toma del campo MIN(CERTIFICADOS[Color_Vigencia]). Sin unidad: el color sale de CERTIFICADOS[Color_Vigencia] (rojo si la certificación venció, amarillo si vence en menos de 90 días). Se aplica en Tabla DOCUMENTO.
- **Semáforo Fecha**: El color se toma del campo MIN(CERTIFICADOS[Color_Vigencia]). Sin unidad: el color sale de CERTIFICADOS[Color_Vigencia] (rojo si la certificación venció, amarillo si vence en menos de 90 días). Se aplica en Tabla DOCUMENTO.
- **Semáforo Horas1**: El color se toma del campo MIN(CERTIFICADOS[Color_Vigencia]). Sin unidad: el color sale de CERTIFICADOS[Color_Vigencia] (rojo si la certificación venció, amarillo si vence en menos de 90 días). Se aplica en Tabla DOCUMENTO.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «3 Documentacion Tablero Certificaciones.docx» / PBIP).
