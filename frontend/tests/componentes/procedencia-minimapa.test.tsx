import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { MensajeAsistente } from "@/components/chat/MensajeAsistente";
import { MinimapaPagina } from "@/components/procedencia/MinimapaPagina";
import { escalaMinimapa, ventanaMinimapa } from "@/components/procedencia/ventanaMinimapa";
import type { Minimapa } from "@/lib/api/tiposProcedencia";
import { mensaje, props, respuesta } from "./ayudas";
import { exacta, mapa } from "./procedenciaDatos";

describe("MinimapaPagina", () => {
  it("dibuja la página con viewBox y describe el origen y los segmentadores a usar", () => {
    render(<MinimapaPagina minimapa={mapa} />);
    const esquema = screen.getByRole("img");
    expect(esquema).toHaveAttribute("viewBox", "0 0 1280 720");
    // La descripción llega redactada del backend (con su artículo: «la tarjeta»).
    expect(esquema).toHaveAccessibleName(mapa.descripcion as string);
    expect(mapa.descripcion).toContain("es la tarjeta «% OCUPACIÓN»");
    expect(esquema.querySelectorAll("rect")).toHaveLength(mapa.visuales.length);
  });

  it("resalta y numera solo el visual de origen y los segmentadores que hay que usar", () => {
    render(<MinimapaPagina minimapa={mapa} />);
    const esquema = screen.getByRole("img");
    const numerados = [...esquema.querySelectorAll("g")].filter((g) => g.querySelector("text"));
    expect(numerados.map((g) => [g.getAttribute("data-papel"), g.querySelector("text")?.textContent])).toEqual([
      ["segmentador_a_usar", "3"],
      ["origen", "4"],
    ]);
  });

  it("lleva la leyenda de los papeles presentes y la nota de esquema aproximado solo si el backend la manda", () => {
    const { rerender } = render(<MinimapaPagina minimapa={mapa} />);
    expect(screen.getByText("Visual de la cifra")).toBeInTheDocument();
    expect(screen.getByText("Segmentador que debes usar")).toBeInTheDocument();
    expect(screen.queryByText(/Esquema aproximado/)).toBeNull();
    expect(screen.queryByText(/La página es larga/)).toBeNull();
    rerender(<MinimapaPagina minimapa={{ ...mapa, estimado: true, nota: "Esquema aproximado: tamaño estimado." }} />);
    expect(screen.getByText(/Esquema aproximado/)).toBeInTheDocument();
  });

  it("en una página alta (1280×3259) recorta a la franja de la cifra y los números de paso siguen legibles", () => {
    const alta: Minimapa = {
      ancho: 1280,
      alto: 3259,
      estimado: false,
      visuales: [
        { id: "fondo", x: 0, y: 0, ancho: 1280, alto: 3259, z: 0, tipo: "forma", papel: "decoracion" },
        {
          id: "s",
          x: 40,
          y: 2700,
          ancho: 220,
          alto: 60,
          z: 1,
          tipo: "segmentador",
          papel: "segmentador_a_usar",
          paso: 3,
        },
        { id: "v", x: 900, y: 2900, ancho: 300, alto: 150, z: 2, tipo: "tarjeta", papel: "origen", paso: 4 },
      ],
    };
    render(<MinimapaPagina minimapa={alta} />);
    const esquema = screen.getByRole("img");
    const [x, y, ancho, alto] = (esquema.getAttribute("viewBox") as string).split(" ").map(Number);
    expect([x, ancho]).toEqual([0, 1280]);
    expect(alto).toBeLessThanOrEqual(1280 * 1.2); // una franja, no los 3259 de alto
    expect(y).toBeLessThanOrEqual(2700); // contiene el segmentador a usar…
    expect(y + alto).toBeGreaterThanOrEqual(3050); // …y el visual de la cifra
    expect(y + alto).toBeLessThanOrEqual(3259);
    // El esquema se pinta como mucho a 448×320 px (max-w-md, max-h-80): tamaño del número en pantalla.
    const pxPorUnidad = Math.min(448 / ancho, 320 / alto);
    const numero = Number(esquema.querySelector("text")?.getAttribute("font-size"));
    expect(numero * pxPorUnidad).toBeGreaterThanOrEqual(12);
    expect(screen.getByText(/La página es larga/)).toBeInTheDocument();
  });

  it("si la franja no se puede recortar, la escala la fija la dimensión que limita (el alto)", () => {
    const separados: Minimapa = {
      ancho: 1280,
      alto: 3259,
      estimado: false,
      visuales: [
        {
          id: "s",
          x: 40,
          y: 20,
          ancho: 220,
          alto: 60,
          z: 1,
          tipo: "segmentador",
          papel: "segmentador_a_usar",
          paso: 3,
        },
        { id: "v", x: 900, y: 3000, ancho: 300, alto: 150, z: 2, tipo: "tarjeta", papel: "origen", paso: 4 },
      ],
    };
    const ventana = ventanaMinimapa(separados);
    expect([ventana.y, ventana.alto, ventana.recortada]).toEqual([0, 3259, false]);
    expect(13 * escalaMinimapa(ventana) * (320 / ventana.alto)).toBeGreaterThanOrEqual(12);
    // Página apaisada normal: entera y con la escala de siempre (ancho / 320).
    expect(ventanaMinimapa(mapa)).toEqual({ x: 0, y: 0, ancho: 1280, alto: 720, recortada: false });
    expect(escalaMinimapa(ventanaMinimapa(mapa))).toBe(4);
  });
});

describe("procedencia en la respuesta del chat", () => {
  it("el panel aparece bajo la respuesta cuando el backend la manda", () => {
    render(<MensajeAsistente {...props} mensaje={mensaje([respuesta({ procedencia: exacta })])} />);
    expect(screen.getByText("¿De dónde sale este dato?")).toBeInTheDocument();
    expect(screen.getByRole("link", { name: /Abrir en Power BI ›/ })).toBeInTheDocument();
  });

  it("sin procedencia (charla, contrapregunta) no hay panel", () => {
    render(<MensajeAsistente {...props} mensaje={mensaje([respuesta({ procedencia: null })])} />);
    expect(screen.queryByText("¿De dónde sale este dato?")).toBeNull();
  });
});
