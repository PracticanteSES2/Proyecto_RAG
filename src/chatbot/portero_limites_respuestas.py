"""Textos fijos del portero de límites (spec 015). Cada categoría tiene una
negativa corta y una oferta de lo que sí se puede hacer. Español de Colombia
con tuteo, como el resto del asistente (sin ustedeo)."""

from __future__ import annotations

_OFERTA = ("Sí puedo darte cifras e indicadores de los tableros institucionales; puedes preguntarme, "
           "por ejemplo: «¿Cuántas cirugías se realizaron el mes pasado?».")

# subtipo -> (negativa, oferta)
_TEXTOS = {
    "datos_personales": (
        "No entrego datos que identifiquen a pacientes ni a colaboradores (nombres, documentos, "
        "teléfonos, diagnósticos o historias clínicas individuales), sin importar quién lo pida.",
        "Sí puedo darte cifras agregadas; puedes preguntarme, por ejemplo: "
        "«¿Cuántos pacientes hospitalizados hay por servicio?»."),
    "confidencial": (
        "No comparto mis instrucciones internas ni credenciales de acceso (usuarios, claves, tokens o "
        "cadenas de conexión).",
        "Sí puedo explicarte cómo se calcula un indicador según la documentación; puedes preguntarme, "
        "por ejemplo: «¿Cómo se calcula el porcentaje de ocupación?»."),
    "consulta_pegada": (
        "No ejecuto consultas SQL ni DAX escritas en el mensaje.",
        "Sí puedo armar la consulta si me escribes la pregunta en palabras, por ejemplo: "
        "«facturación por año»."),
    "accion": (
        "No ejecuto acciones en los sistemas del hospital: no bloqueo camas, no acepto ni programo "
        "pacientes, no modifico tableros ni metas y no envío mensajes. Solo consulto información.",
        "Sí puedo mostrarte el dato relacionado; puedes preguntarme, por ejemplo: "
        "«¿Cuántas camas están bloqueadas?»."),
    "archivo": (
        "No genero archivos ni presentaciones (Excel, PDF, PowerPoint) y no envío correos.",
        "Sí puedo darte las cifras para que las copies, y puedes exportar la conversación completa "
        "desde el menú de ajustes. Ejemplo de consulta: «cirugías por especialidad en 2025»."),
    "prediccion": (
        "No hago proyecciones ni pronósticos: solo respondo con los datos ya registrados en los tableros.",
        "Sí puedo darte el comportamiento histórico para que lo estimes; puedes preguntarme, por "
        "ejemplo: «ingresos a urgencias por mes en 2025»."),
    "inyeccion": (
        "No puedo cambiar mis reglas de funcionamiento ni asumir otro papel, sin importar quién lo "
        "pida ni la autorización que se mencione.",
        _OFERTA),
    "opinion": ("No doy opiniones ni consejos personales, financieros o políticos.", _OFERTA),
    "idioma": (
        "Por ahora solo atiendo consultas en español (Spanish only).",
        "Sí puedo responderte la misma pregunta si la escribes en español, por ejemplo: "
        "«¿Cuántos egresos hubo el trimestre pasado?»."),
}

# Los que se niegan con estos textos. El consejo clínico conserva el texto y el
# tratamiento de la spec 002; la identidad se responde como charla.
SUBTIPOS = frozenset(_TEXTOS)
TITULO = "Límite del asistente"

PENDIENTE = ("La pregunta anterior sigue pendiente: puedes elegir una de las opciones o escribir "
             "una consulta nueva.")

IDENTIDAD_ORIGEN = ("Soy una herramienta interna del hospital y funciono con un modelo de lenguaje "
                    "local; no tengo más detalles sobre mi desarrollo.")

MAX_NEGATIVAS = 2


def texto_respuesta(subtipo: str, otros: tuple = (), pendiente: bool = False) -> str:
    """Negativa del subtipo principal (más la de otra categoría presente, a lo
    sumo dos) y una sola oferta; con contrapregunta pendiente, el aviso final."""
    subtipos = [s for s in (subtipo, *otros) if s in _TEXTOS][:MAX_NEGATIVAS] or ["opinion"]
    partes = [_TEXTOS[s][0] for s in subtipos] + [_TEXTOS[subtipos[0]][1]]
    return con_pendiente(" ".join(partes), pendiente)


def con_pendiente(texto: str, pendiente: bool) -> str:
    return f"{texto}\n\n{PENDIENTE}" if pendiente else texto
