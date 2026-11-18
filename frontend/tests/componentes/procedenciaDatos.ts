import type { Minimapa, Procedencia } from "@/lib/api/tiposProcedencia";
import { procedenciaOcupacion } from "@/lib/mock/procedenciaDemo";

/** Datos compartidos por las pruebas del panel «¿De dónde sale este dato?». */
export const ENLACE = { titulo: "Capacidad instalada · Ocupación", url: "https://app.powerbi.com/x" };
export const exacta = procedenciaOcupacion(ENLACE);
export const mapa = exacta.minimapa as Minimapa;

export const documental: Procedencia = {
  nivel: "documental",
  etiqueta_nivel: "Documentación",
  ruta: [
    { tipo: "documento", texto: "gestion_camas" },
    { tipo: "pagina", texto: "GESTIÓN CAMAS" },
    { tipo: "seccion", texto: "Visualizaciones" },
  ],
  filtros: [],
  agrupacion: [],
  pasos: [],
  otras_apariciones: [],
  total_apariciones: 0,
  documentos: [
    { documento: "gestion_camas", pagina: "GESTIÓN CAMAS", seccion: "Visualizaciones" },
    { documento: "inicio", pagina: "INICIO", seccion: null },
  ],
  nota: "La respuesta se redactó con la documentación del tablero, no con una consulta a Power BI.",
};
