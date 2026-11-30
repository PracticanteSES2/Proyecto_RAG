---
tablero: TABLERO DE ATENCIONES INSTITUCIONALES
pagina: RADIOTERAPIA
nombre_funcional: Ingresos a radioterapia por mes y año
bloque: Histórico
tablas: [RADIOTERAPIA]
actualizado: 2026-11-30
version: 4
---

# RADIOTERAPIA

## Propósito
Muestra cuántas atenciones (ingresos) hay en el servicio de radioterapia cada mes y compara los años mes a mes. Desde qué botón se llega: por confirmar (posiblemente CANCEROLOGÍA de INDICADORES).

## Fuentes de datos
- **RADIOTERAPIA**: Ingresos al área de servicio 117 (radioterapia) desde 2023-01-01 hasta hoy, sin ingresos con AINESTADO 2; trae ingreso, fecha de admisión, fecha, paciente y asegurador (plan de beneficio). No se relaciona con el Calendario.

## Indicadores
- **Atenciones en radioterapia**: Número de ingresos por mes y año. Cálculo: COUNT(RADIOTERAPIA[INGRESO]) en el gráfico y la matriz (PBIP).

## Visuales
- **Segmentadores**: ASEGURADOR, Año y Mes.
- **Gráfico de atenciones por mes y año**: Columnas «ATENCIONES EN RADIOTERAPIA» agrupadas por mes, con una columna por año.
- **Tabla de detalle anual**: Matriz de atenciones por año (filas) y mes (columnas).
- **Botón de inicio**: Botón de casa que vuelve a INDICADORES.

## Reglas de negocio
- **Atención en radioterapia**: Ingreso cuya área de servicio es 117; cada ingreso cuenta una vez.
- **Ingresos excluidos**: Solo se excluye AINESTADO 2 (urgencias excluye además el 4).

## Observaciones
- **Nombre de página**: En Power BI la página se llama RADIOTERAPIA; la documentación del propietario la titula «ATENCIONES EN RADIOTERAPIA».
- **Sin relación con el Calendario**: Confirmado en el modelo: RADIOTERAPIA no tiene relación con Calendario (no tiene ninguna relación). Un segmentador o filtro sobre Calendario no la filtra; los segmentadores Año y Mes solo funcionan si usan la fecha de la propia tabla. El filtro de página sobre Calendario[Date] del PBIR tampoco la filtra.
- **Columna sin uso**: SERVICIO QUE INGRESA siempre vale RADIOTERAPIA porque la consulta ya filtra el área 117.
- **Asegurador sin agrupar**: El asegurador es el nombre del plan de beneficio, sin la agrupación de aseguradoras de otras páginas.
- **Años del gráfico**: Según el PBIP el gráfico tiene un filtro fijo RADIOTERAPIA[FECHA] (Año) en 2024 y 2025; la matriz no lo tiene.

## Historial de cambios
- **2026-10-20 · v1**: Documentación inicial a partir de la documentación del propietario.
- **2026-10-28 · v2**: Diccionario y revisión contra el modelo y el informe.
- **2026-11-03 · v3**: Relaciones verificadas en el modelo sincronizado del Power BI (data/model_metadata, 2026-10-29) y filtro de página del PBIR. Autor: agente dic-pendientes.
- **2026-11-30 · v4**: Cálculo y filtro del gráfico confirmados en el PBIP (fuente: PBIP «TABLERO DE ATENCIONES INSTITUCIONALES»).
