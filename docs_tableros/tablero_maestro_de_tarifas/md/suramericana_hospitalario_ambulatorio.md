---
tablero: MAESTRO DE TARIFAS
pagina: SURAMERICANA HOSPITALARIO-AMBULATORIO
nombre_funcional: Tarifas del plan Suramericana hospitalario y ambulatorio
bloque: Histórico
tablas: [CALENDARIO, COSTO_CUPS, DIM_MANUAL, DIM_SERVICIO, FRECUENCIA, Medidas, PLAN DE BENEFICIOS]
actualizado: 2026-11-30
version: 2
id_pagina: 1b8012203b400cd94610
---

# SURAMERICANA HOSPITALARIO-AMBULATORIO

## Propósito
Muestra la tabla del plan de beneficios SURAMERICANA AMBULATORIO y SURAMERICANA HOSPITALARIO (filtro de página sobre PLAN DE BENEFICIOS[NOMBRE_PLAN]) con su tarifa frente a las tarifas ISS y SOAT plenas, el costo actual y la frecuencia, más el conteo total de registros. Página oculta en el informe; se llega desde INICIO.

## Fuentes de datos
- **CALENDARIO**: Calendario de fechas desde 2026-01-01 hasta hoy; filtra FRECUENCIA por fecha. Tabla calculada con DAX: CALENDAR("2026-01-01",TODAY())
- **COSTO_CUPS**: Costo actual y costo histórico totales por CUPS, sumados desde la función planillaUsuario.dbo.VALOR_COSTO_ACTIVIDADES (consulta 1 del Word). Tabla en Import con consulta SQL a la base DWSES.
- **DIM_MANUAL**: Dimensión de manuales tarifarios: un manual por fila. Tabla en Import con consulta SQL a la base DWSES.
- **DIM_SERVICIO**: Servicios IPS activos (GENSERIPS con SIPESTADO = '1'): OID, código de tarifa, CUPS, nombre del servicio (el primero por código), nombre original, descripción CUPS y tipo de servicio; descarta los códigos repetidos con espacios al inicio cuando existe el código limpio y no están en ningún plan (consulta 2 del Word). Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: SER.SIPESTADO = '1'; NOT ( SER.SIPCODIGO <> LTRIM(SER.SIPCODIGO) AND EXISTS ( SELECT 1 FROM DGempres10..GENSERIPS G WITH (NOLOCK) WHERE G.SI…; G.SIPESTADO = '1'; ….
- **FRECUENCIA**: Prestaciones de servicios (PRESTACION_SERVICIOS_DW) desde 2026-01-01: tercero, CUPS o producto, tipo de producto (SUMINISTRO o MEDICAMENTO), cantidad, fecha y si incluye solo CUPS o medicamentos y suministros (consulta 3 del Word). Tabla en Import con consulta SQL a la base dwses. Condiciones SQL: A.FECHA >= '2026-01-01'.
- **Medidas**: Tabla auxiliar que agrupa las medidas del tablero. Tabla calculada con DAX: ROW("Column1", 0)
- **PLAN DE BENEFICIOS**: Tarifa de cada servicio en cada manual tarifario y plan de beneficios: manual, cómo liquida (ISS, SOAT, ISS-2004), código del plan, nombre del contrato, código IPS, CUPS, servicio y VR_CUPS. Para servicios de tipo 1 y 3 VR_CUPS es la tarifa directa del manual; para procedimientos quirúrgicos (tipo 2) suma los conceptos auxiliares del mismo manual (sala, materiales, honorarios de cirujano, anestesiólogo y ayudante, derechos de sala) según las UVR o el grupo quirúrgico (consulta 4 del Word). Tabla en Import con consulta SQL a la base DWSES. Condiciones SQL: SER.SIPESTADO = '1'; B.SIPTIPSER IN (1, 3); B.SIPTIPSER = 2; ….

## Indicadores
- **TOTAL REGISTROS**: Total de registros del plan: códigos IPS distintos del plan de beneficios de la página. Cálculo: DISTINCTCOUNT(PLAN DE BENEFICIOS[COD_IPS])
- **VALOR ISS PLENO**: Tarifa plena ISS del código de tarifa: el valor de ISS_PLENO_MANUAL o, si no hay, el de ISS_PLENO_CODIGO; solo se calcula si el código está en algún plan de beneficios. Cálculo: Medidas[Valor ISS Pleno]; medida: VAR ct = SELECTEDVALUE(DIM_SERVICIO[COD_TARIFA_LIMPIO]) VAR enPlan = CALCULATE(COUNTROWS('PLAN DE BENEFICIOS'), ALL('PLAN DE BENEFICIOS'), 'PLAN DE BENEFICIOS'[COD_LIMPIO] = ct) VAR manual = MAXX(FIL….
- **VALOR SOAT PLENO**: Tarifa plena SOAT: UVB del código en SOAT_UVB_BD multiplicadas por 12.110 (valor de la UVB escrito en la fórmula), redondeado a la centena. Cálculo: Medidas[Valor SOAT Pleno]; medida: VAR ct = SELECTEDVALUE(DIM_SERVICIO[COD_TARIFA_LIMPIO]) VAR valorUVB = 12110 VAR uvb = LOOKUPVALUE(SOAT_UVB_BD[UVB], SOAT_UVB_BD[CODIGO_SOAT], ct) RETURN IF(uvb > 0, ROUND(uvb * valorUVB, -2))
- **COSTO ACTUAL**: Costo actual del CUPS según el costeo de actividades (suma de COSTOACTUAL de VALOR_COSTO_ACTIVIDADES). Cálculo: SUM(COSTO_CUPS[COSTO_ACTUAL_TOTAL])
- **FRECUENCIA**: Cantidad de veces que se prestó el servicio desde 2026-01-01 (prestaciones de servicios). Cálculo: SUM(FRECUENCIA[CANTIDAD])
- **SURAMERICANA HOSPITALARIO**: Tarifa del servicio en el plan de beneficios Suramericana hospitalario (código de plan MP5912). Si el manual del plan tiene FACTOR_ISS, es [Valor ISS Pleno] por ese factor; si no, el VR_CUPS del plan para el código de tarifa; si el servicio no tiene tarifa en el plan muestra «NO CONTRATADO». Cálculo: Medidas[Suramericana Hospitalario]; medida: VAR ct = SELECTEDVALUE(DIM_SERVICIO[COD_TARIFA_LIMPIO]) VAR vr = CALCULATE(MAX('PLAN DE BENEFICIOS'[VR_CUPS]), ALL('PLAN DE BENEFICIOS'), 'PLAN DE BENEFICIOS'[COD_LIMPIO] = ct, 'PLAN DE BENEFICIOS'[C….
- **SURAMERICANA AMBULATORIO**: Tarifa del servicio en el plan de beneficios Suramericana ambulatorio (código de plan MP5913). Si el manual del plan tiene FACTOR_ISS, es [Valor ISS Pleno] por ese factor; si no, el VR_CUPS del plan para el código de tarifa; si el servicio no tiene tarifa en el plan muestra «NO CONTRATADO». Cálculo: Medidas[Suramericana Ambulatorio]; medida: VAR ct = SELECTEDVALUE(DIM_SERVICIO[COD_TARIFA_LIMPIO]) VAR vr = CALCULATE(MAX('PLAN DE BENEFICIOS'[VR_CUPS]), ALL('PLAN DE BENEFICIOS'), 'PLAN DE BENEFICIOS'[COD_LIMPIO] = ct, 'PLAN DE BENEFICIOS'[C….

## Visuales
- **Tarjeta TOTAL REGISTROS**: Campos: TOTAL REGISTROS (DISTINCTCOUNT(PLAN DE BENEFICIOS[COD_IPS]))
- **Tabla PLAN DE BENEFICIOS SURAMERICANA HOSPITALARIO - AMBULATORIO**: Campos: CUPS (DIM_SERVICIO[CUPS]), COD IPS (DIM_SERVICIO[COD_TARIFA]), DESCRIPCION CUPS (DIM_SERVICIO[DESCRIPCION_CUPS]), DESCRIPCION SES (DIM_SERVICIO[SERVICIO]), AGRUPADOR (DIM_SERVICIO[AGRUPADOR]), VALOR ISS PLENO (Medidas[Valor ISS Pleno]), VALOR SOAT PLENO (Medidas[Valor SOAT Pleno]), COSTO ACTUAL (SUM(COSTO_CUPS[COSTO_ACTUAL_TOTAL])), FRECUENCIA (SUM(FRECUENCIA[CANTIDAD])), SURAMERICANA HOSPITALARIO (Medidas[Suramericana Hospitalario]), SURAMERICANA AMBULATORIO (Medidas[Suramericana Ambulatorio]). Filtros: DIM_SERVICIO[COD_TARIFA] no está vacío; Medidas[Esta en plan filtrado] = 1.
- **Segmentaciones**: Filtran la página por DIM_MANUAL[MANUAL_NOMBRE], DIM_SERVICIO[AGRUPADOR], CALENDARIO[Año], CALENDARIO[Mes] y DIM_SERVICIO[COD_IPS_DESCRIPCION].
- **Botones de navegación**: Un botón lleva a INICIO.

## Reglas de negocio
- **Filtro de página**: PLAN DE BENEFICIOS[NOMBRE_PLAN] en ('SURAMERICANA AMBULATORIO', 'SURAMERICANA HOSPITALARIO')

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página. Por confirmar.

## Historial de cambios
- **2026-11-30 · v1**: Borrador generado automáticamente a partir del PBIP.
- **2026-11-30 · v2**: Propósito, fuentes e indicadores completados (fuente: PBIP; el Word no documenta esta página).
