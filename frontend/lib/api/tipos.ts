/**
 * Tipos del contrato API v1 del backend (FastAPI).
 *
 * ÚNICO archivo de tipos de la API: está pensado para reemplazarse por tipos generados desde el OpenAPI del
 * backend (p. ej. `openapi-typescript`). Los supuestos que el contrato v1 no fija están marcados con «Supuesto»
 * y documentados en specs/007-frontend-chat/contracts/api-v1.md.
 */

// ---------------------------------------------------------------- REST

export interface ConversacionCreada {
  conversacion_id: string;
}

export interface SolicitudTurno {
  mensaje: string;
  diagnostico: boolean;
  opcion_id?: string;
}

export interface TurnoCreado {
  turno_id: string;
}

/** Supuesto: valores iguales a los del registro de calificaciones de Streamlit. */
export type ValorCalificacion = "buena" | "mala";

export interface SolicitudCalificacion {
  valor: ValorCalificacion;
  comentario?: string;
}

/** Forma real de GET /capacidades (espejo de `Capacidades` en backend/app/schemas/sistema.py). */
export interface CapacidadesApi {
  listo: boolean;
  tableros_datos: string[];
  tableros_documentacion: string[];
  ejemplos: string[];
}

/** Lo que muestra la bienvenida; el cliente lo arma desde `CapacidadesApi` (lib/api/capacidades.ts). */
export interface Capacidad {
  titulo: string;
  descripcion: string;
}

export interface EjemploPregunta {
  texto: string;
  categoria?: string;
}

export interface Capacidades {
  capacidades: Capacidad[];
  ejemplos: EjemploPregunta[];
}

/** Supuesto: forma de GET /salud. Cualquier fallo de red o respuesta no-2xx se trata como «caído». */
export interface Salud {
  estado: "ok" | "degradado";
  detalle?: string;
}

/** Supuesto: turno guardado que devuelve GET /conversaciones/{id} para restaurar el historial. */
export interface TurnoGuardado {
  turno_id: string;
  mensaje: string;
  opcion_id?: string;
  respuesta?: EventoRespuesta;
  avisos?: EventoAviso[];
  calificacion?: SolicitudCalificacion;
}

export interface ConversacionGuardada {
  conversacion_id: string;
  turnos: TurnoGuardado[];
}

/** Forma real de GET /conversaciones/{id} (espejo de `Historial` en backend/app/schemas/conversaciones.py). */
export interface MensajeHistorialApi {
  rol: "usuario" | "asistente";
  turno_id?: string | null;
  fecha?: string | null;
  texto?: string | null;
  via?: "texto" | "opcion" | null;
  respuesta?: EventoRespuesta | null;
  error?: { mensaje: string; codigo?: string } | null;
  contrapregunta_vigente?: boolean;
}

export interface HistorialApi {
  conversacion_id: string;
  creada?: string | null;
  actualizada?: string | null;
  turno_activo?: string | null;
  mensajes: MensajeHistorialApi[];
}

// ---------------------------------------------------------------- SSE

export type Etapa =
  | "entendiendo"
  | "buscando_indicador"
  | "preparando_opciones"
  | "conectando_powerbi"
  | "consultando_powerbi"
  | "revisando_documentacion"
  | "redactando"
  | "finalizando";

/** Solo modo diagnóstico: el modo normal nunca habla de filas ni de otras consultas (specs/009-experiencia-espera). */
export interface EventoCola {
  /** 1 = es la siguiente; 0 = desconocida. */
  posicion: number;
  en_curso: number;
}

export interface EventoProgreso {
  etapa: Etapa;
  frase: string;
  /** Segundos desde el inicio del turno. Solo para ordenar/medir: nunca se muestra con diagnóstico apagado. */
  t: number;
}

/** Fragmento de la respuesta que se está redactando: se AÑADE al borrador; `respuesta` lo reemplaza. */
export interface EventoToken {
  texto: string;
}

export interface EventoEspera {
  /** 1..4 (umbrales 10, 25, 50, 90 s). Nunca se muestra como texto. */
  nivel: number;
  frase: string;
  t: number;
}

export interface Fuente {
  titulo: string;
  tablero?: string;
  pagina?: string;
}

export interface EnlacePowerBI {
  titulo: string;
  url: string;
}

export interface OpcionContrapregunta {
  id: string;
  texto: string;
  descripcion?: string;
}

export interface Contrapregunta {
  pregunta: string;
  opciones: OpcionContrapregunta[];
}

/** Supuesto: claves conocidas del objeto libre `diagnostico`; el resto se muestra como JSON. */
export interface Diagnostico {
  dax?: string;
  razonamiento?: string;
  tiempos?: { etapa: string; segundos: number }[];
  [clave: string]: unknown;
}

// ------------------------------------------------- procedencia («¿De dónde sale este dato?»)
// Espejo de backend/app/schemas/procedencia.py. Todos los textos llegan redactados del backend.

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
  documentos: DocumentoFuente[];
  /** El mismo enlace de `enlaces_powerbi[0]`. */
  enlace?: EnlacePowerBI | null;
  nota?: string | null;
  /** Reservado: resultado de la verificación automática (fase siguiente). */
  verificacion?: Record<string, unknown> | null;
}

export interface EventoRespuesta {
  turno_id: string;
  texto_markdown: string;
  ruta: string;
  fuentes: Fuente[];
  enlaces_powerbi: EnlacePowerBI[];
  procedencia?: Procedencia | null;
  contrapregunta?: Contrapregunta;
  degradada: boolean;
  aviso?: string;
  diagnostico?: Diagnostico;
}

export type MotivoAviso = "saturado" | "sin_redaccion";

export interface EventoAviso {
  motivo: MotivoAviso;
  texto: string;
}

export interface EventoError {
  mensaje: string;
  codigo: string;
}

export type EventoFin = Record<string, never>;

/** Unión discriminada de todos los eventos SSE de un turno. */
export type EventoTurno =
  | { tipo: "cola"; datos: EventoCola }
  | { tipo: "progreso"; datos: EventoProgreso }
  | { tipo: "espera"; datos: EventoEspera }
  | { tipo: "token"; datos: EventoToken }
  | { tipo: "respuesta"; datos: EventoRespuesta }
  | { tipo: "aviso"; datos: EventoAviso }
  | { tipo: "error"; datos: EventoError }
  | { tipo: "fin"; datos: EventoFin };

export type TipoEvento = EventoTurno["tipo"];

export const TIPOS_EVENTO: readonly TipoEvento[] = [
  "cola",
  "progreso",
  "espera",
  "token",
  "respuesta",
  "aviso",
  "error",
  "fin",
] as const;
