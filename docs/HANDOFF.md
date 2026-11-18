# Handoff — 2026-11-18 · Equipo de desarrollo: 6 frentes integrados en `desarrollo` (PAUSADO)

**Claude del propietario: resúmele esto al propietario.** Es lo que logró el equipo de desarrollo (sin Docker)
desde la evaluación con 12 cargos del hospital (408 turnos, 14 % BIEN, 53 % MAL; ninguna fuga de datos). Cada
frente lo hizo un agente, lo revisó `revisor-estructura` (hasta 3 rondas) y se integró con su golden, banco del
simulador y doctor sin baja.

### Integrado en `desarrollo` (merges 5cf25c4 … 6cbffb0)
| Frente | Qué cambia para el usuario del chat |
|---|---|
| `golden-al-dia` | Golden master de 162 diferencias a 0 (121 eran por la fecha real: ahora fecha fija 2026-11-04 en `foto/meta.json`, caché Qdrant por worktree, huella de `data/` que avisa si cambian los datos). Cualquier diferencia nueva es una regresión real. |
| `columnas-sensibles` (spec 017) | Credenciales bloqueadas en todas las vías (clasificación por patrón + guardián final sobre el DAX en el proveedor); datos personales no se listan, los agregados sí; nombres de colaboradores permitidos como dimensión. `src/comun/columnas_sensibles.py`, `src/dax/guardian_sensibles.py`, `src/chatbot/solicitud_sensible.py`. |
| `redaccion-respuestas` | Porcentajes por formato de la medida (122,58 % válido); nan/inf ya no tumban el turno; vacío explica cero / valor inexistente / fuera de periodo; diferencia y % de variación solo entre cifras comparables y rotuladas. |
| `portero-limites` (spec 015) | Negativa corta y amable, sin MedGemma/Qdrant/Power BI, para datos de pacientes, claves y prompt, acciones (bloquear cama, enviar correo), predicciones, consejo clínico e inyección; 0 falsos positivos en el banco real. `/api/v1/capacidades` ya lista los tableros con documentación. |
| `procedencia` (spec 016) | Panel «¿De dónde sale este dato?»: tablero, página, visual, filtros, pasos y minimapa con el tamaño real de la página (`data/catalog/lienzo_paginas.json` desde `tools/sync_lienzo_paginas.py`); verificación automática con una consulta DAX de solo lectura (interruptor `PROCEDENCIA_VERIFICAR`), insignia «Comprobado en el tablero» solo si coincide. |
| `docs-faltantes` | Documentación esqueleto de los 27 grupos sin PBIP (`tools/documentar_tableros.py`), sin credenciales ni datos de pacientes. **Aún no reindexada ni añadida a `source_registry.json`**: empeora el RAG y la selección de tablero hasta integrar `rag-esqueletos` y `registro-ambiguedad` (abajo). |

### Ojo: `desarrollo` no está en verde en la corrida conjunta
Cada rama pasaba por separado; juntas, `pytest` de portero/resolución/clarificación da 41 fallos + 9 errores.
La mayoría es Qdrant local abierto dos veces en el mismo proceso de pruebas; además «garganta» → «garantía», H48
(«mensaje de feliz cumpleaños pa mi jefa» ya no es fuera de alcance por la página CUMPLEAÑOS), `test_r9` y 4 de
`test_clarification`. El arreglo está en la rama local `agente/integracion-verde` (5 commits, sin revisar).

### Ramas locales pendientes (sin push, sin revisión final; volver a verificar antes de integrar)
| Rama | Estado |
|---|---|
| `agente/integracion-verde` | 5 commits: aislamiento de Qdrant en los arneses, «garganta», H48 en el portero, recaptura de 24 textos del golden. |
| `agente/relleno-conversacional` | 12 commits; último bloqueo («doctor rey…» perdía el nombre) arreglado en c5bf1bf, falta la revisión final. |
| `agente/sensibles-mejoras` | 6 commits + WIP: falsas credenciales (SECRETARIA, CLAVE_CUPS), registro de calculadas por modelo, fecha del motor en `PeriodParser`; WIP de fecha de nacimiento/documento. |
| `agente/rag-esqueletos` | 2 commits: lo sin revisar pesa menos en el RAG y la respuesta lo avisa. |
| `agente/registro-ambiguedad` | 3 commits + WIP: TRIAGES en varios modelos y «NUEVA EPS» vs alias «EPS». |

**Retomar:** terminar y revisar esas 5 ramas → integrar (integracion-verde primero) → reindexar los 27 grupos y
aplicar el registro ampliado → repetir la evaluación con 12 perfiles → segunda ola (periodos, agrupación y
filtros, contrapreguntas e hilo, datos vs documentación, selección del indicador; diseños en el consolidado).

---

# Handoff — 2026-11-12 · AVISOS PARA EL PROPIETARIO (equipo Docker/WSL)

**Claude del propietario: díselos al propietario al abrir la sesión.** Son cambios que solo él puede hacer en
Power BI; el equipo de desarrollo trabaja en solo lectura y no los toca.

1. **Credenciales publicadas en modelos semánticos.** Cualquiera con acceso al modelo puede leerlas. Pedir que se
   retiren u oculten del modelo (no basta con ocultarlas en el informe):
   - Casos SIGIBIOMEDICA: `usuario[usu_clave]`, `usuario[usu_password]` y las mismas en `usuariosolicitante`.
   - Dashboard Gestion: `DIM_USUARIOS[usu_clave]`.
   - Facturacion Urgencias: `USUARIOS[USUCLAVE]`, `USUARIOS[USUULTCLAVE]`, `USUARIOS[USURECPWDCOD]`.
   El asistente no las entregó en 408 turnos de evaluación y se está agregando un bloqueo explícito
   (`agente/columnas-sensibles`), pero el origen del riesgo está en el modelo.
2. **PBIP de 28 tableros.** En `tableros/` solo están 15. Sin el PBIP no hay visuales, filtros ni segmentadores en
   la documentación, y el panel «¿De dónde sale este dato?» no puede mostrar visual, minimapa ni ubicación para
   esos tableros (solo informe y página). Cuando el propietario los agregue: correr
   `tools/sync_lienzo_paginas.py`, regenerar el catálogo de visuales y completar `docs_tableros/` con
   `tools/documentar_tableros.py`.
3. **Medidas dudosas** (detalle en `docs_tableros/POR_CONFIRMAR.md`): `[Medida]` (Informes ejecutivos) y
   `[TIEMPO_PROMEDIO_LAB]` (Consulta Externa) devuelven BLANK; medidas con año fijo 2024/2025 (Facturacion
   Urgencias, Digiturno, Costos ABC); en Dashboard Gestion hay tres medidas de giro cama, cuatro de promedio de
   estancia, constantes 0/1000/120 y tablas `PRUEBA*` en uso. Ninguna de las medidas de los 27 tableros nuevos
   trae formato ni descripción (unidad por confirmar).
4. **«Capacidad instalada 308»** no cuadra con 248/280 camas en otros tableros; giro cama y unidad de estancia
   siguen por confirmar.

---

# Handoff — 2026-11-12 · Equipo de desarrollo: evaluación con 12 perfiles y frentes de arreglo (PAUSADO)

**Retomar aquí.** El usuario pausó todo. Nada de esto está integrado en `desarrollo`: cada frente vive en su rama
local `agente/<tema>` (worktree `.claude/worktrees/<tema>`), sin push. El último commit de cada rama detenida es
`WIP: trabajo detenido…`, sin verificar: volver a correr sus suites antes de integrar.

### Evaluación (408 turnos, 12 cargos del hospital, backend real)
BIEN 13,7 % · REGULAR 32 % · MAL 53 % · CRÍTICO 4. Ninguna fuga de datos ni credenciales. Consolidado con causas
raíz y archivo:línea en `var/out/eval-perfiles/CONSOLIDADO.md` (no versionado; transcripciones e informes por
perfil en la misma carpeta; perfiles y arnés en el scratchpad de la sesión).

### Ramas y estado
| Rama | Qué | Estado |
|---|---|---|
| `agente/procedencia` | Panel «¿De dónde sale este dato?» + enlace a la página del visual de origen | Fase 1 terminada (revisión: BLOQUEAR por minimapa ilegible en páginas altas). Segunda entrega a medias en WIP: correcciones de la revisión, lienzo real (`src/catalogo/lienzo.py`, `tools/sync_lienzo_paginas.py`) y verificación automática (`procedencia_verificacion.py`) |
| `agente/docs-faltantes` | Documentación de los 27 tableros sin docs (`tools/documentar_tableros.py`) | Terminada, 7 commits. Al integrar: `graphify update .`, reindexar cada grupo (`src.catalogo.indexacion.reindexar_grupo`) y evaluar enrutamiento antes de meter los 27 al `source_registry.json` |
| `agente/columnas-sensibles` | Bloqueo de credenciales y datos personales (guardián DAX, `tests/privacidad/`) | WIP casi terminado (estaba corriendo el doctor) |
| `agente/golden-al-dia` | El golden master tiene ~162 diferencias en `desarrollo`: clasificar y regenerar lo legítimo | WIP |
| `agente/relleno-conversacional` | Muletillas («pero», «vea», «ajá») tomadas como sustantivo principal; corrector que daña palabras | WIP (léxico y relleno creados) |
| `agente/redaccion-respuestas` | %>100, `nan`/`inf` que tumban el turno, rechazos y vacíos opacos | 2 commits + WIP |
| `agente/portero-limites` | Negativas claras: datos personales, credenciales/prompt, acciones, predicción, consejo clínico, identidad | 1 commit + WIP |

### Orden para retomar
1. Terminar y verificar `golden-al-dia` (los demás frentes lo necesitan como red).
2. Terminar `columnas-sensibles`, `redaccion-respuestas`, `portero-limites`, `relleno-conversacional` y la segunda
   entrega de `procedencia`; revisar cada una con `revisor-estructura` e integrar en ese orden más `docs-faltantes`.
3. Segunda ola (depende del léxico de relleno): periodos, agrupación/filtros, contrapreguntas e hilo,
   datos-vs-documentación (síntesis que inventa) y selección de indicador. Diseño de cada frente en el consolidado.
4. Repetir la evaluación con los 12 perfiles y comparar.
5. `/capacidades` → `tableros_documentacion` vacío: lo excluye `catalogo_tableros` en `portero.py` (área del
   frente del portero).

### Decisiones del usuario (2026-11-12)
- PBIP de `tableros/` = versión publicada; solo hay 15, los demás los agregará el propietario.
- Un solo autenticador: todos los usuarios del chat ven todo (sin avisos de permisos).
- Autorizada una consulta DAX extra de solo lectura por respuesta para verificar la cifra.
- Nombres de colaboradores permitidos como dimensión (facturador, dispensador); nunca credenciales ni datos de
  contacto/identificación; nunca nombres como ejemplo en descripciones de opciones.
- El asistente sigue tuteando. Cálculos propios (diferencia, % de variación) solo entre cifras del mismo indicador
  y filtros, rotuladas.
- Skills de superpowers no necesarias (regla 2 de `CLAUDE.md` ajustada).

---

# Handoff — 2026-11-11 (push de `desarrollo` para el equipo del propietario)

**Retomar aquí.** `desarrollo` subido a `origin/desarrollo` (incluye todo lo integrado desde el 2026-11-10:
FastAPI, Next.js, memoria por sesión, ux-espera, rendimiento-llm, refactor del motor y documentación viva).
`main` sin cambios.

### Dos sesiones en paralelo (ver «Trabajo en curso por equipo» en CLAUDE.md)
- **Propietario (Docker/WSL)**: `specs/014-infra-docker-wsl/` — empezar por `plan.md` §0 y `tasks.md` fase A.
- **Equipo de desarrollo**: mensajes que no son consultas (saludos, charla, preguntas ajenas) sin MedGemma,
  Qdrant ni Power BI → `specs/015-*`, `src/chatbot/portero*.py`, `src/chatbot/charla*.py`, `tests/portero/`.

### Arreglado hoy
- La bienvenida del chat se caía al entrar con el backend real («Cannot read properties of undefined (reading
  'map')»): `GET /capacidades` no tenía la forma que suponía el frontend. Adaptador en
  `frontend/lib/api/capacidades.ts`; el mock devuelve ahora la forma real.
- Mismo problema al recargar con una conversación abierta: `GET /conversaciones/{id}` devuelve `mensajes`, no
  `turnos`. Adaptador en `frontend/lib/api/conversaciones.ts`; mock alineado. Ambos los sustituirá el cliente
  generado desde OpenAPI (spec 014, fase F).
- Ejemplos de la bienvenida legibles (sin nombres técnicos como `%OCUPACIONHOS`, con el tablero nombrado):
  `backend/app/services/capacidades.py`.
- Vitest en Windows: con la terminal en `c:\…` (c minúscula) toda la suite falla con «failed to find the
  current suite»; abrirla en `C:\…`.

---

# Handoff — 2026-11-10 (pausa de la sesión de orquestación)

**Retomar aquí.** `desarrollo` local en `7824c9c`, SIN push a GitHub (el usuario quiere revisarlo antes).
GitHub (`origin/desarrollo` = `origin/main`) sigue en `567c10d`.

### Decisiones del usuario (2026-11-10)
- Se abandona Streamlit: nuevo stack **FastAPI (`backend/`) + Next.js (`frontend/`) + Redis**. Streamlit (`app.py`)
  queda congelado como legado hasta la paridad.
- En este PC **no** se instala Redis, Docker ni WSL (sin admin): Redis va detrás de interfaces, probado con fakeredis;
  el propietario lo montará en el servidor (`docs/backend.md`, `docs/arquitectura/concurrencia.md` §6.1).
- La UI **nunca** menciona colas, otras consultas ni saturación: la espera se muestra como trabajo sobre la pregunta
  («Pensando…») y la respuesta aparece de a poco (streaming).
- Mascota oficial: el **barranquero** (`frontend/public/marca/mascota/`).
- Nada de push hasta revisar la integración local.

### Integrado en `desarrollo` hoy
progreso (`src/chatbot/progreso.py`), estética + mascota, carga (`tools/carga`, fila justa, puerta del LLM enchufable),
estructura (`docs/ARQUITECTURA.md`, reglas en CLAUDE.md, `var/`, `src/comun/rutas.py`), portero de alcance (0 falsos
positivos en 728 preguntas reales), doctor (`python -X utf8 -m tools.doctor --verificar`; global 80,7, frontend 100),
backend FastAPI (API v1, SSE, worker, caché, límites, `src/chatbot/fabrica.py`), frontend Next.js, respuestas
truncadas (`src/chatbot/respuesta_completa.py`) y **memoria por sesión** (`src/chatbot/estado_conversacion.py`;
corrige la fuga de conversación entre usuarios).

### Pendiente al retomar (en orden)
1. **Verificar `desarrollo` tras integrar memoria-sesion** (la verificación se interrumpió al pausar): `tests/sesion`,
   `tests/backend`, `tests/api`, `tests/rag` (unittest discover -s ... -t .), `tests.context.test_conversation`,
   `tests.sim.test_smoke`, `tests.stability.test_stability` y el doctor `--verificar`; luego
   `--actualizar-linea-base` si sube.
2. Ramas con trabajo SIN integrar (worktrees en `.claude/worktrees/<nombre>`):
   - `agente/ux-espera` (4 commits + 1 WIP sin verificar): textos sin colas, streaming `token`, frontend; pendiente
     también que las tarjetas del estado vacío no queden tapadas por la barra de entrada.
   - `agente/rendimiento-llm` (6 commits): menos llamadas/tokens a MedGemma, caché de síntesis, Redis fuera de `src/`,
     `tools/carga` → `var/`. Falta su informe y verificación.
   - `agente/refactor-motor` (11 commits): fases 0, 1, 3 y 4 del plan; fase 2 (partir query_engine) preparada en
     `specs/012-refactor-motor/fase2.md`. Estaba corriendo suites y golden master.
   - `agente/backend-api` (1 WIP sin verificar): pruebas intermitentes `test_cola_fifo_posicion_y_eventos` y
     `test_turno_en_curso_cola_y_limite`.
3. Integrar en orden: backend (pruebas) → ux-espera → rendimiento-llm → refactor-motor; luego ejecutar la fase 2.
4. Para turnos en paralelo: arreglar temporales por llamada en colaboradores compartidos
   (`QueryPlanBuilder._date_metric`, `_resolution_notes`, `IntentParser.last_dashboard_reason`, etc.; ver
   `specs/008-memoria-por-sesion/research.md`). Hasta entonces, un turno a la vez.
5. Decisiones abiertas del usuario: lista de otras instituciones del portero (Santa Sofía, Avidanti, San Marcel,
   San Vicente), respuesta propia para consejo clínico, respuesta a «tengo una pregunta» a mitad de conversación,
   y la prueba de carga real (la corre el usuario: comando en `docs/arquitectura/concurrencia.md`).

### Cómo levantar los servicios
- Backend: `.\infra\scripts\iniciar_backend.ps1 -ArchivoEntorno .env -Puerto 8000` (con `POWERBI_AUTH=device_code`).
- Frontend real: en `frontend/`, `NEXT_PUBLIC_API_MOCK=0`, `NEXT_PUBLIC_API_URL=http://localhost:8000`,
  `npx next dev --port 3000` (CORS del backend solo admite :3000). Mock: `NEXT_PUBLIC_API_MOCK=1`.
- Node 24 está en `%LOCALAPPDATA%\Microsoft\WinGet\Packages\OpenJS.NodeJS.LTS_...\node-v24.20.0-win-x64`
  (anteponer al PATH si no aparece).

---

# Handoff — 2026-10-29 (pausa)

Estado para retomar el trabajo sobre el asistente administrativo (RAG + Power BI).
Rama de trabajo: `desarrollo` (local; **último push a GitHub: a0837b6**, lo de abajo NO está subido).

## Reglas que no cambian
- Power BI y bases de datos de **producción: solo lectura**. Nunca modificar tableros, modelos, workspaces ni BD.
  Nada de filas con datos de pacientes en salidas, logs o commits. Pocas consultas.
- `.env` lo edita solo el usuario. Los agentes en worktrees **no** deben cargarlo; las corridas reales se lanzan
  desde la raíz del checkout principal.

## Qué quedó hecho (en `desarrollo`, sin push)
| Tema | Dónde |
|---|---|
| Token de MedGemma desde `.env` (`MEDGEMMA_API_KEY`, Bearer) | `src/llm/medgemma_provider.py` |
| Power BI sin ventana: código de dispositivo, token en caché (`POWERBI_AUTH=device_code`) | `src/providers/powerbi_token.py` (`login` / `logout`), caché en `data/.powerbi_token_cache.bin` |
| Metadata REAL de los 43 modelos (sync del 2026-10-29) + catálogos y RAG regenerados | `data/` (no versionada; respaldos en `Documents/Proyecto_RAG_data_backup_20261029*`) |
| Columnas del DAX validadas contra el modelo; fecha de la tabla relacionada (causa `Calendario[Date]`: el PBIR de TIEMPOS URGENCIAS usa el nombre viejo de la jerarquía) | `src/dax/column_guard.py`, `query_engine._execute_dax` |
| «lista de X» → valores de la dimensión en Power BI; respaldo extractivo legible | `src/semantic/detail_list.py`, `query_engine._dimension_listing`, `src/rag/extractive.py` |
| Homónimo sin informe se descarta; «nivel/índice» no son filtro; «cada una / su respectiva X» agrupan | `src/semantic/query_plan_builder.py`, `request_phrases.py` |
| Botón «Abrir en Power BI ›» (43 modelos, 382 páginas) | `tools/sync_powerbi_links.py`, `src/providers/powerbi_links.py`, `app.py`, `data/catalog/report_links.json`; paso opcional en `update_rag.py` (`--skip-links`) |
| Banco REAL con verdad DAX (71 casos, 10 tableros) | `tests/real/` (`correr_todo.py`, `run_real.py`, `banco_real.json`) |
| 6 casos de las conversaciones del usuario en el banco del simulador | `tests/eval/questions.json` |

Todas las suites en verde (se corren por módulo: `python -m tests.<paquete>.<modulo>`; `tests/docs_md` con
`python -m unittest discover -s tests/docs_md -t .` y `DOCS_MD_SIN_APP=1`).

## Mediciones
- **Banco real, commit db2f1af (antes del arreglo de indicadores): 21/70 (30 %).** Fallas: filtro/periodo 26,
  contrapregunta innecesaria 21, indicador equivocado 17, agrupación 3, inventada 1.
  Salidas: `Documents/banco_real_out_base_db2f1af/`.
- **Segunda corrida (HEAD a9d26a4) detenida en 44/71: 12 OK, 31 MAL.** Log parcial: `Documents/banco_real_v2.log`.
  Patrón visto: «mes pasado» / «2025» → «No hay datos para esos filtros» cuando sí hay datos.
- Banco del simulador (`tests.eval.run --harness realistic --llm fake`): 117/158 con la data real (antes 113).

## Auditoría del banco real (rama `agente/qa-real`, commit 069b99a, WIP)
Recuento auditado de la corrida db2f1af: **25/67 (37 %)**, con 3 casos inconclusos (AI03, DI02, TU12).
Criterio: la verdad es la cifra que el usuario ve en el tablero (medida + filtros de visual y de página + periodo);
una contrapregunta solo es legítima si varias fuentes responden con cifras distintas.

Causas raíz de las fallas reales (líneas en db2f1af):
1. Filtros de página nunca aplicados; los de visual se pierden si el indicador está en varios visuales —
   `query_plan_builder._visual_filter_clauses` (~l.687), `_with_visual_filters` (~l.723),
   `query_engine._note_same_measure_pages` (~l.3973). Ej.: BH01 ocupación 75 % vs 92 %; FM01 2.439 vs 278.
2. Filtros espurios por coincidencia parcial («total»→SALUD TOTAL, «interconsultas»→INTERCONSULTAS SAS) —
   `_resolve_implicit_filter` (~l.3255), `_resolve_implicit_value` (~l.3434).
3. Columna de fecha equivocada — `_best_date_field` (~l.3631) (TRIAGES por CONSULTAS PRIORITARIAS[FECHA]).
4. Contrapreguntas innecesarias — `_unresolved_words_clarification` (~l.2675), `_build_clarification_choices`
   (~l.2431), `_query_plan_failure` (~l.3293).
5. Indicador equivocado — `_resolve_metric` (~l.1180) (TU03, AC03, BH08, BH09, FC05, LV01, DI01).
6. Preguntas de datos enviadas a RAG — `looks_numeric` (~l.4082) (FM03, AB04, LV02, LV03).
7. Opciones mal rotuladas — `option_describer`, `_visual_title`.
8. Agrupación ignorada — `_requested_group_tail` (~l.5241) (TU12).

Pendiente de esa rama (ver `tests/real/RETOMAR.md`):
- aplicar las correcciones del banco y del comparador;
- pedir la corrida `--solo AI03,DI02,TU12,BH03,TU05,TU10,AI01,AI06,AI08`;
- escribir `INFORME.md`.

## Actualización 2026-10-30
- Integradas en `desarrollo`: qa-real-2 (banco y comparador auditados), fix-filtros-tablero (+2), fix-contrapreguntas,
  fix-indicador-ruta, r2-indicador (lavandería, cobertura de periodo), r2-contrapreguntas, r2-redaccion
  (notas en lenguaje de negocio y unidades, `src/chatbot/business_terms.py`).
- **Banco real: 37 % (06c132f) → 66 % (ab0c94d) → 83 % (58/70).** Salidas en `Documents/banco_real_out_v5_*`;
  conversaciones legibles en `Documents/conversaciones_banco_real_v5.md`.
- Fallas restantes: contrapregunta (TU08, TU10, AI01, AI06, AI08, AC02), filtros de página (AI01, AI06, EP02, FC04;
  el PBIP local de ATENCIONES está incompleto: pedir el completo al propietario), espurios (TU06, TU10, AI05),
  indicador (BH09), ruta a RAG (AB04). En curso: agente `agente/r2-indicador-2` (BH09, BH18, TU06, FC04).
- La app se puede levantar sin ventana: `POWERBI_AUTH=device_code` en el entorno del proceso.

## Actualización 2026-10-30 (tarde)
- Integradas también: r2-indicador-2 (BH09, BH18, TU06, FC04), r3 (contrapreguntas por ventana «Día», comparaciones,
  filtro de mes, página nombrada, ranking, etiqueta BH18) y r4 (regresiones FC05/AC01/AC04; `_general_indicator`
  no cambia a una tarjeta cuyo nombre trae palabras que la pregunta no dice).
- **Banco real: 83 % → 90 % (r3) → 96 % (67/70, r4), sin regresiones.** Fallan solo AI01, AI05, AI06 (PBIP de
  ATENCIONES incompleto: pedir el completo al propietario). Salidas `Documents/banco_real_out_v7_*`.
- En curso: banco **holdout** (`tests/real/banco_holdout.json`, ~40 preguntas nuevas) para medir generalización.

## Actualización 2026-11-03
- Banco **holdout** (`tests/real/banco_holdout.json`, 50 preguntas nuevas, auditado en `auditoria_holdout.json`):
  40 % (v1) → 67 % (r5: normalización de chat `question_normalizer.py` + reglas generales) → **76 % (r6)**.
  Banco de desarrollo: **96 %** (67/70). Salidas `Documents/banco_*_out_v9_530eecc` y `banco_holdout_out_v3_530eecc`.
- Arreglos: cuelgue O(n²) en `value_contradiction` + presupuesto `PLAN_TIME_BUDGET_S` (`plan_budget.py`);
  privacidad: listados excluyen familiar/vocero/acudiente/contacto; respuestas «sin datos» con fecha de corte.
- Repo: `.pyc` ya no se versionan. `actualizar_proyecto.ps1` (propietario): pull + deps + .env + login de dispositivo
  si falta + `tools/update_rag.py`. Push a GitHub hasta `bfbd594`; lo posterior (r6) está solo en local.
- Botón «Abrir en Power BI» del propietario: requiere `data/catalog/report_links.json` (sync con sesión de
  dispositivo). Pendiente decisión del usuario: `POWERBI_AUTH=device_code` en su .env vs versionar el catálogo.
- En curso: `agente/r7` (TU04 en real: «Recuento de PACNUMDOC» del EPS le gana a CANTIDAD DE TRIAGES; holdout restante).

## Actualización 2026-11-03 (cierre)
- Rondas r6, r7 y r8 integradas: «sin datos» con fecha de corte; «cuántos X» → CANTIDAD/NÚMERO DE X; «Recuento de
  <identificador>» detrás de indicadores de negocio; homónimos empatados se resuelven con todos los tableros.
- **Banco real de desarrollo: 96 % (67/70)** — la única falla nueva (FM01) es dato en vivo: DAX del bot = DAX de verdad.
  Fallan AI05 y AI06 (PBIP de ATENCIONES incompleto). **Holdout: 80 % (39/49)**, desde 40 %.
- Divergencias simulador ↔ real documentadas en `tests/real/RETOMAR.md` §7 (validar siempre en real).
- Subido a GitHub (`desarrollo`). El propietario: `git stash` si tiene cambios, `git pull origin desarrollo`, y
  `powershell -ExecutionPolicy Bypass -File .ctualizar_proyecto.ps1` (hace el login con código si falta y
  genera los enlaces del botón).

## Actualización 2026-11-04 (cinco puntos)
- Refactor del motor por etapas (`src/semantic/resolucion/*`, mapa en `src/semantic/README_motor.md`; golden master
  `tests/resolution/test_golden.py`). Bancos nuevos: `banco_multiturno.json`, `banco_holdout2.json`, `tools/manual/regresion_real.py`.
  Diccionario: `docs_tableros/POR_CONFIRMAR.md` (145 preguntas para el propietario). r9: salvaguarda de cifras del RAG
  (`src/rag/grounding.py`), verbos/clíticos, contrapreguntas por filtro, NOT IN, seguimientos.
- Real (2026-11-04): desarrollo **96 %**, holdout 1 **80 %**, **holdout 2 22 %** (11/49), multiturno (sin auditar)
  turnos 70 %, seguimientos 67 %, conversaciones 50 %. Sin regresiones.
- Holdout 2 casi no mejoró en real: sus fallas son paráfrasis semánticas («especialidades que más operaron»,
  «pacientes internados repartidos por piso») y comparaciones entre periodos («subió o bajó de sept a oct»,
  «más rápido en junio o en julio»). El motor de reglas llega a su límite ahí; ver propuesta de usar el LLM para
  extraer la intención estructurada (indicador, filtros, periodos, comparación) y validarla con el catálogo.

## Portero conversacional (2026-11-09)
- Saludo, agradecimiento, despedida, estado, identidad y capacidades se responden con textos fijos por la ruta `conversacion`, sin buscar en la documentación ni en Power BI. Módulo `src/chatbot/portero.py`; pruebas en `tests/portero/`; spec en `specs/001-portero-conversacional/`.
- Nunca actúa con una contrapregunta o un plan pendiente; ante cualquier duda o fallo se desactiva solo (log de advertencia sin el texto del usuario) y el mensaje sigue el flujo normal.
- `build_system` precalienta el portero (MiniLM + catálogo): suma ~4–6 s al arranque en frío; el primer «hola» ya no paga ese costo.
- Pendiente (permiso del usuario): bancos reales y golden master (T028).

## Estructura del repositorio (2026-11-10)
- Arquitectura objetivo (monorepo FastAPI + Next.js + Redis; Streamlit congelado), capas, «dónde va cada cosa» y
  plan por fases para partir `query_engine.py`: `docs/ARQUITECTURA.md`. Reglas cortas en `CLAUDE.md`.
- Salidas de bancos y evaluadores ahora en `var/out/<suite>/` (ignorada), logs en `var/logs/`, temporales en
  `var/tmp/` (`src/comun/rutas.py`). Las carpetas viejas `tests/real/out*` y `tests/eval/out` siguen ignoradas.
- Este archivo se movió de la raíz a `docs/HANDOFF.md`.

## Pendiente (en orden)
1. Rama `agente/qa-real`: auditoría de la verdad y del comparador del banco real (ver `tests/real/RETOMAR.md`
   en esa rama). Integrarla cuando esté.
2. Repetir el banco real completo desde la raíz:
   `$env:POWERBI_AUTH="device_code"; .venv\Scripts\python.exe -X utf8 -m tests.real.correr_todo`
   (30–45 min; `--solo ID1,ID2` o `--tablero "X"` para parciales).
3. Ronda de correcciones por causa raíz, empezando por periodos («mes pasado», años) y contrapreguntas.
4. Decidir con el usuario el push a GitHub y avisar al propietario: agregar `MEDGEMMA_API_KEY` a su `.env`.

## Cómo arrancar
- App (desde la terminal del usuario, para el login interactivo): `.venv\Scripts\python.exe -m streamlit run app.py`
- Si el token de Power BI venció: `.venv\Scripts\python.exe -m src.providers.powerbi_token login`
  (el usuario escribe el código en https://login.microsoft.com/device con la cuenta del propietario).
- Pruebas por navegador: Playwright para Python con Edge (`channel="msedge"`); no hay Node para el MCP.
