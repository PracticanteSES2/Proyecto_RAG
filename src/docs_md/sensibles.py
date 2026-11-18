"""
Columnas sensibles por su nombre: credenciales y datos que identifican o contactan a una persona.

    from src.docs_md.sensibles import es_credencial, es_dato_personal
    es_credencial("usu_password")      # True: no se lista entre las columnas de la tabla
    es_dato_personal("NOMBRE_PACIENTE")  # True: sus valores no se documentan
    es_dato_personal("NOMBRE_MEDICO")    # False: los nombres de colaboradores se permiten (decisión 2026-11-12)

Solo marca; ningún motor de consulta bloquea estas columnas (la documentación no debe prometerlo).
"""

from __future__ import annotations

import re

_CREDENCIAL = re.compile(r"clave|password|passwd|contrase|pwd|token|secret", re.I)
# Identificación y contacto de pacientes y personas, con límites para no tomar atributos como
# FECHADOCUMENTO, ESTADODOCUMENTO, TIPO_PACIENTE o CONFIRMADO.
_PERSONAL = re.compile(
    r"^paciente$|nom\w*_?paciente|paciente_?nom|pac_?(pri|seg)?(nom|ape)|gpa\w*nom|acudiente|nomemergencia"
    r"|c[eé]dula|identificaci[oó]n|^(usu_|pac_?)?documento(_?paciente)?$|num_?(doc|id)|n[uú]mero_? ?(de )?documento"
    r"|documentnumber|documento de identidad|email|correo|tel[eé]fono|celular|direcci[oó]n|fecnac|nacimiento"
    r"|^firma|firma$", re.I)


def es_credencial(columna: str) -> bool:
    return bool(_CREDENCIAL.search(columna))


def es_dato_personal(columna: str) -> bool:
    """Columna que por su nombre identifica o contacta a una persona (no la de un colaborador que agrupa cifras)."""
    return bool(_PERSONAL.search(columna)) and not es_credencial(columna)
