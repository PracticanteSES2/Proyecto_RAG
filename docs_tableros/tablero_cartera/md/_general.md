---
tablero: TABLERO CARTERA
pagina: GENERAL
nombre_funcional: Cartera por edades y tendencia de la cartera (por confirmar)
bloque: General
tablas: [CARTERA]
actualizado: 2026-11-18
version: 2
---

# GENERAL

## Propósito
Por sus páginas (CARTERA X EDADES, TENDENCIA CARTERA) y las columnas de la tabla CARTERA, muestra la cartera por tercero con saldo, vencimiento, días de atraso, rangos de edad de la cartera y radicación. Interpretación por confirmar con el área dueña.

El informe TABLERO CARTERA del área de trabajo Gestion Clinica usa el modelo semántico «TABLERO CARTERA» y tiene 2 páginas en Power BI: CARTERA X EDADES, TENDENCIA CARTERA. El modelo tiene 1 tabla, 2 medidas, 5 columnas calculadas y 0 relaciones. Sin PBIP local, no constan los visuales ni los filtros de las páginas.

## Fuentes de datos
- **CARTERA**: Tabla del modelo en modo Import, con 30 columnas visibles: NITTERCERO, DIGITOVERI, TIPODOCTER, NOMTERCERO, TIPODOC, OIDDOC, DOCUMENTO, FECHADOCUMENTO, SALDOACTUAL, FECHAVENCIMIENTO, ESTADODOCUMENTO, RADICADO, ESTADORADICADO, FECHARADICACIONENTIDAD, DIASATRASO, VLRINIDOCUME, SIN VENCER, RANGO 1, RANGO 2, RANGO 3, RANGO 4, RANGO 5, RANGO 6, PLANBENEFICIO, VALORRADICADO, MOSTRAR, TOTAL, PARTICULARES, RADICADOS, ANTICIPOS. Columnas calculadas: MOSTRAR, TOTAL, PARTICULARES, RADICADOS, ANTICIPOS. Guarda las medidas PRP_RADICADO, %recuperacion. Qué representa cada fila: por confirmar.
- **Origen de los datos**: Según el modelo publicado (sincronizado el 2026-10-29), de 1 tabla hay 1 en modo Import. El sistema de origen y las consultas de carga no vienen en los metadatos: por confirmar.

## Definiciones
- **Medida PRP_RADICADO**: Calcula la división de la suma de la columna RADICADOS de CARTERA entre el conteo de valores de la columna DOCUMENTO de CARTERA. Significado de negocio por confirmar. Medida [PRP_RADICADO] de la tabla CARTERA; la fórmula DAX literal está en el diccionario.
- **Medida %recuperacion**: Calcula la división de la suma de la columna VALORRADICADO de CARTERA entre la suma de la columna VLRINIDOCUME de CARTERA. Significado de negocio por confirmar. Medida [%recuperacion] de la tabla CARTERA; la fórmula DAX literal está en el diccionario.

## Observaciones
- **Sin PBIP**: No hay PBIP ni .pbix local de este informe: no constan los visuales, filtros, segmentadores, semáforos ni la navegación de sus páginas. De cada página solo se conoce el nombre (catálogo de enlaces de Power BI).
- **Qué se puede consultar**: Constan las 2 medidas del modelo con su fórmula (Definiciones y diccionario) y las tablas, columnas y relaciones. No consta qué medida o columna muestra cada página: por confirmar.
- **Datos personales**: Por su nombre, estas columnas pueden identificar o contactar a un paciente u otra persona: CARTERA[DOCUMENTO]. Sus valores no se documentan. Los nombres de colaboradores (médicos, cirujanos, asesores) no entran en esta lista: se pueden usar para agrupar o comparar cifras.
- **Sin documentación del propietario**: Todo lo descrito sale del catálogo de páginas y de los metadatos del modelo; lo marcado por confirmar debe validarlo el área dueña del tablero.

## Historial de cambios
- **2026-11-12 · v1**: Documentación inicial generada del catálogo de páginas y de los metadatos del modelo publicado (2026-10-29), sin PBIP ni documentación del propietario.
- **2026-11-18 · v2**: Actualizado con el generador: columnas de credenciales fuera de las tablas y marca de datos personales.
