---
tablero: TABLERO ENCUESTAS
pagina: ENCUESTAS
nombre_funcional: Por confirmar
bloque: Histórico
tablas: [Calendario, ENCUESTAS_2026]
actualizado: 2026-11-30
version: 2
id_pagina: 3d3f757e8c076ba7b233
---

# ENCUESTAS

## Propósito
Muestra los visuales Tarjeta % Buenas, Gráfico de anillos DISTRUBUCION DE RESPUESTAS. Tiene segmentaciones para filtrar la página. Página oculta en el informe; se llega desde NPS GENERAL .

## Fuentes de datos
- **Calendario**: Origen: tabla calculada con DAX `CALENDAR("2025-01-01",DATE(YEAR(TODAY()),12,31))` (Import). Tabla calculada con DAX: CALENDAR("2025-01-01",DATE(YEAR(TODAY()),12,31))
- **ENCUESTAS_2026**: Origen: consulta SQL sobre PlanillaUsuario.dbo.Ec_Urgencias, encuestas, planillaUsuario.dbo.Preguntas, planillaUsuario.dbo.Parametros, planillaUsuario.dbo.TipoEncuesta en la base DWSES (Import). Condiciones SQL: OidIngreso <> 0; tel.GENPACIEN = i.Oid; a.OidTipoEncuesta IN (0,11,12,13,14,15); ….

## Indicadores
- **% Buenas**: Muestra la medida [% Buenas]. Divide las filas de ENCUESTAS_2026 con RESPUESTA Excelente, Muy Bueno, Bueno o Si entre las filas con RESPUESTA Si, Excelente, No, Muy Malo, Regular, Malo, Bueno o Muy Bueno; ambos conteos se limitan a 36 preguntas de ENCUESTA_SATISFACCIÓN[OID_PREGUNTA] (245 a 250, 253 a 266, 268 a 278 y 282 a 286). Unidad: porcentaje (formato 0.00 %). Cálculo: ENCUESTAS_2026[% Buenas]; medida: VAR Buenas = CALCULATE( COUNTROWS('ENCUESTAS_2026'), 'ENCUESTAS_2026'[RESPUESTA] IN {"Excelente", "Muy Bueno", "Bueno", "Si"}, 'ENCUESTA_SATISFACCIÓN'[OID_PREGUNTA] in {271,269,268,272,273,274,270,24….
- **Recuento de OidIngreso**: Calcula el conteo de valores distintos de la columna OidIngreso de ENCUESTAS_2026. Unidad: cantidad (conteo). Cálculo: DISTINCTCOUNT(ENCUESTAS_2026[OidIngreso]).

## Visuales
- **Tarjeta % Buenas**: Campos: % Buenas (ENCUESTAS_2026[% Buenas])
- **Gráfico de anillos DISTRUBUCION DE RESPUESTAS**: Campos: RESPUESTA (ENCUESTAS_2026[RESPUESTA]), Recuento de OidIngreso (DISTINCTCOUNT(ENCUESTAS_2026[OidIngreso])). Filtros: ENCUESTAS_2026[RESPUESTA] no en (vacío, '0', '1', '10', '2', '3', '4', '5', '6', '7', '8', '9', 'Permiso Especial PT= Permiso por protecci', 'No Aplica')
- **Segmentaciones**: Filtran la página por ENCUESTAS_2026[TIPO_ENCUESTA_CORTO], ENCUESTAS_2026[PREGUNTAS], Calendario[Date] (Año), Calendario[Date] (Mes), ENCUESTAS_2026[AREA_SERVICIO] y ENCUESTAS_2026[TERNOMCOM].
- **Botones de navegación**: Un botón lleva a NPS GENERAL , «AMBULATORIO» lleva a GLOBAL, «TERAPIA FISICA» lleva a GLOBAL, «MADRE CANGURO» lleva a GLOBAL, «GENERAL» lleva a GLOBAL, «QUIMIOTERAPIA» lleva a GLOBAL, «HOSPITALIZACION PARCIAL» lleva a GLOBAL, «HOSPITLIZACION PARCIIAL» lleva a GLOBAL, «LABORATORIO» lleva a GLOBAL, «UCI» lleva a GLOBAL, «IMAGENES» lleva a GLOBAL, «NEONATOS» lleva a GLOBAL, «PATOLOGÍA» lleva a GLOBAL, «GINECO» lleva a GLOBAL, «CIRUGIA» lleva a GLOBAL, «RADIOTERAPIA» lleva a GLOBAL, «CARDIONEUROVASCULAR» lleva a GLOBAL, «URGENCIAS» lleva a GLOBAL, «MEDICINA NUCLEAR» lleva a GLOBAL, «ATENCION DOMICILIARIA» lleva a GLOBAL, «ATENCION PREFERENCIAL» lleva a GLOBAL y «HOSPITALIZACION» lleva a GLOBAL.

## Reglas de negocio
- **Filtro de página**: ENCUESTAS_2026[PREGUNTAS] no en ('Agradecemos mucho su valoración. ¿Podría anotarnos en este espacio las razones que tuvo en cuenta para dar su calificación o brindarnos una sugerencia para mejorar?', 'En una escala de 0 a 10, donde 0 es "No lo recomendaría" y 10 "Lo recomendaría activamente". ¿Qué tanto recomendaría S.E.S. Hospital Universitario de Caldas en caso que un familiar, un colega o un amigo necesitara atención en salud?', 'En una escala de 0 a 10, donde cero es "no lo recomendaría" y diez "lo recomendaría activamente", ¿qué tanto recomendaría al SES-Hospital Universitario de Caldas en caso que un familiar, un colega o un amigo necesitara atención en salud?', 'Agradecemos mucho su valoración. ¿Podría anotarnos en este espacio las razones que tuvo en cuenta para dar su calificación?')
- **Filtro de página (2)**: ENCUESTAS_2026[AREA_SERVICIO] no está vacío.

## Observaciones
- **Bloque deducido**: Se asignó el bloque Histórico según el modo de las tablas de la página (Import).

## Historial de cambios
- **2026-11-12 · v1**: Página registrada desde el catálogo de enlaces de Power BI; contenido por confirmar.
- **2026-11-30 · v2**: Contenido completado desde el PBIP: fuentes, indicadores (qué calcula cada uno según su DAX), visuales, filtros, navegación y semáforos (fuente: PBIP).
