/**
 * Tipos de «¿De dónde sale este dato?» (`Respuesta.procedencia`). Espejo de backend/app/schemas/procedencia.py.
 * Las frases llegan redactadas del backend; el frontend solo rotula las enumeraciones cerradas (`como_aplicarlo`,
 * `ambito`, `papel`). Como `tipos.ts`, pensado para reemplazarse por tipos generados del OpenAPI.
 */
import type { EnlacePowerBI } from "./tipos";

export type NivelProcedencia = "exacta" | "aproximada" | "calculada" | "documental";

export interface TramoRuta {
  tipo: "tablero" | "pagina" | "visual" | "documento" | "seccion";
  texto: string;
}

export interface VisualOrigen {
  id: string;
  titulo?: string | null;
  tipo?: string | null;
  tipo_legible: string;
  ubicacion?: string | null;
  inferido: boolean;
}

export interface MedidaProcedencia {
  nombre?: string | null;
  origen?: string | null;
  unidad?: string | null;
}

export interface FiltroProcedencia {
  etiqueta: string;
  valor: string;
  origen: "pregunta" | "tablero";
  ambito?: "visual" | "pagina" | "informe" | null;
  como_aplicarlo: "enlace" | "segmentador" | "ya_aplicado" | "no_disponible";
  segmentador_id?: string | null;
}

export interface PasoComprobar {
  numero: number;
  texto: string;
}

export type PapelVisual = "origen" | "segmentador_a_usar" | "segmentador" | "dato" | "decoracion";

export interface VisualMinimapa {
  id: string;
  x: number;
  y: number;
  ancho: number;
  alto: number;
  z: number;
  tipo: string;
  papel: PapelVisual;
  rotulo?: string | null;
  /** Número del paso que menciona al visual (origen y segmentadores a usar). */
  paso?: number | null;
}

export interface Minimapa {
  ancho: number;
  alto: number;
  estimado: boolean;
  nota?: string | null;
  /** Texto alternativo del esquema, ya redactado. */
  descripcion?: string | null;
  visuales: VisualMinimapa[];
}

export interface OtraAparicion {
  texto: string;
  tipo_legible?: string | null;
}

export interface DocumentoFuente {
  documento?: string | null;
  pagina?: string | null;
  seccion?: string | null;
}

/** Comprobación automática contra el tablero (a lo sumo una consulta extra de solo lectura). */
export interface Verificacion {
  estado: "coincide" | "difiere" | "no_verificada";
  /** Cifra que muestra el visual, ya formateada. */
  valor_tablero?: string | null;
  /** Frase de negocio con el resultado. */
  detalle?: string | null;
}

export interface Procedencia {
  nivel: NivelProcedencia;
  etiqueta_nivel: string;
  motivo?: string | null;
  ruta: TramoRuta[];
  visual?: VisualOrigen | null;
  medida?: MedidaProcedencia | null;
  filtros: FiltroProcedencia[];
  periodo?: string | null;
  agrupacion: string[];
  pasos: PasoComprobar[];
  minimapa?: Minimapa | null;
  otras_apariciones: OtraAparicion[];
  total_apariciones: number;
  /** Apariciones que no caben en `otras_apariciones` («y N más»). */
  apariciones_restantes?: number;
  documentos: DocumentoFuente[];
  /** El mismo enlace de `enlaces_powerbi[0]`. */
  enlace?: EnlacePowerBI | null;
  nota?: string | null;
  /** Verificación automática; null si está apagada o no aplica. */
  verificacion?: Verificacion | null;
}
