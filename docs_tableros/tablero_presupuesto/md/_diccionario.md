---
tablero: PRESUPUESTO
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [PREDICTIVO]
actualizado: 2026-11-12
version: 1
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero PRESUPUESTO: qué es cada tabla, medida y columna clave del modelo «PRESUPUESTO», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **PREDICTIVO**: Tabla del modelo en modo Import, con 11 columnas visibles: AÑO, MES, INGRESOS, COSTOS, UTILIDAD, UNIDAD, Mes_Numero, FECHA, INGRESOS_R, COSTOS_R, UTILIDAD_R. Columnas calculadas: Mes_Numero, FECHA. Qué representa cada fila: por confirmar. Origen: Por confirmar (Import). Granularidad: Por confirmar. Columnas principales: AÑO, COSTOS, COSTOS_R, FECHA, INGRESOS, INGRESOS_R, MES, Mes_Numero y 3 más.

## Columnas calculadas
- **PREDICTIVO[FECHA]**: Por confirmar. Tipo: fecha. Cálculo: `FORMAT(DATE(PREDICTIVO[AÑO],PREDICTIVO[Mes_Numero],1),"DD-MM-YYYY")`. Se usa en: Por confirmar.
- **PREDICTIVO[Mes_Numero]**: Por confirmar. Tipo: entero. Cálculo: `SWITCH ( TRUE(), PREDICTIVO[MES] = "Enero", 1, PREDICTIVO[MES] = "Febrero", 2, PREDICTIVO[MES] = "Marzo", 3, PREDICTIVO[MES] = "Abril", 4, PREDICTIVO[MES] = "Mayo", 5, PREDICTIVO[MES] = "Junio", 6, PREDICTIVO[MES] = "Julio", 7, PREDICTIVO[MES] = "Agosto", 8, PREDICTIVO[MES] = "Septiembre", 9, PREDICTIVO[MES] = "Octubre", 10, PREDICTIVO[MES] = "Noviembre", 11, PREDICTIVO[MES] = "Diciembre", 12 )`. Se usa en: Por confirmar.

## Observaciones
- **Sin informe PBIP**: No se encontró el PBIP del tablero; no se pudo calcular dónde se usa cada campo («Se usa en»).

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/presupuesto.
