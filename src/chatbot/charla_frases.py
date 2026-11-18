"""Frases y vocativos de charla que amplían las reglas del portero (spec 015):
agradecimientos y despedidas de varias frases («Dios le pague, muy amable, que
tenga buena tarde») y tratamientos que acompañan a la charla («doctora»,
«ome», «sumercé»). Solo datos: la lógica vive en ``portero``."""

from __future__ import annotations

# Añadidas tras la revisión adversarial (spec 001) y la evaluación por perfiles
# (spec 015). Normalizadas: minúsculas, sin tildes ni signos.
FRASES_EXTRA = {
    "saludo": ["buenos dias a todos", "hola a todos", "buenas tardes a todos",
               "quiubo parce", "q hubo", "que hubo"],
    "estado": ["como me le va"],
    "agradecimiento": [
        "gracias parce", "gracias por todo", "muchas gracias por todo", "gracias por su ayuda",
        "muchas gracias por la ayuda", "muchas gracias por su ayuda", "muchas gracias por tu ayuda",
        "gracias por tu ayuda", "gracias por la informacion", "muy gentil", "tan amable",
        "tan querido", "tan querida", "se le agradece", "le agradezco", "le agradezco mucho",
        "dios lo bendiga", "dios la bendiga", "dios te bendiga",
    ],  # «eso es todo» NO: tras una contrapregunta es una respuesta, no una despedida
    "despedida": [
        "hasta manana", "hasta la proxima", "feliz noche", "buena tarde", "que tenga buena tarde",
        "que tenga buen dia", "que tenga buena noche", "que tengas buena tarde",
        "que tengas buen dia", "que tengas buena noche", "que este muy bien", "que le vaya bien",
        "que te vaya bien", "pase buena tarde", "cuidese", "cuidate",
    ],
    "identidad": ["cual es tu nombre"],
    "capacidades": ["necesito ayuda", "que opciones hay"],
}

# Tratamientos e interjecciones: se ignoran SOLO si el resto del mensaje es,
# entero y sin erratas, una o varias frases de charla.
VOCATIVOS = frozenset({
    "ome", "home", "hombre", "parce", "parcero", "parcera", "sumerce", "senor", "senora",
    "senorita", "doc", "doctor", "doctora", "jefe", "jefa", "amigo", "amiga", "mijo", "mija",
    "mano", "hermano", "aja", "ay", "uy", "eh", "ey", "vea", "mire", "ah", "y", "e", "mi", "amor",
    "querido", "querida",
})

# Hasta cuántas frases de charla puede unir un mensaje (dos admiten una errata;
# tres o más, ninguna).
MAX_FRASES = 4
