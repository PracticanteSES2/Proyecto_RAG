---
tablero: TABLERO CARTERA
pagina: GENERAL
nombre_funcional: Cartera por edades y tendencia de la cartera (por confirmar)
bloque: General
tablas: [CARTERA]
actualizado: 2026-11-30
version: 3
---

# GENERAL

## Propósito
Por sus páginas (CARTERA X EDADES, TENDENCIA CARTERA) y las columnas de la tabla CARTERA, muestra la cartera por tercero con saldo, vencimiento, días de atraso, rangos de edad de la cartera y radicación. Interpretación por confirmar con el área dueña.

El informe TABLERO CARTERA del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO CARTERA» y tiene 2 páginas en Power BI: CARTERA X EDADES, TENDENCIA CARTERA. El modelo tiene 1 tabla, 2 medidas, 5 columnas calculadas y 0 relaciones. Páginas visibles: CARTERA X EDADES y TENDENCIA CARTERA (todas las del informe).

## Fuentes de datos
- **CARTERA**: Tabla del modelo en modo Import, con 30 columnas visibles: NITTERCERO, DIGITOVERI, TIPODOCTER, NOMTERCERO, TIPODOC, OIDDOC, DOCUMENTO, FECHADOCUMENTO, SALDOACTUAL, FECHAVENCIMIENTO, ESTADODOCUMENTO, RADICADO, ESTADORADICADO, FECHARADICACIONENTIDAD, DIASATRASO, VLRINIDOCUME, SIN VENCER, RANGO 1, RANGO 2, RANGO 3, RANGO 4, RANGO 5, RANGO 6, PLANBENEFICIO, VALORRADICADO, MOSTRAR, TOTAL, PARTICULARES, RADICADOS, ANTICIPOS. Columnas calculadas: MOSTRAR, TOTAL, PARTICULARES, RADICADOS, ANTICIPOS. Guarda las medidas PRP_RADICADO, %recuperacion. Qué representa cada fila: un registro de la tabla GEN_CARTERA de la base DWSES (consulta `select * from GEN_CARTERA`); la consulta comentada en el PBIP apunta a la función planillaUsuario.dbo.CARTERAxEDADESxFECHACORTE, pero no es la que carga. Origen: consulta SQL sobre GEN_CARTERA en la base DWSES (Import).
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 1 tabla hay 1 en modo Import. Según el PBIP, origen de las tablas: SQL Server, base DWSES. La consulta de cada tabla se resume en el diccionario.

## Definiciones
- **Medida PRP_RADICADO**: Suma de CARTERA[RADICADOS] (documentos con estado «RADICADO ENTIDAD») dividida entre el número de valores de CARTERA[DOCUMENTO]. Significado de negocio por confirmar. Unidad: porcentaje. Medida [PRP_RADICADO] de la tabla CARTERA; la fórmula DAX literal está en el diccionario.
- **Medida %recuperacion**: Suma de CARTERA[VALORRADICADO] dividida entre la suma de CARTERA[VLRINIDOCUME] (división directa, sin DIVIDE). Significado de negocio por confirmar. Unidad: porcentaje. Medida [%recuperacion] de la tabla CARTERA; la fórmula DAX literal está en el diccionario.

## Observaciones
- **PBIP del informe**: Los visuales, filtros, segmentadores y la navegación de cada página se tomaron del PBIP del informe (carpeta tableros/TABLERO CARTERA); el diccionario dice dónde se usa cada medida y columna.
- **Qué se puede consultar**: Constan las 2 medidas del modelo con su fórmula (Definiciones y diccionario) y las tablas, columnas y relaciones. Cada página documenta sus indicadores, visuales y filtros desde el PBIP.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: CARTERA[DOCUMENTO]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: No hay documento del propietario: todo lo descrito sale del PBIP y de los metadatos del modelo. El significado de negocio marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
- **2026-11-30 · v3**: Actualizado con el PBIP: navegación y relaciones, origen SQL de las tablas, frases de las medidas iguales al diccionario y observaciones sin la marca «Sin PBIP» (fuente: PBIP «TABLERO CARTERA»).
