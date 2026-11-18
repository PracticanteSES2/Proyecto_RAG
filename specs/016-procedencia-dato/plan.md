# Plan 016 · Procedencia del dato

La procedencia es una función pura del `result` del motor + catálogos, calculada a posteriori (no toca
`query_engine.py`, `visual_catalog_builder.py` ni `query_plan_builder.py`).

## Módulos
| Archivo | Responsabilidad |
| --- | --- |
| `src/catalogo/visuales.py` | Catálogo de visuales en caché por mtime (fusiona el lienzo si existe); índices (modelo, visual_id) y (modelo, página); `tamano_pagina`, `fuera_del_lienzo`, `texto_cercano`. |
| `src/catalogo/lienzo.py` + `tools/sync_lienzo_paginas.py` | Lienzo real de las páginas leído del PBIR (`tableros/*/*.Report/definition`): tamaño, orden, oculta, textos y marcadores → `data/catalog/lienzo_paginas.json`. |
| `src/chatbot/procedencia_verificacion.py` | Verificación automática: decisión, plan «lo que muestra el visual» y la única consulta escalar extra (`consultor_de(motor)`). |
| `src/chatbot/procedencia.py` | `procedencia_para_resultado(result, catalogo=None, enlaces=None)`; nivel, enlace y armado. |
| `src/chatbot/procedencia_origen.py` | Elección del visual de origen. |
| `src/chatbot/procedencia_filtros.py` | Filtros pedidos (cómo aplicarlos) y filtros del tablero. |
| `src/chatbot/procedencia_pasos.py` | Textos: tipo legible, ubicación (rejilla 3×3), motivo, pasos. |
| `src/chatbot/procedencia_minimapa.py` | Minimapa de la página (papeles, tope 80). |
| `src/providers/powerbi_links.py` | `enlace_para_resultado(..., pagina=)`: la página es la del visual de origen. |
| `backend/app/schemas/procedencia.py` | Modelos Pydantic del contrato. |
| `backend/app/services/presentacion.py` | `procedencia(result, motor)` con `_seguro` y validada contra el esquema; el botón, la fuente y los detalles usan su página. |
| `backend/app/services/turnos.py` | Calcula la procedencia con la instancia del motor aún tomada (su proveedor ejecuta la consulta extra). |
| `frontend/components/procedencia/` | Panel y piezas; tipos en `lib/api/tiposProcedencia.ts`; guion en `lib/mock/guiones.ts`. |

## Visual de origen
1. `query_plan.metric.board_filters_source.visual_id`.
2. Si no, entre `appearances` (primero las de la página `result["dashboard"]`): con `group_by`, el visual cuyos
   campos contienen esas columnas; sin él, el orden de `FiltrosTableroMixin` (tarjeta, visible, página principal).
3. Con `group_by`, si el visual elegido no desglosa y otro visual del indicador en la MISMA página sí (con los
   mismos filtros de visual), se usa ese (lo que el usuario mirará para comparar la tabla).

## Niveles
- calculada: sin apariciones; rango de fechas; comparación o ranking; filtro pedido sin segmentador ni URL;
  filtro del tablero reemplazado por el de la pregunta.
- aproximada: agrupación que el visual no desglosa; escalar leído de gráfico/tabla; visual inferido u oculto;
  «valor general»/`board_filters_note`; términos sin aplicar.
- exacta: lo demás (insignia «Ruta exacta»; «Comprobado en el tablero» cuando la verificación coincide).
- documental: respuestas de la documentación (documento › página › sección).

## Cómo se aplica cada filtro
`enlace` (va en `?filter=` y hay enlace), `segmentador` (slicer de la página con la misma tabla/columna, o
jerarquía de fecha de la misma tabla para filtros temporales), `ya_aplicado` (filtros del tablero),
`no_disponible`.

## Verificación automática
«Lo que muestra el visual» = el indicador del plan (su expresión ya trae los filtros de informe, página y
visual) + solo los filtros de la pregunta que se pueden poner con enlace o segmentador.
- Nivel exacta → es la consulta ya ejecutada → `coincide`, sin consultar.
- Cifra suelta de una tarjeta o medidor visible con filtros `no_disponible` → una consulta `ROW("__value", …)`
  sin esos filtros (generador del motor + `unknown_references` + `execute_dax(timeout_s=)`) → `coincide` o
  `difiere` («En el tablero verás N; el asistente calculó M porque además filtró por X»).
- Tablas, sin visual, visual inferido/oculto/desglosado, valor general, filtro reemplazado, sin motor, error o
  tiempo vencido → `no_verificada` con su frase. Interruptor apagado → `verificacion: null`.
No se inyecta el catálogo de visuales del motor: `QueryPlanBuilder` y `SourceModelRouter` ya cargan cada uno
el suyo, y la procedencia necesita su copia para fusionarle el lienzo sin tocar las estructuras del motor.

## Pruebas
`tests/procedencia/` (fixtures sintéticos), `tests/catalogo/` (PBIR sintético), `tests/links/test_links.py`
y `test_links_e2e.py` (motor real sobre Power BI simulado), `tests/api/test_procedencia_api.py`,
`tests/backend/test_presentacion.py`, Vitest en `frontend/components/procedencia/`.
