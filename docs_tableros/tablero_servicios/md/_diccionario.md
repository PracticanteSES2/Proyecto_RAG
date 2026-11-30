---
tablero: TABLERO SERVICIOS
pagina: DICCIONARIO
nombre_funcional: Diccionario de variables del tablero
bloque: Diccionario
tablas: [FACT_SERVICIOS]
actualizado: 2026-11-30
version: 3
---

# DICCIONARIO

## Propósito
Diccionario de variables del tablero TABLERO SERVICIOS: qué es cada tabla, medida y columna clave del modelo «TABLERO_SERVICIOS», con su cálculo y dónde se usa. Se genera del modelo y de los visuales; las descripciones de negocio marcadas «Por confirmar» las completa quien conoce el tablero.

## Tablas
- **FACT_SERVICIOS**: Tabla del modelo en modo Import, con 20 columnas visibles: Oid, TipoFactura, FechaInicio, FechaFin, Consumo, Valor, ValorEmas, OidUsuario, FechaRegistro, SERVICIO, DIAS_MES, CONSUMO_PROMEDIO_DIA, NumeroFactura, TipoFacturaAgua, Mes, IndiceAgua, EtiquetaFacturaPersonalizada, VLR_TOTAL, ConsumoTotalMes, PROP_CONSUMO. Columnas calculadas: SERVICIO, DIAS_MES, CONSUMO_PROMEDIO_DIA, Mes, IndiceAgua, EtiquetaFacturaPersonalizada, VLR_TOTAL, ConsumoTotalMes, PROP_CONSUMO. Qué representa cada fila: un registro de planillausuario.dbo.ft_general (consulta `select *` a otro servidor enlazado); por las columnas, una factura de servicio público con su tipo, periodo (FechaInicio a FechaFin), consumo y valor. Origen: consulta SQL sobre planillausuario.dbo.ft_general de un servidor enlazado, desde la base DWSES (Import). Granularidad: una fila por registro de ft_general. Columnas principales: Consumo, CONSUMO_PROMEDIO_DIA, ConsumoTotalMes, DIAS_MES, EtiquetaFacturaPersonalizada, FechaFin, FechaInicio, FechaRegistro y 12 más.

## Columnas calculadas
- **FACT_SERVICIOS[CONSUMO_PROMEDIO_DIA]**: FACT_SERVICIOS[Consumo] dividido entre FACT_SERVICIOS[DIAS_MES]; en AGUA se rotula «CONSUMO M3 DÍA» y en LUZ y GAS «PROMEDIO DIA». Tipo: decimal. Cálculo: `FACT_SERVICIOS[Consumo]/FACT_SERVICIOS[DIAS_MES]`. Se usa en: AGUA › Matriz «FACTURA»; LUZ › Tabla «DESDE»; GAS › Tabla «DESDE».
- **FACT_SERVICIOS[ConsumoTotalMes]**: Suma de FACT_SERVICIOS[Consumo] de todas las filas con el mismo FACT_SERVICIOS[Mes] (ALLEXCEPT por Mes), sin distinguir el tipo de servicio. Tipo: entero. Cálculo: `CALCULATE( SUM(FACT_SERVICIOS[Consumo]), ALLEXCEPT(FACT_SERVICIOS, FACT_SERVICIOS[Mes]) )`. Se usa en: no aparece en visuales ni filtros del informe.
- **FACT_SERVICIOS[DIAS_MES]**: Número de días del mes de FACT_SERVICIOS[FechaInicio] (día del último día del mes). Tipo: entero. Cálculo: `DAY(EOMONTH(FACT_SERVICIOS[FechaInicio],0))`. Se usa en: no aparece en visuales ni filtros del informe.
- **FACT_SERVICIOS[EtiquetaFacturaPersonalizada]**: Etiqueta fija por número de factura: 44459 → «FACTURA 1 (44459)», 87795 → «FACTURA 2 (87795)», 44840 → «FACTURA 3 (44840)»; las demás «Otro». En AGUA se rotula «FACTURA». Tipo: texto. Cálculo: `SWITCH( TRUE(), FACT_SERVICIOS[NumeroFactura] = 44459, "FACTURA 1 (44459)", FACT_SERVICIOS[NumeroFactura] = 87795, "FACTURA 2 (87795)", FACT_SERVICIOS[NumeroFactura] = 44840, "FACTURA 3 (44840)", "Otro" )`. Se usa en: AGUA › Matriz «FACTURA»; AGUA › Gráfico de líneas «FechaFin Mes».
- **FACT_SERVICIOS[IndiceAgua]**: Posición ascendente del número de factura entre las facturas de agua (TipoFactura = 1) del mismo FACT_SERVICIOS[Mes]. Tipo: entero. Cálculo: `RANKX( FILTER( FACT_SERVICIOS, FACT_SERVICIOS[Mes] = EARLIER(FACT_SERVICIOS[Mes]) && FACT_SERVICIOS[TipoFactura] = 1 ), FACT_SERVICIOS[NumeroFactura], , ASC )`. Se usa en: no aparece en visuales ni filtros del informe.
- **FACT_SERVICIOS[Mes]**: Texto «mmm-aa» con el mes de FACT_SERVICIOS[FechaFin]; en AGUA se rotula «MES». Tipo: texto. Cálculo: `FORMAT([FechaFin], "MMM-yy")`. Se usa en: AGUA › Matriz «FACTURA».
- **FACT_SERVICIOS[PROP_CONSUMO]**: FACT_SERVICIOS[VLR_TOTAL] dividido entre FACT_SERVICIOS[ConsumoTotalMes]; en AGUA se suma y se rotula «$/M3». Tipo: decimal. Cálculo: `FACT_SERVICIOS[VLR_TOTAL]/FACT_SERVICIOS[ConsumoTotalMes]`. Se usa en: AGUA › Matriz «FACTURA».
- **FACT_SERVICIOS[SERVICIO]**: «AGUA» si FACT_SERVICIOS[TipoFactura] = 1, «LUZ» si es 2 y «GAS» si es 3; cada página filtra uno. Tipo: texto. Cálculo: `IF(FACT_SERVICIOS[TipoFactura]=1, "AGUA",IF(FACT_SERVICIOS[TipoFactura]=2,"LUZ",IF(FACT_SERVICIOS[TipoFactura]=3,"GAS")))`. Se usa en: AGUA › Filtro de la página; AGUA › Gráfico de líneas «FechaFin Mes»; LUZ › Filtro de la página; LUZ › Gráfico de líneas «FechaFin Mes»; GAS › Filtro de la página; GAS › Gráfico de líneas «FechaFin Mes».
- **FACT_SERVICIOS[VLR_TOTAL]**: FACT_SERVICIOS[Valor] más FACT_SERVICIOS[ValorEmas]; en AGUA se rotula «VALOR». Tipo: entero. Cálculo: `FACT_SERVICIOS[Valor]+FACT_SERVICIOS[ValorEmas]`. Se usa en: AGUA › Matriz «FACTURA».

## Columnas clave
- **FACT_SERVICIOS[Consumo]**: Consumo registrado en la factura; se suma como «CONSUMO» y «CONSUMO TOTAL». En AGUA los rótulos lo expresan en m³; en LUZ y GAS la unidad no consta. Tipo: entero. Se usa en: AGUA › Matriz «FACTURA»; AGUA › Gráfico de líneas «FechaFin Mes»; LUZ › Tabla «DESDE»; LUZ › Gráfico de líneas «FechaFin Mes»; GAS › Tabla «DESDE»; GAS › Gráfico de líneas «FechaFin Mes».
- **FACT_SERVICIOS[FechaFin]**: Fecha final del periodo facturado; alimenta los segmentadores de año y mes, el eje de los gráficos de líneas y FACT_SERVICIOS[Mes]. En LUZ y GAS se rotula «HASTA». Tipo: fecha. Se usa en: AGUA › Segmentación de FACT_SERVICIOS[FechaFin] (Año); AGUA › Segmentación de FACT_SERVICIOS[FechaFin] (Mes); AGUA › Gráfico de líneas «FechaFin Mes»; LUZ › Segmentación de FACT_SERVICIOS[FechaFin] (Año); LUZ › Segmentación de FACT_SERVICIOS[FechaFin] (Mes); LUZ › Tabla «DESDE» y 5 más.
- **FACT_SERVICIOS[FechaInicio]**: Fecha inicial del periodo facturado; define FACT_SERVICIOS[DIAS_MES]. En LUZ y GAS se rotula «DESDE». Tipo: fecha. Se usa en: LUZ › Tabla «DESDE»; GAS › Tabla «DESDE».
- **FACT_SERVICIOS[TipoFactura]**: Código del servicio: 1 agua, 2 luz y 3 gas (según FACT_SERVICIOS[SERVICIO]). Tipo: entero. Se usa en: AGUA › Matriz «FACTURA»; LUZ › Tabla «DESDE»; GAS › Tabla «DESDE».
- **FACT_SERVICIOS[Valor]**: Valor de la factura sin ValorEmas; se suma como «VALOR» en LUZ, GAS y el gráfico circular de AGUA. Tipo: entero. Se usa en: AGUA › Gráfico circular «VALOR»; LUZ › Tabla «DESDE»; GAS › Tabla «DESDE».

## Observaciones
- **ConsumoTotalMes mezcla servicios**: FACT_SERVICIOS[ConsumoTotalMes] suma el consumo de todos los servicios del mes (agua, luz y gas), así que [PROP_CONSUMO] («$/M3» en AGUA) divide el valor del agua entre un consumo que incluye otras unidades. Por confirmar si debe limitarse al mismo TipoFactura.
- **Facturas con etiqueta fija**: FACT_SERVICIOS[EtiquetaFacturaPersonalizada] nombra solo las facturas 44459, 87795 y 44840; una factura nueva aparece como «Otro» hasta que se edite la fórmula.

## Historial de cambios
- **2026-11-12 · v1**: Esqueleto generado desde data/model_metadata/tablero_servicios.
- **2026-11-30 · v2**: Esqueleto actualizado con el modelo: 5 entradas nuevas y 0 obsoletas.
- **2026-11-30 · v3**: Se completaron desde el PBIP 18 entradas: dónde se usa cada medida y columna, unidades con evidencia (formato o DATEDIFF), origen SQL de las tablas y lo que calculan las columnas derivadas; el significado de negocio sigue por confirmar (fuente: PBIP «TABLERO_SERVICIOS»).
