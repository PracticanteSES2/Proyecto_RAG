---
tablero: TABLERO DE ATENCIONES INSTITUCIONALES
pagina: INDICADORES
nombre_funcional: Egresos, estancia, ocupación y giro cama institucionales
bloque: Histórico
tablas: [FACT_EGRESOS, FACT_ESTANCIA, PORCENTAJE_OCUPACIONAL, DIM_SERVICIO, TERCERO, Calendario]
actualizado: 2026-11-30
version: 5
---

# INDICADORES

## Propósito
Página principal del tablero. Muestra mes a mes, comparando los dos últimos años, los egresos, el promedio de estancia, el porcentaje ocupacional y el giro cama de la institución o de una vista de servicios. Desde aquí se navega a las páginas de cada servicio.

## Fuentes de datos
- **FACT_EGRESOS**: Egresos con ingreso, entidad, cama, servicio, servicio homologado, tipo de egreso (EGRESO_PUERTA) y fechas de epicrisis y de facturación; se une al Calendario por la fecha de egreso de facturación.
- **FACT_ESTANCIA**: Estancias por cama con días y horas de estancia y servicio homologado.
- **PORCENTAJE_OCUPACIONAL**: Ocupación de camas por día (cama, servicio, fecha) para el cálculo del porcentaje ocupacional.

## Indicadores
- **Egresos**: Número de egresos del periodo. Tarjeta «EGRESOS» con COUNT(FACT_EGRESOS[INGRESO]) y filtro de visual SERVICIO_HOMOLOGADO distinto de URGENCIAS y URGENCIAS 2 SUR. El gráfico «EGRESOS» usa [AÑO ANTERIOR1] (ingresos distintos con egreso en el año anterior) y [AÑO ACTUAL1] (ingresos con egreso en el año en curso), por fecha EGRESO_EPICRISIS, sin servicios de urgencias.
- **Capacidad instalada**: Número de camas instaladas. Tarjeta «CAPACIDAD INSTALADA» con DISTINCTCOUNT(CAMAS[HCACODIGO]), sin camas en estado 6, sin códigos que contienen EXP, PRO u OH y sin el servicio QUIROFANO.
- **Promedio de estancia**: Días de estancia por egreso. El gráfico «PROMEDIO ESTANCIA» usa [PROMEDIO_ESTANCIA_TOTAL] = DIVIDE([DIAS_ESTANCIA_TOTAL], [Total_Egresos_Unificado]) y el gráfico «PROMEDIO ESTANCIA URGENCIAS» usa [PROMEDIO_ESTANCIA_URGENCIAS] = DIVIDE([HORAS_ESTANCIA_URGENCIAS], [Total_Egresos_Unificado]). La medida PROMEDIO_ESTANCIA que cita la documentación ya no está en el modelo.
- **Estancia validada**: Suma de días de estancia; en URGENCIAS, URGENCIAS SALA AZUL, BOTON AZUL 3 PISO y URGENCIAS BOTON AZUL suma horas y las divide entre 24 (medida ESTANCIA_VALIDADA).
- **Porcentaje ocupacional**: Días cama ocupados entre días cama disponibles. El gráfico usa [PORCENTAJE_OCUPACIONAL_TOTAL] = DIVIDE([CAMAS_OCUPADAS], [CAMAS_DISPONIBLES]), sin ATENCION DOMICILIARIA, BLOQUEAR-UNIDAD POLIVALENTE, BOTON AZUL 3 PISO, HOSPITALIZACION PARCIAL, IMAGENES, QUIROFANO, SALA AZUL 3 PISO, UNIDAD NEUROCARDIOVASCULAR ni vacíos.
- **Giro cama**: Egresos por cama. Medida GIRO_CAMA1 (confirmada en el PBIP): ingresos distintos con egreso tipo PUERTA o TRASLADO divididos entre la suma de camas de los servicios (NUM_CAM_EGRESOS).

## Visuales
- **Segmentadores**: ASEGURADOR (TERCERO[TERNOMCOM]), Año, Mes y SERVICIO (DIM_SERVICIO[SERVICIO_HOMOLOGADO]). El segmentador de mes usa el campo «Date Mes» de Calendario[Date] (jerarquía de fechas) en lista desplegable de selección múltiple.
- **Tarjetas de egresos y camas**: «EGRESOS» y «CAPACIDAD INSTALADA».
- **Botones de vista**: INSTITUCIONAL, URGENCIAS, GINECO, NEONATOS, HOSPITALIZACIÓN, UCI/UCIN, UCI y UCIN; son marcadores que cambian la vista de los gráficos de esta misma página.
- **Botón PUERTA**: Segmentador EGRESO_PUERTA sobre el gráfico de egresos, con filtro FACT_EGRESOS[EGRESO_PUERTA] = 'PUERTA'.
- **Gráfico de egresos**: Líneas «EGRESOS» por mes, una línea por año (últimos dos años).
- **Gráfico de promedio de estancia**: Líneas «PROMEDIO ESTANCIA» por mes, una línea por año.
- **Gráfico de porcentaje ocupacional**: Líneas «PORCENTAJE OCUPACIONAL» por mes, una línea por año.
- **Gráfico de giro cama**: Líneas «GIRO CAMA» con GIRO_CAMA1 por mes, una línea por año.
- **Botones de navegación**: TRIAGES, URGENCIAS, IMAGENES, SES EN TU HOGAR, CANCEROLOGÍA, PERIOPERATORIA, GINECO-OBSTETRICIA, HOSPITALIZACIÓN PARCIAL, CONSULTA AMBULATORIA, UNIDAD CARDIONEUROVASCULAR, LABORATORIO CLÍNICO y LABORATORIO DE PATOLOGÍA.
- **Gráfico de promedio de estancia urgencias**: Líneas «PROMEDIO ESTANCIA URGENCIAS» con [PROMEDIO_ESTANCIA_URGENCIAS] por mes, una línea por año.

## Reglas de negocio
- **Servicios ocultos en el segmentador**: SERVICIO no ofrece ATENCION DOMICILIARIA, BLOQUEADO, BLOQUEAR-CUIDADO INTERMEDIO ADULTO, BLOQUEAR-UNIDAD POLIVALENTE, CAMAS MAL CREADAS EN EL SISTEMA, CIRUGIA GENERAL, CUIDADO ESPECIAL, ENDOSCOPIA TERAPEUTICA, HOSPITALIZACIÓN CUIDADO ESPECIAL (3 SUR), IMAGENES, QUIROFANO, SERVICIOS DE HOSPITALIZACIÓN EN EL DOMICILIO, UNIDAD RECIEN NACIDOS, UNIDAD CARDIO NEURO VASCULAR ni el valor vacío.
- **Servicios fuera del giro cama**: El gráfico de giro cama excluye CIRUGIA GENERAL, HOSPITALIZACION PARCIAL, SERVICIOS DE HOSPITALIZACIÓN EN EL DOMICILIO, URGENCIAS 2 SUR y el servicio vacío.
- **Camas para giro cama**: Camas fijas por servicio escritas en la medida [NUM_CAM_EGRESOS]: BOTON AZUL 3 PISO 6, HOSP 2 SUR 0, HOSP 4 NORTE 23, HOSP 4 SUR 21, HOSP 5 NORTE 12, HOSP 5 SUR 20, HOSPITALIZACION 6 PISO 16, HOSPITALIZACION NEONATOS 16, CUIDADO INTERMEDIO NORTE 21, CUIDADO INTERMEDIO SUR 17, OBSTETRICIA CRITICO 4, UNIDAD OBSTETRICIA 26, UNIDAD DE CUIDADO INTENSIVO 20, URGENCIAS 46, URGENCIAS EXPANSION 8, URGENCIAS 2 PISO 24 y URGENCIAS SALA AZUL 0 (280 camas).
- **Camas para ocupación**: La medida [NUMERO_CAMAS] usa la misma lista fija de camas que [NUM_CAM_EGRESOS] (280 camas), sobre los nombres homologados de servicio.
- **Egresos para giro cama**: La documentación anterior decía que solo cuentan egresos PUERTA o TRASLADO; [GIRO_CAMA1] hoy cuenta todos los ingresos con egreso (epicrisis) del año. Por confirmar la regla vigente.
- **Giro cama del gráfico**: La medida [GIRO_CAMA1] divide los egresos del año (el actual, o el anterior si el año elegido no es el actual) entre las camas fijas de los servicios visibles; la fórmula actual no filtra el tipo de egreso.

## Observaciones
- **Nombre de página**: En Power BI la página se llama INDICADORES; la documentación del propietario la titula «INICIO».
- **PBIP incompleto**: El PBIP actual trae todos los visuales de la página: tarjetas, gráficos de egresos, promedio de estancia (general y urgencias), porcentaje ocupacional y giro cama.
- **Capacidad instalada sin cuadrar**: La tarjeta no usa [NUM_CAM_EGRESOS] ni [NUMERO_CAMAS]: cuenta camas distintas de la tabla CAMAS (PBIP). El valor de 308 de la captura depende de los datos; por eso no cuadra con las sumas fijas de esas medidas.
- **Unidad del promedio de estancia**: En la captura el gráfico muestra valores entre 118 y 148, que no parecen días por egreso. Ninguna medida de promedio de estancia del modelo da valores en ese rango: [PROMEDIO_ESTANCIA_TOTAL] queda en decenas y [PROM_ESTANCIA], [PROMEDIO_ESTANCIA_SERV] y [PROMEDIO_ESTANCIA_TRASLADOS] en unidades. Por confirmar la medida y la unidad del gráfico.
- **Ocupación sobre 100 %**: En la captura el porcentaje ocupacional supera 100 % en varios meses y cae en el mes en curso por estar incompleto.
- **Filtro sobrante**: El segmentador SERVICIO tiene un filtro oculto sobre CONSULTA_URGENCIAS[ASEGURADORA] que no corresponde a esta página.
- **Listas de camas distintas**: En el modelo actual las listas de camas de giro cama y de ocupación son idénticas; las listas con nombres distintos (HOSP 4 NORTE frente a CUARTO PISO NORTE) y las cifras 293 y 306 son de la documentación anterior.

## Historial de cambios
- **2026-10-20 · v1**: Documentación inicial a partir de la documentación del propietario y del PBIP.
- **2026-10-28 · v2**: Diccionario y revisión contra el modelo y el informe.
- **2026-11-03 · v3**: La medida citada para el promedio de estancia no existe en el modelo sincronizado del Power BI (data/model_metadata, 2026-10-29) Autor: agente dic-pendientes.
- **2026-11-03 · v4**: Resultados de la consulta atenciones-08 contra el modelo publicado (2026-11-03) Autor: agente dic-pendientes.
- **2026-11-30 · v5**: Medidas de tarjetas y gráficos confirmadas en el PBIP; nuevo gráfico de promedio de estancia de urgencias (fuente: PBIP «TABLERO DE ATENCIONES INSTITUCIONALES»).
