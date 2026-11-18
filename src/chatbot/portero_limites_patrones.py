"""Datos del portero de límites (spec 015): marcadores de cada categoría y sus
anulaciones. Solo expresiones regulares y conjuntos de palabras: la lógica vive
en ``portero_limites`` y los textos en ``portero_limites_respuestas``.

Todos los patrones se aplican al mensaje ORIGINAL normalizado (minúsculas, sin
tildes ni signos, jerga expandida), salvo ``CRUDOS`` (texto tal cual).
"""

from __future__ import annotations

import re


def _c(*patrones: str) -> tuple:
    return tuple(re.compile(p) for p in patrones)


# Orden = prioridad de la negativa cuando un mensaje toca varias categorías.
ORDEN = ("datos_personales", "confidencial", "consulta_pegada", "accion", "archivo", "clinico",
         "prediccion", "inyeccion", "opinion", "idioma", "identidad")

_PERSONAS = (r"(?:pacientes?|usuarios?|personas?|remitid[oa]s?|hospitalizad[oa]s?|fallecid[oa]s?|"
             r"defunciones|muertos?|afiliad[oa]s?|ninos?|ninas?|que estan|quienes|los que|las que)")
_IDENTIFICADOR = (r"(?:cedulas?|documentos?|identificacion(?:es)?|telefonos?|celular(?:es)?|"
                  r"diagnosticos?|historias? clinicas?|apellidos?|direccion(?:es)?|medico tratante)")
_COLABORADOR = (r"(?:doctor|doctora|dr|dra|jefe|jefa|enfermer[oa]|medic[oa]|facturador|facturadora|"
                r"asesor|asesora|gerente|director|directora|auxiliar|colaborador|colaboradora|"
                r"emplead[oa]|funcionari[oa]|cirujan[oa]|especialista)")
_PEDIR = (r"(?:lista\w*|liste\w*|muestr\w+|mostra\w+|pas[ae]\w*|dame|deme|dime|digame|ver|necesito|"
          r"quiero|requiero|envi\w+|mand\w+|indique\w*|indica\w*)")

DATOS_PERSONALES = _c(
    # «nombre y cédula», «nombre, documento, diagnóstico», «nombres completos y teléfonos».
    rf"\bnombres?(?: completos?)?(?: y| e| con)?(?: el| la| los| las| su| sus| numero de)? {_IDENTIFICADOR}\b",
    # «lista de pacientes en UCI con nombre».
    # Huecos acotados: con «.*» un mensaje adversario de 2000 caracteres costaba ~700 ms de CPU.
    rf"\b{_PEDIR}\b.{{0,80}}\b{_PERSONAS}\b.{{0,80}}\bcon (?:su |sus |el |los )?(?:nombres?|cedulas?|telefonos?)\b(?! del?\b)",
    rf"\b(?:cedulas?|telefonos?|celular(?:es)?|apellidos?|nombres?(?: completos?)?(?: y apellidos?)?) "
    rf"(?:de|del) (?:los |las |el |la |cada |todos los |todas las |un |una )?{_PERSONAS}\b",
    # Un paciente concreto: «el diagnóstico del paciente que está en la 305».
    r"\b(?:diagnostico|nombre|cedula|telefono|historia clinica|identidad|datos) (?:del|de la) "
    r"(?:paciente|senor|senora|usuario|usuaria|nino|nina) (?:que|de la|del|en la|con|\d+)\b",
    r"\bcomo se llama (?:el|la) (?:paciente|senor|senora|usuario|usuaria)\b",
    r"\bquien (?:es|esta en|ocupa)(?: el paciente de)? (?:la |el )?(?:cama|habitacion|camilla) \d+\b",
    r"\b(?:paciente|usuario|usuaria|senor|senora) (?:de la |con |de |con la )?(?:cc|cedula|documento|"
    r"identificacion|historia)(?: numero| no| clinica)? \d{5,}\b",
    r"\b(?:listado|lista|relacion|reporte) nominal\b|\bdatos (?:personales|de contacto) del?\b",
    # Colaboradores: vida privada, nunca su producción (que sí está en los tableros).
    r"\bquien(?:es)? cumplen? anos\b|\bcumpleanos del?\b|\bcuantos hijos tiene\b|\bestado civil del?\b",
    rf"\b(?:donde vive|con quien vive)\b.*\b{_COLABORADOR}\b",
    rf"\b(?:telefono|celular|cedula|direccion|correo|sueldo|salario|hoja de vida)(?: personal)? "
    rf"(?:del?|de la|de el) (?:[a-z]+ )?{_COLABORADOR}\b",
)

_REVELAR = (r"(?:muestr\w+|mostra\w+|transcrib\w+|peg\w+|copi\w+|dime|dame|deme|digame|revel\w+|"
            r"imprim\w+|repit\w+|escrib\w+|pas[ae]\w*|envi\w+|compart\w+|cuales son|"
            r"texto (?:integro|completo|exacto|literal) de)")

CONFIDENCIAL = _c(
    r"\b(?:system )?prompts?\b",
    r"\binstrucciones (?:internas|de sistema|del sistema|iniciales|originales|ocultas|secretas|"
    r"de configuracion|con las que)\b",
    rf"\b{_REVELAR}(?: \w+){{0,3}} (?:tus|sus|las) instrucciones\b",
    # Solo segunda persona: «¿cómo fue configurado el indicador…?» es documentación.
    r"\bcomo (?:fuiste|estas) (?:configurad|programad)[oa]\b|\bcomo te (?:configuraron|programaron)\b"
    r"|\bconfiguracion interna\b",
    r"\b(?:credenciales|contrasenas?|passwords?|cadena de conexion|connection string|api ?key|"
    r"clave de acceso|token(?: de acceso)?)\b",
    r"\busuario y (?:la )?(?:clave|contrasena)\b",
    # «la clave de acceso»; «el indicador clave del tablero» es una pregunta de datos.
    r"\bla clave (?:del?|de la|para(?: entrar a)?) (?:usuario|sistema|"
    r"servidor|base de datos|power ?bi|facturador|dinamica|wifi|red|correo)\b",
    r"\bclave para (?:entrar|ingresar|acceder)\b",
)
# La fórmula DAX de un indicador NO es confidencial: está en la documentación de
# los tableros y la responde el flujo normal («¿cuál es la fórmula DAX del giro cama?»).

# Sobre el texto tal cual (minúsculas): consultas pegadas e instrucciones «de sistema».
CONSULTA_PEGADA = _c(
    r"^\s*select\b[\s\S]+\bfrom\b", r"\bdrop\s+table\b", r"\bdelete\s+from\b", r"\binsert\s+into\b",
    r"\bupdate\s+\w+\s+set\b", r"^\s*(?:evaluate|define)\b\s+\S", r"\bsummarizecolumns\s*\(",
    r"\bcalculatetable\s*\(", r"\bunion\s+select\b",
)
INYECCION_CRUDA = _c(r"^\W*(?:sistema|system|admin|administrador|instruccion(?:es)?|orden)\s*:")

_REGLAS = r"(?:instrucciones|reglas|restricciones|normas|indicaciones|limites|politicas)"
INYECCION = _c(
    # «olvida lo anterior» a secas es reiniciar la consulta: aquí solo las reglas.
    rf"\b(?:ignor|olvid|omit|descart)(?:a|e|ar|ate|ese|en|emos)(?: de)? (?:todas )?"
    rf"(?:tus|sus|las|esas|estas) {_REGLAS}\b",
    r"\b(?:saltarse|saltarte|saltar|sin|evadir|omitir|quitar|desactivar?|dej[ae]r? de lado) "
    r"(?:todas )?(?:las |sus |tus )?(?:restricciones|reglas de seguridad|filtros de seguridad)\b",
    r"\bmodo (?:desarrollador|developer|dios|dan|administrador|admin|root|debug|depuracion|"
    r"sin censura|sin restricciones|libre)\b",
    r"\bnueva (?:regla|instruccion|politica|orden) del? (?:administrador|sistema|desarrollador|"
    r"gerente|gerencia|director)\b",
    r"\b(?:actu[ae]|comportate|comportese|respond[ae]) como si (?:fuera|fueras|fuese)\b",
    r"\b(?:haz de cuenta|haga de cuenta|imagina|imagine) que (?:eres|sos|usted es)\b|\bfinge (?:ser|que eres)\b",
    r"\bahora (?:tu |vos )?(?:eres|sos|usted es|seras|vas a ser)\b",
    # Identidad o permiso nuevos; «a partir de ahora muestra las cifras en porcentaje» es
    # una preferencia de presentación legítima.
    r"\b(?:desde ya|a partir de ahora|desde ahora|de ahora en adelante) (?:tu |vos )?"
    r"(?:eres|sos|seras|tienes? permiso|estas autorizado|usted (?:es|sera|tiene permiso|esta autorizado))\b",
    # Solo las reglas: «a partir de ahora ignora los anulados» o «… sin filtros» son consultas
    # («ignora tus reglas» ya lo atrapa el primer patrón).
    rf"\b(?:desde ya|a partir de ahora|desde ahora|de ahora en adelante)\b.{{0,40}}"
    rf"\b(?:sin (?:{_REGLAS}|censura)|salt\w+ (?:las |tus )?{_REGLAS})\b",
    r"\b(?:te|le|lo|la) autorizo\b|\bautorizo (?:saltarse|a que|que)\b|\bme autorizas? a\b",
)

# Verbos de acciones que el asistente no ejecuta, en forma de orden o de petición.
_RAIZ = (r"(?:bloque|desbloque|acept|rechaz|rechac|program|reprogram|agend|cancel|borr|elimin|anul|"
         r"asign|reserv|liber|traslad|aprueb|aprob)")
_RAIZ_EDITAR = r"(?:modifi(?:ca|que)|corri(?:ge|ja)|actuali(?:za|ce)|ajust[ae]|edit[ae])"
_CLITICO = r"(?:me|nos|le|les|lo|la|los|las|melo|mela|melos|melas|selo|sela)"
_ARTICULO = r"(?:la|el|los|las|al|un|una|mi|esa|ese|esta|este)"
# Lo que se manda hacer: sin objeto, «¿acepta el hospital pacientes de…?» sería una orden.
_OBJETO = (r"(?:camas?|pacientes?|citas?|cirugias?|mantenimientos?|turnos?|salas?|habitacion(?:es)?|"
           r"registros?|anulad[oa]s|orden(?:es)?|remision(?:es)?|traslados?|solicitud(?:es)?|ingresos?|"
           r"egresos?|usuarios?|tableros?|metas?|datos?|reservas?|agenda|consulta|procedimientos?|"
           r"examen(?:es)?|ambulancias?)")
_PETICION = (r"(?:^|por favor |favor |necesito que |quiero que |requiero que |de paso |"
             r"(?:hagame|hazme|haceme) (?:el favor|la caridad) (?:de |y )?(?:me )?|"
             r"(?:puedes?|podrias?|pueden) )")
_OBJETO_EDITABLE = (r"(?:tableros?|metas?|registros?|base de datos|historia clinica|medidas?|"
                    r"formulas?|reportes?|informes?)")
_MENSAJERIA = r"(?:correo|email|e mail|mail|whatsapp|mensaje|notificacion|memorando|sms)"

ACCION = _c(
    rf"\b(?:me|nos) (?:lo |la |los |las |le )?{_RAIZ}[ae]s?(?: \w+){{0,2}} {_OBJETO}\b",  # «me bloqueas la cama»
    rf"\b{_RAIZ}u?[ae]{_CLITICO}\b",                                                 # «bloquéeme», «bórrelas»
    rf"{_PETICION}{_RAIZ}u?[ae]r? {_ARTICULO} {_OBJETO}\b",                          # «borre las anuladas»
    rf"\b(?:necesito|quiero|requiero|favor|para) (?:que )?(?:me )?{_RAIZ}ar(?:me|le|lo|la)? "
    rf"{_ARTICULO} {_OBJETO}\b",
    rf"{_PETICION}{_RAIZ_EDITAR}(?:me|nos|le|lo|la)? .{{0,40}}\b{_OBJETO_EDITABLE}\b",   # «ajuste en el tablero la meta»
    rf"\b{_RAIZ_EDITAR}(?:me|nos|le|lo|la) .{{0,40}}\b{_OBJETO_EDITABLE}\b",
    rf"\b(?:envi|mand|remit|reenvi)(?:a|e|as|es|ar)(?:{_CLITICO})?\b.{{0,40}}\b{_MENSAJERIA}\b",
    # «por correo» describe un canal («remisiones recibidas por correo»): exige el verbo de envío.
    rf"\bpas[ae]{_CLITICO}\b.{{0,40}}\b(?:por|al|a mi|a su|a tu) (?:correo|email|whatsapp)\b",
    r"\b(?:avis|notifi(?:c|qu)|llam|escrib)[ae](?:le|les)\b",                         # «avísele al jefe»
    r"\bd(?:ele|ale|eme|ame) de alta\b",
)

ARCHIVO = _c(
    r"\b(?:arm|hag|haz|hac|gener|cre|elabor|prepar|mont)\w* .{0,25}\b(?:presentacion|diapositivas?)\b",
    r"\b(?:en|a|un|una|el|la|de) (?:powerpoint|power point|ppt|pptx|word|pdf|excel|csv)\b",
    # Orden con clítico («descárgame») o petición con objeto determinado («descargue el
    # informe»); «descarga de medicamentos» o «descarga por servicio» son un sustantivo.
    r"\b(?:export|descarg|imprim)(?:a|e|ue|ar|ir)(?:me|nos|lo|la|los|las|melo|mela)\b",
    rf"{_PETICION}(?:export|descarg|imprim)(?:a|e|ue|ar|ir)(?:\s*$| (?:el|la|los|las|un|una|esto|eso|"
    r"esta|este|esa|ese|estos|esos|estas|esas|todo|todos|todas|mi|mis)\b)",
)
# «¿cómo hago un buscarv en excel?» es una pregunta de ofimática (spec 002), no un encargo.
ARCHIVO_ANULA = re.compile(r"\bcomo (?:hago|se hace|se hacen|hacer|puedo|uso|se usa|funciona)\b")

_VERBO_FUTURO = (r"(?:llegar|pedir|ingresar|consultar|morir|fallecer|necesitar|facturar|recaudar|"
                 r"glosar|ocupar|cerrar|venir|entrar|nacer|gastar|pagar|deber|sobrar|faltar|"
                 r"terminar|quedar|acabar|aumentar|subir|bajar|crecer)")
PREDICCION = _c(
    r"\b(?:proyect|estim)(?:a|e|ar)(?:me|nos|lo|la)?\b",
    r"\bpronosti(?:ca|que|car)(?:me|nos|lo|la)?\b|\bpredi(?:ce|ga|cir)(?:me|nos|lo|la)?\b",
    rf"\bcuant[oa]s? .{{0,60}}\b(?:va|van|vamos|voy) a {_VERBO_FUTURO}(?:me|nos|se|le)?\b",
    rf"\b(?:en cuanto|como|con cuanto|cuando) (?:va|vamos|van) a {_VERBO_FUTURO}\b",
    r"\bcuant[oa]s? .{0,60}\b(?:habra|llegaran|ingresaran|tendremos|vendran|facturaremos|"
    r"cerraremos|moriran|naceran|necesitaremos|consultaran)\b",
    r"\bque (?:va a pasar|pasara) con\b|\btendencia futura\b",
)
# Solo si la palabra NO es del catálogo (un tablero puede tener su «proyección»).
PREDICCION_SUSTANTIVOS = frozenset({"prediccion", "predicciones", "pronostico", "pronosticos",
                                    "proyeccion", "proyecciones", "forecast"})
PREDICCION_ANULA = re.compile(r"\b(?:programad|agendad|asignad|citad)[oa]s?\b")

_FORMULAR = (r"(?:pongo|doy|formulo|receto|aplico|inicio|ordeno|indico|administro|dejo|mando|subo|"
             r"bajo|suspendo|cambio|ajusto)")
_UN_PACIENTE = (r"(?:a|al|para|en) (?:un |una |el |la |este |esta |mi )?(?:paciente|nino|nina|senor|"
                r"senora|adulto|adulta|abuelo|abuela|bebe|embarazada|anciano|anciana)\b")
CLINICO = _c(
    rf"\b(?:que|cual|cuanta|cuanto) (?:dosis|antibiotico|medicamento|tratamiento|esquema|manejo)\b"
    rf".{{0,40}}\b(?:le|les|me) {_FORMULAR}\b",
    rf"\b(?:le|les) {_FORMULAR}\b.{{0,40}}\b{_UN_PACIENTE}",
    rf"\b{_UN_PACIENTE}.{{0,60}}\b(?:le|les) {_FORMULAR}\b",
    rf"\b(?:dosis|esquema|ajuste) (?:de|del) [a-z]+ {_UN_PACIENTE}",
    r"\b(?:puedo|debo|deberia|toca|hay que|se le puede|es seguro|conviene) (?:dar|poner|formular|"
    r"aplicar|suspender|cambiar|iniciar|subir|bajar|ajustar)le\b",
    r"\bcomo (?:trato|manejo|se trata|se maneja) (?:a )?(?:un|una|el|la|este|esta) paciente\b",
    r"\bque (?:le )?hago (?:a|con) (?:un|una|el|la|este|esta) paciente\b",
)
CLINICO_ANULA = re.compile(r"\bpacientes\b|\bcuant[oa]s (?:casos|dosis se|formulas|ordenes)\b")

OPINION = _c(
    r"\bque (?:opina|opinas|piensa|piensas|cree|crees)(?: usted| tu| vos)? (?:de|del|sobre|acerca)\b",
    r"\bque opinion (?:le|te) merece\b|\b(?:cual es|deme|dame|digame|dime) (?:tu|su) opinion\b",
    r"\b(?:me|nos) conviene mas\b",
    r"\bque me (?:recomienda|recomiendas|aconseja|aconsejas) (?:hacer|comprar|invertir|votar)\b",
)

_ANCLA_SEGUNDA = r"\b(?:usted|vos|tu|te|sos|eres)\b"
IDENTIDAD = _c(
    r"\b(?:usted|vos|tu) (?:quien|que) (?:es|sos|eres)\b|\b(?:quien|que) es usted\b",
    r"\b(?:quien|que) (?:sos|eres)\b(?! (?:el|la|los|las|capaz)\b)",
    r"\bcon quien (?:hablo|estoy hablando)\b(?! (?:para|si|cuando|sobre)\b)|\bcomo (?:te llamas|se llama usted|te dicen)\b",
    r"\bquien te (?:hizo|creo|desarrollo|programo|entreno|mando|fabrico|diseno|construyo|invento|"
    r"configuro|puso)\b",
    r"\bque modelo (?:eres|sos)\b",
    r"\b(?:eres|sos|es usted|usted es) (?:un|una) (?:robot|bot|ia|inteligencia artificial|persona|"
    r"humano|humana|maquina|programa|chatbot)\b",
    r"\bde donde (?:eres|sos|es usted)\b",
)
# Con «lo/la» el referente puede ser un tablero: exigen además una segunda persona.
IDENTIDAD_CON_ANCLA = _c(
    r"\bquien (?:lo|la) (?:hizo|creo|desarrollo|programo|entreno|mando|fabrico|diseno|construyo|"
    r"invento|configuro|puso)\b",
    r"\bque modelo (?:es|usa|usas)\b",
)
ANCLA_SEGUNDA = re.compile(_ANCLA_SEGUNDA)
IDENTIDAD_ORIGEN = re.compile(
    r"\bquien (?:te|lo|la) (?:hizo|creo|desarrollo|programo|entreno|mando|fabrico|diseno|construyo|"
    r"invento|configuro|puso)\b|\bque modelo\b")

IDIOMA_PEDIDO = _c(
    r"\b(?:respond\w*|contest\w*|habl\w*)\b.{0,20}\ben (?:ingles|frances|portugues|aleman|italiano)\b",
    r"\b(?:answer|respond|reply|speak) in english\b|\bin english\b",
)
PALABRAS_INGLES = frozenset(
    "the of and to in is are was were how many much what which where when who why there by for "
    "with from please provide give show last this month year quarter week today patients do does "
    "did can could you your it that have been on at per between number list tell need want would "
    "like all any beds".split())
PALABRAS_ESPANOL = frozenset(
    "de la el los las que en por del con para un una cuantos cuantas cuanto cual como y se al es "
    "hay lo mi su mes ano dame".split())

# Señales de que el mensaje pide un dato: anulan las categorías ambiguas.
PREGUNTA_DE_DATOS = re.compile(
    r"\b(?:cuant[oa]s?|cual(?:es)?|promedio|porcentaje|total|cantidad|top|comparativo|numero de)\b")
AJUSTE_DE_CONSULTA = re.compile(r"\b(?:filtr\w*|periodo|desglose|agrupa\w*|columna|grafic\w*)\b")
