# Plan 016 · Procedencia del dato

La procedencia es una función pura del `result` del motor + catálogos, calculada a posteriori (no toca
`query_engine.py`, `visual_catalog_builder.py` ni `query_plan_builder.py`).

## Módulos
| Archivo | Responsabilidad |
| --- | --- |
| `src/catalogo/visuales.py` | Catálogo de visuales en caché por mtime; índices (modelo, visual_id) y (modelo, página); `tamano_pagina`. |
| `src/chatbot/procedencia.py` | `procedencia_para_resultado(result, catalogo=None, enlaces=None)`; nivel, enlace y armado. |
| `src/chatbot/procedencia_origen.py` | Elección del visual de origen. |
| `src/chatbot/procedencia_filtros.py` | Filtros pedidos (cómo aplicarlos) y filtros del tablero. |
| `src/chatbot/procedencia_pasos.py` | Textos: tipo legible, ubicación (rejilla 3×3), motivo, pasos. |
| `src/chatbot/procedencia_minimapa.py` | Minimapa de la página (papeles, tope 80). |
| `src/providers/powerbi_links.py` | `enlace_para_resultado(..., pagina=)`: la página es la del visual de origen. |
| `backend/app/schemas/procedencia.py` | Modelos Pydantic del contrato. |
| `backend/app/services/presentacion.py` | `procedencia(result)` con `_seguro`; el botón usa `procedencia.enlace`. |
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
- exacta: lo demás (insignia «Ruta exacta» mientras no haya verificación automática).
- documental: respuestas de la documentación (documento › página › sección).

## Cómo se aplica cada filtro
`enlace` (va en `?filter=` y hay enlace), `segmentador` (slicer de la página con la misma tabla/columna, o
jerarquía de fecha de la misma tabla para filtros temporales), `ya_aplicado` (filtros del tablero),
`no_disponible`.

## Pruebas
`tests/procedencia/` (fixtures sintéticos), `tests/links/test_links.py`, `tests/api/test_api.py`,
`tests/backend/test_presentacion.py`, Vitest en `frontend/components/procedencia/`.
