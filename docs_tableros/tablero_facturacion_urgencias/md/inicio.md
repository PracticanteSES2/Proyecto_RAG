---
tablero: TABLERO FACTURACION URGENCIAS
pagina: INICIO
nombre_funcional: Panel de control de ingresos, facturación y cierre de cuentas de urgencias
bloque: Histórico
tablas: [CALENDARIO, INGRESOS, INGRESOS_ANULADOS, INGRESOS_FACTURADOS, INICIO_TRATAMIENTO, PACIENTES HOSPITALIZADOS]
actualizado: 2026-11-30
version: 2
id_pagina: aeacbea361489367daa4
---

# INICIO

## Propósito
Panel de control de ingresos, facturación y cierre de cuentas hospitalarias: monitorea la eficiencia del proceso de facturación desde el ingreso del paciente hasta el cierre de la cuenta. Muestra tarjetas de ingresos, facturación, anulaciones, tiempos y diferidos de consulta prioritaria, y tablas de ingresos y facturas por facturador. Es la página visible del tablero; sus botones llevan a las demás páginas.

## Fuentes de datos
- **CALENDARIO**: Tabla calculada con DAX `CALENDAR("2024-01-01",TODAY())`: un día por fila desde 2024-01-01 hasta hoy; filtra las demás tablas por su fecha.
- **INGRESOS**: Consulta SQL en Import a la base DWSES (ADNINGRESO con factura, egreso, usuario del ingreso, usuario de la factura y orden de salida): ingresos desde 2024-01-01 hasta hoy, con estado, anulación y tiempos de cierre.
- **INGRESOS_FACTURADOS**: Consulta SQL en Import a la base DWSES: facturas con fecha desde 2024-01-01 hasta hoy de ingresos del área de servicio 2, con facturador, estado y tiempos.
- **INGRESOS_ANULADOS**: Consulta SQL en Import a la base DWSES: anulaciones de ingreso cuyo motivo contiene «PRIORI» (consulta prioritaria), desde 2024-01-01 hasta hoy.
- **INICIO_TRATAMIENTO**: Consulta SQL en Import a la base DWSES: ingresos desde 2024-01-01 con su primer folio de historia clínica del área de servicio 2 y su primera estancia, y los minutos entre ambos.
- **PACIENTES HOSPITALIZADOS**: Consulta SQL en Import a la base DWSES: ingresos de tipo 2 (AINTIPING = 2, AINURGCON = 0) de las áreas de servicio 2 y 42 desde 2024-01-01, con aseguradora y área.

## Indicadores
- **INGRESOS**: Número de ingresos distintos. Unidad: ingresos. Cálculo: DISTINCTCOUNT(INGRESOS[INGRESO]).
- **INGRESOS FACTURADOS**: Ingresos en estado facturado con factura no anulada. Unidad: ingresos. Cálculo: SUM(INGRESOS_FACTURADOS[FACTURAD0]).
- **EGRESOS URGENCIAS**: Número de filas (facturas) de INGRESOS_FACTURADOS. Unidad: facturas. Cálculo: SUM(INGRESOS_FACTURADOS[INGRESO2]).
- **PACIENTES HOSPITALIZADOS**: Número de ingresos del área URGENCIAS en PACIENTES HOSPITALIZADOS. Unidad: ingresos. Cálculo: COUNT(PACIENTES HOSPITALIZADOS[PACNUMDOC]) con GASNOMBRE = 'URGENCIAS'.
- **PROPORCIÓN INGRESOS FACTURADOS**: Proporción de ingresos facturados. Unidad: porcentaje. Medida [PROP_FACTURADOS].
- **FACTURAS ANULADAS**: Número de facturas anuladas del área de servicio 2. Unidad: facturas. Cálculo: SUM(INGRESOS[ANULADOS]) con INGRESOS[GENARESER] = 2.
- **PROPORCIÓN INGRESOS ANULADOS**: Facturas anuladas sobre ingresos. Unidad: porcentaje. Medida [PROP_ANULADOS].
- **TIEMPO PROMEDIO CIERRE FACTURA (DÍAS)**: Días promedio entre el egreso y la factura. Unidad: días. Cálculo: AVERAGE(INGRESOS[TIEMPO_CIERRE_FACTURA]) con valores de 0 o más.
- **INGRESOS DIFERIDOS DE CONSULTA PRIORITARIA**: Ingresos anulados con motivo de consulta prioritaria. Unidad: ingresos. Cálculo: DISTINCTCOUNT(INGRESOS_ANULADOS[INGRESO]).
- **TIEMPO PARA INICIO DE TRATAMIENTO**: Minutos promedio entre el primer folio (consulta) y el ingreso a la primera estancia. Unidad: minutos. Cálculo: AVERAGE(INICIO_TRATAMIENTO[TIEMPO_INGRESO]).
- **PROPORCIÓN INGRESOS DIFERIDOS DE PRIORITARIAS**: Diferidos de consulta prioritaria sobre ingresos. Unidad: porcentaje. Medida [PRP_DIFERIDOS].
- **TIEMPO ENTRE ORDEN SALIDA Y CIERRE FACTURA (DÍAS)**: Días promedio entre la orden de salida y la factura. Unidad: días. Cálculo: AVERAGE(INGRESOS[TIEMPO_SALIDA_FACTURA]).

## Visuales
- **Tarjetas de indicadores**: INGRESOS, INGRESOS FACTURADOS, EGRESOS URGENCIAS, PACIENTES HOSPITALIZADOS, PROPORCIÓN INGRESOS FACTURADOS ([PROP_FACTURADOS]), FACTURAS ANULADAS, PROPORCIÓN INGRESOS ANULADOS ([PROP_ANULADOS]), TIEMPO PROMEDIO CIERRE FACTURA (DÍAS), INGRESOS DIFERIDOS DE CONSULTA PRIORITARIA, TIEMPO PARA INICIO DE TRATAMIENTO, PROPORCIÓN INGRESOS DIFERIDOS DE PRIORITARIAS ([PRP_DIFERIDOS]) y TIEMPO ENTRE ORDEN SALIDA Y CIERRE FACTURA (DÍAS).
- **Tabla FACTURADOR**: Ingresos por facturador que hizo el ingreso: INGRESOS[FACTURADOR_INGRESO] y DISTINCTCOUNT(INGRESOS[INGRESO]), con total.
- **Tabla FACTURADOR1**: Facturas por facturador: INGRESOS_FACTURADOS[FACTURADOR] y FACTURADOS (SUM(INGRESOS_FACTURADOS[FACTURAD0])), con total.
- **Segmentaciones**: Año, Mes y Día de CALENDARIO[Date].
- **Botones de navegación**: INGRESOS FACTURADOS, FACTURAS ANULADAS, TIEMPO DE CIERRE FACTURAS (TIEMPO PROMEDIO FACTURACION), PRODUCTIVIDAD FACTURADORES, FACTURACION PENDIENTE (INGRESOS PENDIENTES DE FACTURACION), PACIENTES EN URGENCIAS, INGRESOS ANULADOS, INICIO DEL TRATAMIENTO (TIEMPO INICIO TRATAMIENTO), TIEMPO ENTRE SALIDA Y CIERRE DE FACTURA, COMPARATIVO DE INGRESOS POR AÑO (COMPARATIVO INGRESOS ANUALES) y CONSULTAS URGENCIOLOGIA (CONSULTAS URGENCIOLOGOS).

## Reglas de negocio
- **Filtro de facturadores**: Las tarjetas INGRESOS, INGRESOS FACTURADOS y EGRESOS URGENCIAS y las tablas FACTURADOR y FACTURADOR1 cuentan solo una lista fija de facturadores escrita en el filtro del visual (FACTURADOR_INGRESO o FACTURADOR).
- **Facturador por periodo**: En INGRESOS, el facturador del ingreso se deja vacío para algunos usuarios fuera de su periodo de trabajo (fechas de corte en 2026 escritas en la consulta SQL).
- **Ingreso facturado**: FACTURAD0 vale 1 si el ingreso está en estado facturado (AINESTADO = 1) y la factura no está anulada (SFADOCANU distinto de 1).

## Observaciones
- **Lista fija de facturadores**: Un facturador nuevo no aparece en las tarjetas ni en las tablas hasta que se agregue al filtro del visual.
- **EGRESOS URGENCIAS**: La tarjeta suma una fila por factura de INGRESOS_FACTURADOS (área de servicio 2); el Word la presenta como egresos de urgencias.

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado: propósito, fuentes, indicadores, visuales, filtros y navegación (fuente: Word «1 Documentacion Tablero Facturación Urgencias - Inicio.docx» / PBIP).
