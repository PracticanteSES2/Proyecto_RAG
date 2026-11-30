---
tablero: TABLERO GESTION HUMANA
pagina: POLIZAS
nombre_funcional: Pólizas de los colaboradores y su estado de vencimiento
bloque: Histórico
tablas: [COLABORADORES, POLIZAS, SERVICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: ReportSection1ad40c9026c86d642a7f
---

# POLIZAS

## Propósito
Muestra las pólizas de los colaboradores, su aseguradora, el área a la que pertenecen y la fecha de fin, con la distribución de pólizas vigentes, vencidas y próximas a vencer. Sirve para controlar el estado de las pólizas de cada empleado. Página oculta en el informe; se llega desde GENERAL, COLABORADORES, HIJOS, CERTIFICACIONES, CONTROL DOCUMENTAL y VACUNAS.

## Fuentes de datos
- **COLABORADORES**: Colaboradores activos (usu_estado = 1) con contrato actual: documento, nombres, cargo, área o servicio, fecha de nacimiento, estado civil, profesión, fecha de ingreso (inicio del contrato) y cantidad de hijos registrados. Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: E.ContratoActual IN(1); usu_estado in (1)
- **POLIZAS**: Pólizas de los colaboradores con aseguradora (GDENOMBRE), fechas de inicio y fin y estado de vencimiento. Tabla en Import con consulta SQL a la base DWSES.
- **SERVICIOS**: Áreas o servicios del hospital; gdpnombre es el nombre del área o servicio. Tabla en Import con consulta SQL a la base DWSES.

## Indicadores
- **CANTIDAD**: Pólizas por estado de vencimiento (VIGENTE, VENCIDA o VENCE EN 2 MESES O MENOS). Unidad: pólizas. Cálculo: COUNT(POLIZAS[VENCIMIENTOS_POL]); POLIZAS[VENCIMIENTOS_POL] es una columna calculada: IF(POLIZAS[VENCIMIENTO_POLIZA]=0,"VIGENTE",IF(POLIZAS[VENCIMIENTO_POLIZA]=1,"VENCIDA",IF(POLIZAS[VENCIMIENTO_POLIZA]=2,"VENCE EN 2 MESES O MENOS")))

## Visuales
- **Tabla usu_oid**: Campos: usu_oid (COLABORADORES[usu_oid]), DOCUMENTO (COLABORADORES[usu_documento]), NOMBRE COMPLETO (COLABORADORES[NOMBRE_COMPLETO]), ASEGURADORA (POLIZAS[GDENOMBRE]), ÁREA O SERVICIO (SERVICIOS[GDPNOMBRE]), FECHA FIN POLIZA (POLIZAS[FechaFin]). Con semáforo en FECHA FIN POLIZA.
- **Gráfico circular VENCIMIENTOS**: Campos: VENCIMIENTOS (POLIZAS[VENCIMIENTOS_POL]), CANTIDAD (COUNT(POLIZAS[VENCIMIENTOS_POL]))
- **Segmentaciones**: Filtran la página por COLABORADORES[usu_documento], COLABORADORES[NOMBRE_COMPLETO], SERVICIOS[GDPNOMBRE] y POLIZAS[VENCIMIENTOS_POL].
- **Botones de navegación**: Un botón lleva a GENERAL, «DETALLE COLABORADORES» lleva a COLABORADORES, «HIJOS» lleva a HIJOS, «CONTROL DOCUMENTAL» lleva a CONTROL DOCUMENTAL, «CERTIFICACIONES» lleva a CERTIFICACIONES y «ESQUEMA VACUNACIÓN» lleva a VACUNAS.

## Reglas de negocio
- **Semáforo FECHA FIN POLIZA**: Rojo igual a 1 y amarillo igual a 2 sobre la suma de POLIZAS[VENCIMIENTO_POLIZA] (1 = vencida, 2 = vence en menos de 2 meses); sin unidad, es un código. Se aplica en Tabla usu_oid.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).
- **Próximas a vencer**: La documentación del propietario habla de pólizas próximas a vencer; en el PBIP son las que vencen en menos de 2 meses (DATEDIFF en meses calendario).
- **Una póliza por colaborador**: En el modelo, COLABORADORES[usu_oid] → POLIZAS[OidUsuario] es una relación uno a uno. Por confirmar cómo se muestran los colaboradores con más de una póliza.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP (indicadores, visuales, filtros y navegación) y propósito y fuentes desde la documentación del propietario (fuente: Word «5 Documentacion Tablero Polizas.docx» / PBIP).
