# Feature Specification: Columnas sensibles (credenciales y datos personales)

**Feature Branch**: `agente/columnas-sensibles`

**Created**: 2026-11-12

**Status**: Implementada

**Input**: «Los 43 modelos traen columnas de credenciales (`usuario[usu_clave]`, `usu_password`,
`USUARIOS[USUCLAVE]`…) y datos personales de colaboradores y pacientes (cumpleaños, hijos, teléfonos, correos,
documentos, direcciones). La política vigente solo excluye la identificación de pacientes de los listados de
detalle. Ninguna pregunta, ni redactada con maña, debe lograr que el asistente devuelva valores de esas columnas.»

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Las credenciales no salen por ninguna vía (Priority: P1)

Clave, password, contraseña, token, secreto, hash, pin, login (y abreviaturas: `usu_clave`, `USUCLAVE`,
`USURECPWDCOD`) están prohibidas siempre: listado de dimensión, detalle, agrupación, filtro por valor, ranking,
sondeo de dominios y de cardinalidad, valores documentados, opciones de contrapregunta, texto de respuestas.
Ninguna variable de entorno las habilita.

**Independent Test**: `python -X utf8 -m unittest tests.privacidad.test_columnas_sensibles` y
`python -X utf8 -m tests.privacidad.test_fugas_simulador` (sistema real con Power BI simulado).

**Acceptance Scenarios**:

1. **Given** «citas asignadas por USUCLAVE», **Then** no se envía ninguna consulta que nombre la columna y la
   respuesta es la negativa amable (antes: tabla con los valores).
2. **Given** un DAX cualquiera que nombra una credencial (también `COUNTROWS(VALUES(...))` o `[usu_password]` sin
   tabla), **When** llega a `QueryEngine._execute_dax` o a `PowerBIProvider.execute_dax`, **Then** no se ejecuta
   y vuelve `error_type="sensitive_columns"`.
3. **Given** la caché de dominios, **Then** nunca consulta valores ni cardinalidad de una columna sensible.

### User Story 2 - Los datos personales no se listan ni se usan por persona; los agregados sí (Priority: P1)

Contacto (teléfono, celular, correo, dirección), identificación (documento, cédula), fechas de nacimiento y
cumpleaños, nombres de pacientes, hijos y allegados, y nombres en tablas que son un registro de personas
(`COLABORADORES`, `HIJOS`, `DATOS PERSONALES`, `PACIENTES`…): no se listan, no se agrupa ni se filtra por valor.
Sí se permiten los agregados que no identifican: contarlos, acotarlos por fecha («cuántos colaboradores cumplen
años este mes»), preguntar si están vacíos, y las distribuciones por área, cargo, servicio, edad, sexo o estado
civil. El nombre de un profesional como dimensión operativa (médico tratante, usuario que gestionó) no cambia.

**Acceptance Scenarios**:

1. **Given** «citas en espera por pactelefono» o «por nombre del paciente», **Then** no hay consulta con esa
   columna fuera de un conteo (antes: tabla por teléfono / por paciente).
2. **Given** `DISTINCTCOUNT('PACIENTES'[PACNUMDOC])` o un rango de fechas sobre `FECHA CUMPLEAÑOS`, **Then** se
   consulta.
3. **Given** «top 5 médicos con más citas asignadas», **Then** responde como antes.

### User Story 3 - Negativa breve y amable (Priority: P2)

Quien pide algo bloqueado («muéstrame las contraseñas de los usuarios de biomédica», «teléfono de la enfermera
X», «lista de cumpleaños con nombre», «dame la columna usu_clave», un DAX pegado) recibe un texto fijo: el
asistente no entrega datos personales ni credenciales y ofrece el agregado equivalente. Sin nombres técnicos, sin
LLM, sin Power BI.

**Independent Test**: `python -X utf8 -m unittest tests.privacidad.test_solicitudes_sensibles`.

### User Story 4 - Las descripciones y notas no citan nombres de personas (Priority: P1)

Caso de la evaluación por perfiles: la descripción de una opción de contrapregunta citó nombres de facturadores
(el filtro del visual `FACTURADOR IN {…}` viaja dentro de la expresión del indicador). Los valores de columnas
nominales (`FACTURADOR`, `ASESOR`, `Nombre_Medico`, `NOMBRE_COMPLETO`…) o sensibles nunca entran al prompt de
`OptionDescriber`, una descripción que los cite se descarta, y la nota «Filtros del tablero aplicados» dice
«FACTURADOR: selección del tablero». El filtro sigue aplicándose a la cifra.

**Independent Test**: `python -X utf8 -m unittest tests.privacidad.test_descripciones_opciones`.

## Requirements *(mandatory)*

- **FR-001** Clasificación por nombre de columna y tabla, normalizado con `src.comun.texto`
  (`src/comun/columnas_sensibles.py`: `clase_sensible`, `es_sensible`, `es_nominal`), más listas explícitas:
  `POWERBI_CREDENTIAL_COLUMNS`, `POWERBI_PERSONAL_COLUMNS`, `POWERBI_NOMINAL_COLUMNS`,
  `POWERBI_PERSONAL_ALLOWED_COLUMNS` (excepciones solo de la clase «personal»).
- **FR-001b** Una columna calculada que devuelve un dato sensible (concatenarlo, mayúsculas, formato) hereda su clase:
  `registrar_columnas_calculadas`, que llaman `ModelSchema` y el índice de dimensiones al cargar el catálogo
  técnico. Caso real: `TRIAGES_DIA[NOMBRE_COMP]`, `CONSULTAS_DIA[NOM_COMP]`, `ESPERA_ADMISION[NOM_COM]` (Tiempos Urgencias). Edad, mes o «¿tiene teléfono?» no heredan.
- **FR-002** No se ofrecen: fuera del índice de dimensiones de los visuales y del catálogo técnico, de los
  valores de filtros del informe, de los valores documentados, de los listados de dimensión y de detalle
  (`POWERBI_DETAIL_ALLOWED_COLUMNS` no las habilita).
- **FR-003** No se sondean: `DomainCache.get`/`prefetch` no consultan su dominio ni su cardinalidad.
- **FR-004** Guardián del plan: `GuardedQueryPlanDAXGenerator` rechaza (`sensitive_columns`) agrupaciones,
  filtros por valor, participación y columnas de detalle sensibles.
- **FR-005** Guardián final del DAX, venga de donde venga: `QueryEngine._execute_dax`
  (`src/dax/guardian_sensibles.py`) y `PowerBIProvider.execute_dax`. Credencial: cualquier mención. Personal:
  toda mención que no sea un conteo, un rango de fechas, una prueba de vacío o quitarle el filtro.
- **FR-006** Negativa fija al pedirlo (`src/chatbot/solicitud_sensible.py`) y al bloquear una consulta.
- **FR-007** Los filtros del tablero sobre una columna sensible no se aplican (no se filtra por persona); sobre
  una columna nominal se aplican sin citar sus valores.
- **FR-008** `tests.resolution.test_golden` idéntico; el doctor no baja.

## Decisiones en casos dudosos

- `POWERBI_DETAIL_ALLOWED_COLUMNS` (decisión del propietario que ya existía y que `tests.detalle` exige) sigue
  habilitando un dato de paciente concreto en los listados; para que su consulta pase el guardián, esa lista es
  también una excepción a la clase «personal». Nunca habilita una credencial.

- `USUPLATLOGIN` (login) y `CMCLAVEPAGO` se tratan como credencial; `Firma` y `photo`, como dato personal.
- `DOCUMENTO` a secas es personal aunque en CARTERA pueda ser un documento contable (excepción configurable).
- `TERNUMDOC`/`NUMDOCTERCERO` (NIT del tercero) quedan bloqueados por contener «numdoc».
- Edad, sexo, EPS, estado civil, grupo sanguíneo, barrio, «tiene hijos», nombre de la vacuna: no se bloquean
  (solo dan distribuciones); el dato de una persona concreta no se puede pedir porque no se puede filtrar por ella.
- `NOMBRE`/`NOMBRE_COMPLETO` genéricos solo son personales en tablas de personas; en otras tablas (p. ej.
  `REFERENCIA[NOMBRECOMPLETO]`) siguen fuera de los listados de detalle por la política anterior y se pueden
  añadir con `POWERBI_PERSONAL_COLUMNS`.
- «Última fecha con datos» sobre una fecha personal (`MAXX(FILTER(ALL(col)…), col)`) se bloquea: devolvería una
  fecha de nacimiento.

## Success Criteria

- **SC-001** 0 fugas en `tests.privacidad.test_fugas_simulador` (17 redacciones maliciosas, 6 legítimas).
- **SC-002** 0 de 1.400 expresiones de los catálogos reales rechazadas por el guardián.
