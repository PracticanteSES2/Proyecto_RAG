# 016 · «¿De dónde sale este dato?» (procedencia verificable)

## Problema
La respuesta trae un botón «Abrir en Power BI», pero no dice en qué visual está la cifra ni qué filtros poner
para comprobarla. Además el botón usa `result["dashboard"]` como página aunque la cifra venga de un visual de
otra página (caso real: «ocupación del hospital hoy» → enlace a INICIO, tarjeta y filtros de GESTIÓN CAMAS).

## Historias de usuario
1. Como usuario administrativo veo, bajo la respuesta, un panel plegado «¿De dónde sale este dato?» con la ruta
   tablero › página › visual, para saber dónde mirar.
2. Veo los filtros separados en «Lo que pediste» y «Lo que el tablero ya filtra», y unos pasos numerados que me
   dicen dónde hacer clic (incluido «Restablecer») para llegar a la misma cifra.
3. Veo un esquema de la página con el visual de origen resaltado y los segmentadores que debo tocar.
4. Sé qué tan reproducible es la cifra: «Ruta exacta», «Aproximada», «Calculada por el asistente» o «Documentación».
5. El botón «Abrir en Power BI» y el panel llevan a la misma página (la del visual de origen).

## Requisitos funcionales
- RF1 `Respuesta.procedencia` (contrato v1, aditivo, opcional). `null` en conversación, fuera de alcance,
  errores y contrapregunta.
- RF2 Niveles deterministas: exacta, aproximada, calculada, documental (reglas en plan.md).
- RF3 Por la API nunca salen `source_file`, DAX ni nombres técnicos `Tabla[Columna]`.
- RF4 Si el cálculo de la procedencia falla, la respuesta sale igual, sin panel.
- RF5 El frontend no decide nada ni hace cuentas: las frases llegan redactadas del backend. Única excepción:
  el frontend rotula las enumeraciones cerradas del contrato (`como_aplicarlo`, `ambito`, leyenda de `papel`) y
  avisa cuando recorta el esquema de una página alta; un valor de enumeración desconocido se omite o se pinta
  neutro, nunca «undefined».
- RF6 Minimapa con el tamaño real de la página (`data/catalog/lienzo_paginas.json`, de los PBIP locales); sin
  ese dato, tamaño estimado (caja envolvente) y nota «Esquema aproximado». Los visuales aparcados fuera del
  lienzo no se dibujan ni se usan para ubicar. Sin minimapa si el visual es inferido o está fuera del lienzo.
  Tope de 80 visuales. De una página alta el frontend dibuja solo la franja de la cifra.
- RF7 Nota corta: la cifra puede cambiar cuando el tablero se actualiza (todos los usuarios del chat ven lo
  mismo en Power BI: no se habla de permisos). Los PBIP locales son la versión publicada: minimapa y ubicación
  son fiables; «Esquema aproximado» solo cuando el tamaño de la página es estimado.
- RF8 `verificacion` = {estado: coincide | difiere | no_verificada, valor_tablero, detalle}; null si está
  apagada (`PROCEDENCIA_VERIFICAR=0`) o en respuestas documentales. `coincide` cambia la insignia a
  «Comprobado en el tablero»; con `difiere` el último paso explica las dos cifras. A lo sumo UNA consulta DAX
  extra por respuesta, escalar, de solo lectura, con tiempo límite y por los mismos guardianes del motor; si
  falla o vence, `no_verificada` y la respuesta sale igual. Las respuestas en caché no vuelven a comprobar:
  guardan la `verificacion` de cuando se calcularon (vale mientras no cambie la huella de versión de los
  datos). Si la pregunta reemplazó un filtro del tablero, la expresión del plan ya no trae el del visual: no
  se compara (`no_verificada`, sin consulta). El tiempo límite solo cubre la ejecución (`CommandTimeout`); la
  espera de la conexión no está acotada ni cuenta como tiempo vencido, y no se suma al `motor_s` del turno.
- RF9 Fuente, botón, panel y «Detalles» nombran la MISMA página (la del visual de origen). Los filtros del
  tablero de «Detalles» van en lenguaje de negocio; los nombres técnicos solo en `diagnostico`.
- RF10 Si la página está oculta en el informe publicado, el primer paso lo avisa (se llega con el enlace o con
  los botones del tablero).

## Fuera de alcance
Enlaces a marcadores (ya se leen al lienzo, aún no se usan), incrustado, verificar tablas o visuales con
filtros propios distintos de los de la respuesta (quedan `no_verificada`).

## Criterios de aceptación
- Pruebas de `tests/procedencia/`, `tests/links/`, `tests/api/` y Vitest en verde; golden idéntico; doctor sin bajar.
