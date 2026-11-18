# Especificación funcional: redacción y formato de las respuestas (C11)

**Rama**: `agente/redaccion-respuestas` (feature `018-redaccion-respuestas`)

**Creada**: 2026-11-12

**Entrada**: causa C11 de `var/out/eval-perfiles/CONSOLIDADO.md` (408 turnos de 12 cargos del hospital): un
porcentaje mayor que 100 % mal escalado, cuatro `error_motor` por nan/inf, rechazos opacos y resultados vacíos
que no distinguen cero, valor inexistente y periodo sin datos.

## Escenarios y pruebas

### Historia 1 — El porcentaje se escala por columna o medida (P1, crítica)

«Ocupación por servicio» mostraba URGENCIAS «1,23 %» sobre filas de 100 % y 95,65 % (crudos 1,2258 y 0,9565).
La escala se decidía valor a valor (`abs(v) <= 1`).

- **RF-1** La escala de un porcentaje se decide una vez por columna (tabla) o por medida (valor único), en este
  orden: formato de Power BI con «%»; todos los valores ≤ 1; la fórmula multiplica por 100; la mayoría de la
  serie es ≤ 1; la fórmula es una razón (`DIVIDE` o `/`) sin «* 100» y ningún valor pasa de 10.
- **RF-2** Una columna que ya viene en porcentaje (80,5 / 50 / 0,5) no se multiplica.
- **Prueba**: `tests/redaccion/test_formato_numerico.py::PorcentajePorColumnaTest`.

### Historia 2 — nan e inf nunca tumban el turno (P1)

«Atenciones por EPS» terminaba en `error_motor`: `int('nan')` en `format_number_es`.

- **RF-3** Ningún formateador falla con nan/±inf (número o texto): son valor en blanco y se escriben «sin dato».
- **RF-4** Una tabla con una fila no calculable muestra «sin dato» en esa fila y el total la ignora; si el motor
  la confundió con «grupo casi todo en blanco» (peso nan), se muestra la tabla.
- **RF-5** Un valor único no calculable dice «sin dato» y que el tablero no puede calcularlo.
- **Prueba**: `tests/redaccion/test_formato_numerico.py::NoFinitosTest`.

### Historia 3 — El rechazo dice qué no se pudo aplicar (P2)

- **RF-6** `requested_value_not_found` nombra indicador, dimensión (nombre de negocio si el diccionario lo da) y
  valor, y cómo ver los valores que hay.
- **RF-7** `date_dimension_not_found_in_report` nombra indicador, tablero y periodo, y ofrece el valor sin
  periodo; nunca «Prueba con un año o un mes».
- **RF-8** Los demás motivos (dimensión inexistente, proporción sin parte, desconocido) nombran el indicador.
- **Prueba**: `tests/redaccion/test_rechazos.py`.

### Historia 4 — Un resultado vacío dice por qué (P2)

- **RF-9** Conteo (COUNT, DISTINCTCOUNT, COUNTROWS, sin otra operación encima) de valor único sin registros:
  «**EN TRANSICION**: **0**».
- **RF-10** Periodo posterior al último dato: «ese periodo es posterior al último dato» y la fecha; con filtros
  de categoría, «Con esos filtros, la fuente tiene datos hasta…» (la fecha describe la combinación).
- **RF-11** Sin datos en ningún periodo con esos filtros: se dice; nunca cero.
- **RF-12** «Ese valor no existe en el tablero» es el rechazo de RF-6 (el plan lo detecta antes de consultar).
- **Prueba**: `tests/redaccion/test_resultado_vacio.py`.

### Historia 5 — Un cálculo propio dice entre qué cifras es (P2)

«compáralo con el año pasado» cerraba con «Diferencia: +2 (+25,0 %).»: sin periodos ni unidad, y el motor restaba
aunque una cifra fuera nan o la escala del porcentaje no fuera fracción.

- **RF-13** La diferencia se escribe «Diferencia de <periodo 1> frente a <periodo 2>: <cifra> <unidad> (<%>)»;
  porcentajes en puntos porcentuales con la escala de la medida (RF-1), dinero en pesos.
- **RF-14** Solo entre dos cifras del mismo indicador con los mismos filtros salvo el periodo; si no son
  comparables o una no es calculable, no hay diferencia.
- **Prueba**: `tests/redaccion/test_variacion.py`.

El asistente tutea (decisión del usuario): todos los textos nuevos van en segunda persona de confianza.

## Diseño

| Módulo | Contenido |
| --- | --- |
| `src/chatbot/formato_numerico.py` (nuevo) | formato de cifras extraído de `response_formatter.py`; `percent_is_fraction`, `series_fraction`, `format_series_es`, `is_non_finite`, `SIN_DATO` |
| `src/chatbot/tabla_respuesta.py` (nuevo) | tabla markdown extraída; `measure_cells`, `table_for_false_blank_group` |
| `src/chatbot/resultado_vacio.py` (nuevo) | vacíos extraídos; `is_count_metric`, `empty_scalar_sentence` |
| `src/chatbot/rechazos.py` (nuevo) | `texto_rechazo(result)`, `dimension_name` |
| `src/chatbot/variacion.py` (nuevo) | `variation_sentence`, `comparable_plans`, `variation_of`, `labelled_variation_notes` |
| `src/chatbot/response_formatter.py` | 1.113 → menos de 900 líneas; reexporta la API histórica |
| `backend/app/services/presentacion.py` | `_texto_filtro_no_soportado` delega en `texto_rechazo` |

## Fuera de alcance (otros frentes o archivos vedados)

- `query_engine.py`: `_mostly_blank_group` debería descartar valores no finitos y `_empty_plan_result` debería
  traer también la fecha mínima con datos; `_format_grouped_answer` sigue escalando celda a celda (se corrige al
  redactar). `app.py` (Streamlit congelado) conserva los textos antiguos de rechazo.
- Coletillas tomadas como valor de filtro (C2), «No pude aplicar: <muletillas>» (C1), enlaces y página.
- Rótulos técnicos como titular («por hsunombre») y decimales uniformes por columna: pendientes.
- `query_engine._note_variation` sigue calculando la nota cruda y `_group_cell` duplica
  `tabla_respuesta.group_cell`: al poder tocar el motor, que delegue en `variacion` y `tabla_respuesta`.
