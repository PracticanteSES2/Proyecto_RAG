"""Esquema de «¿De dónde sale este dato?» (contrato v1, campo opcional `Respuesta.procedencia`).

Lo calcula `src.chatbot.procedencia`; aquí solo se documenta la forma. Las frases llegan redactadas: el
frontend no arma frases ni decide el nivel; solo rotula las enumeraciones cerradas de este contrato
(`como_aplicarlo`, `ambito`, `papel`). Nunca incluye rutas de archivo, DAX ni nombres técnicos.
"""
from typing import Literal

from pydantic import BaseModel, Field

from backend.app.schemas.comunes import Enlace

Nivel = Literal["exacta", "aproximada", "calculada", "documental"]


class TramoRuta(BaseModel):
    tipo: Literal["tablero", "pagina", "visual", "documento", "seccion"]
    texto: str


class VisualOrigen(BaseModel):
    id: str
    titulo: str | None = None
    tipo: str | None = Field(default=None, description="Tipo de Power BI (card, tableEx…)")
    tipo_legible: str = Field(description="«tarjeta», «tabla», «gráfico de barras»…")
    ubicacion: str | None = Field(default=None, description="«arriba a la derecha» (rejilla 3×3)")
    inferido: bool = False


class Medida(BaseModel):
    nombre: str | None = None
    origen: str | None = None
    unidad: str | None = None


class FiltroProcedencia(BaseModel):
    etiqueta: str
    valor: str
    origen: Literal["pregunta", "tablero"]
    ambito: Literal["visual", "pagina", "informe"] | None = None
    como_aplicarlo: Literal["enlace", "segmentador", "ya_aplicado", "no_disponible"]
    segmentador_id: str | None = Field(default=None, description="Visual del minimapa que hay que usar")


class PasoComprobar(BaseModel):
    numero: int
    texto: str


class VisualMinimapa(BaseModel):
    id: str
    x: float
    y: float
    ancho: float
    alto: float
    z: float = 0
    tipo: str
    papel: Literal["origen", "segmentador_a_usar", "segmentador", "dato", "decoracion"]
    rotulo: str | None = None
    paso: int | None = Field(default=None, description="Número del paso que lo menciona")


class Minimapa(BaseModel):
    ancho: float
    alto: float
    estimado: bool = Field(description="True: tamaño deducido de los visuales, no del lienzo real")
    nota: str | None = None
    descripcion: str | None = Field(default=None, description="Texto alternativo del esquema, ya redactado")
    visuales: list[VisualMinimapa] = []


class OtraAparicion(BaseModel):
    texto: str
    tipo_legible: str | None = None


class DocumentoFuente(BaseModel):
    documento: str | None = Field(default=None, description="Nombre del archivo, sin carpeta ni extensión")
    pagina: str | None = None
    seccion: str | None = None


class Verificacion(BaseModel):
    """Comprobación automática contra el tablero (a lo sumo una consulta escalar extra, de solo lectura)."""
    estado: Literal["coincide", "difiere", "no_verificada"]
    valor_tablero: str | None = Field(default=None, description="Cifra que muestra el visual, ya formateada")
    detalle: str | None = Field(default=None, description="Frase de negocio con el resultado")


class Procedencia(BaseModel):
    nivel: Nivel
    etiqueta_nivel: str = Field(
        description="Texto de la insignia («Ruta exacta»…; «Comprobado en el tablero» si la verificación coincide)")
    motivo: str | None = Field(default=None, description="Por qué no es exacta, en lenguaje de negocio")
    ruta: list[TramoRuta] = []
    visual: VisualOrigen | None = None
    medida: Medida | None = None
    filtros: list[FiltroProcedencia] = []
    periodo: str | None = None
    agrupacion: list[str] = []
    pasos: list[PasoComprobar] = []
    minimapa: Minimapa | None = None
    otras_apariciones: list[OtraAparicion] = []
    total_apariciones: int = 0
    apariciones_restantes: int = Field(default=0, description="Apariciones que no caben en `otras_apariciones`")
    documentos: list[DocumentoFuente] = []
    enlace: Enlace | None = Field(default=None, description="El mismo de `enlaces_powerbi[0]`")
    nota: str | None = None
    verificacion: Verificacion | None = Field(
        default=None, description="Verificación automática; null si está apagada o no aplica (documentación)")
