import type { Minimapa, PapelVisual } from "@/lib/api/tiposProcedencia";

/** Papeles que van resaltados y numerados en el esquema. */
export const DESTACADOS: PapelVisual[] = ["origen", "segmentador_a_usar"];

/** Lado (px) de referencia con que se pinta el esquema: `max-h-80` y el ancho mínimo útil del panel. */
const LADO_PX = 320;
/** Una página es «alta» cuando, entera, quedaría más estrecha que la mitad del espacio disponible. */
const PROPORCION_ALTA = 1.2;
const PROPORCION_FRANJA = 9 / 16;
const MARGEN = 0.08;

export interface Ventana {
  x: number;
  y: number;
  ancho: number;
  alto: number;
  /** True si solo se muestra una franja de la página (página alta). */
  recortada: boolean;
}

/**
 * Parte de la página que se dibuja. Las páginas normales van enteras; de las altas (p. ej. 1280×3259) solo la
 * franja que contiene el visual de la cifra y los segmentadores a usar, con margen: entera quedaría ilegible.
 */
export function ventanaMinimapa(mapa: Minimapa): Ventana {
  const ancho = Math.max(mapa.ancho, 1);
  const alto = Math.max(mapa.alto, 1);
  const entera = { x: 0, y: 0, ancho, alto, recortada: false };
  const destacados = mapa.visuales.filter((v) => DESTACADOS.includes(v.papel));
  if (alto / ancho <= PROPORCION_ALTA || !destacados.length) return entera;
  const margen = MARGEN * ancho;
  const arriba = Math.min(...destacados.map((v) => v.y)) - margen;
  const abajo = Math.max(...destacados.map((v) => v.y + v.alto)) + margen;
  const franja = Math.min(alto, Math.max(abajo - arriba, ancho * PROPORCION_FRANJA));
  const centro = (arriba + abajo) / 2;
  const y = Math.min(Math.max(0, centro - franja / 2), alto - franja);
  return { x: 0, y, ancho, alto: franja, recortada: franja < alto };
}

/**
 * Unidades del lienzo por píxel en pantalla: manda la dimensión que limita (el ancho en páginas apaisadas, el
 * alto en las altas). Los trazos y los números de paso se multiplican por este factor para verse siempre igual.
 */
export function escalaMinimapa(ventana: Ventana): number {
  return Math.max(ventana.ancho, ventana.alto) / LADO_PX;
}
