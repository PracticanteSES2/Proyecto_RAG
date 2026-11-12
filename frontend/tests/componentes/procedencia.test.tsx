import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";
import { MensajeAsistente } from "@/components/chat/MensajeAsistente";
import { MinimapaPagina } from "@/components/procedencia/MinimapaPagina";
import { PanelProcedencia } from "@/components/procedencia/PanelProcedencia";
import { escalaMinimapa, ventanaMinimapa } from "@/components/procedencia/ventanaMinimapa";
import type { FiltroProcedencia, Minimapa, Procedencia } from "@/lib/api/tiposProcedencia";
import { procedenciaEgresos, procedenciaOcupacion } from "@/lib/mock/procedenciaDemo";
import { mensaje, props, respuesta } from "./ayudas";

const ENLACE = { titulo: "Capacidad instalada · Ocupación", url: "https://app.powerbi.com/x" };
const exacta = procedenciaOcupacion(ENLACE);
const mapa = exacta.minimapa as Minimapa;

const documental: Procedencia = {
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

describe("PanelProcedencia", () => {
  it("aparece plegado y el resumen muestra el título, la insignia del nivel y la ruta", () => {
    const { container } = render(<PanelProcedencia procedencia={exacta} />);
    const panel = container.querySelector("details");
    expect(panel).not.toBeNull();
    expect(panel).not.toHaveAttribute("open");
    const resumen = container.querySelector("summary") as HTMLElement;
    expect(within(resumen).getByText("¿De dónde sale este dato?")).toBeInTheDocument();
    const insignia = within(resumen).getByText("Comprobado en el tablero");
    expect(insignia).toHaveAttribute("data-nivel", "exacta");
    expect(insignia).toHaveAttribute("data-comprobado", "si");
    expect(insignia.querySelector("svg")).not.toBeNull(); // icono + texto, no solo color
    const ruta = within(resumen).getByRole("list", { name: "Ruta del dato" });
    expect(
      within(ruta)
        .getAllByRole("listitem")
        .map((li) => li.textContent),
    ).toEqual(["Tablero: Capacidad instalada", "›Página: Ocupación", "›Visual: % OCUPACIÓN"]);
  });

  it("al abrirlo se ven los pasos numerados tal como los redactó el backend", async () => {
    const { container } = render(<PanelProcedencia procedencia={exacta} />);
    await userEvent.click(screen.getByText("¿De dónde sale este dato?"));
    expect(container.querySelector("details")).toHaveAttribute("open");
    const pasos = within(screen.getByRole("region", { name: "Cómo comprobarlo" })).getAllByRole("listitem");
    expect(pasos).toHaveLength(exacta.pasos.length);
    expect(pasos[2]).toHaveTextContent("Paso 3: En el segmentador «FECHA» (arriba a la izquierda) elige octubre 2026.");
    expect(screen.getByText(/Si el botón «Restablecer»/)).toBeInTheDocument();
  });

  it("separa lo que pidió el usuario de lo que el tablero ya filtra", () => {
    render(<PanelProcedencia procedencia={exacta} />);
    const filtros = screen.getByRole("region", { name: "Filtros de la cifra" });
    const pedido = within(filtros).getByText("Lo que pediste").parentElement as HTMLElement;
    expect(pedido).toHaveTextContent("Periodo:octubre 2026(ponlo en el segmentador)");
    const tablero = within(filtros).getByText("Lo que el tablero ya filtra").parentElement as HTMLElement;
    expect(tablero).toHaveTextContent("Servicio:no es BLOQUEAR, ATENCION DOMICILIARIA(de la página, ya aplicado)");
  });

  it("muestra el motivo cuando la ruta no es exacta, la nota de actualización y las otras apariciones", () => {
    const aproximada = procedenciaEgresos(ENLACE);
    const { rerender } = render(<PanelProcedencia procedencia={aproximada} />);
    expect(screen.getByText("Ruta aproximada")).toHaveAttribute("data-nivel", "aproximada");
    expect(screen.getByText(aproximada.motivo as string)).toBeInTheDocument();
    expect(screen.getByText(/cuando el tablero se actualiza/)).toBeInTheDocument();
    expect(screen.queryByText(/permisos/)).toBeNull();
    expect(screen.queryByRole("img")).toBeNull(); // sin minimapa
    expect(screen.queryByRole("region", { name: "También aparece en" })).toBeNull();
    rerender(<PanelProcedencia procedencia={{ ...exacta, total_apariciones: 9, apariciones_restantes: 6 }} />);
    const otras = screen.getByRole("region", { name: "También aparece en" });
    expect(within(otras).getAllByRole("listitem")).toHaveLength(2);
    expect(otras).toHaveTextContent("y 6 más."); // el número llega del backend
    rerender(<PanelProcedencia procedencia={{ ...exacta, total_apariciones: 9 }} />);
    expect(screen.getByRole("region", { name: "También aparece en" })).not.toHaveTextContent("más.");
  });

  it("la insignia va en verde solo si la verificación coincide; si no se pudo comprobar, lo dice bajo los pasos", () => {
    const aproximada = procedenciaEgresos(ENLACE);
    const { rerender } = render(<PanelProcedencia procedencia={aproximada} />);
    expect(screen.getByText("Ruta aproximada")).not.toHaveAttribute("data-comprobado");
    expect(screen.getByText(/no se comparó automáticamente/)).toHaveAttribute("data-verificacion", "no_verificada");
    const difiere: Procedencia = {
      ...aproximada,
      nivel: "calculada",
      etiqueta_nivel: "Calculada por el asistente",
      verificacion: { estado: "difiere", valor_tablero: "91 %", detalle: "En el tablero verás 91 %; el asistente…" },
    };
    rerender(<PanelProcedencia procedencia={difiere} />);
    expect(screen.getByText("Calculada por el asistente")).not.toHaveAttribute("data-comprobado");
    expect(screen.queryByText(/En el tablero verás/)).toBeNull(); // va en el último paso, que redacta el backend
    rerender(<PanelProcedencia procedencia={{ ...difiere, verificacion: null }} />);
    expect(screen.getByText("Calculada por el asistente")).toBeInTheDocument();
  });

  it("no pinta «undefined» ni se rompe con valores de enumeración que este cliente no conoce", () => {
    const raro = { ...exacta.filtros[0], como_aplicarlo: "marcador", ambito: "modelo" } as unknown as FiltroProcedencia;
    const repetido = exacta.filtros[1];
    const desconocida = {
      ...exacta,
      nivel: "comprobada",
      etiqueta_nivel: "Nivel nuevo",
      verificacion: null,
      ruta: [...exacta.ruta, { tipo: "marcador", texto: "SOLO UCI" }],
      filtros: [raro, repetido, repetido],
      otras_apariciones: [exacta.otras_apariciones[0], exacta.otras_apariciones[0]],
      minimapa: { ...mapa, visuales: [...mapa.visuales, { ...mapa.visuales[0], id: "x", papel: "marcador" }] },
    } as unknown as Procedencia;
    const errores: unknown[] = [];
    const original = console.error;
    console.error = (...args: unknown[]) => errores.push(args);
    try {
      const { container } = render(<PanelProcedencia procedencia={desconocida} />);
      expect(container.textContent).not.toContain("undefined");
      expect(screen.getByText("Nivel nuevo")).toBeInTheDocument();
      expect(screen.getByRole("img").querySelectorAll("rect")).toHaveLength(mapa.visuales.length + 1);
    } finally {
      console.error = original;
    }
    expect(errores).toEqual([]); // sin avisos de claves repetidas de React
  });

  it("en una respuesta documental lista los documentos y no muestra pasos ni minimapa", () => {
    render(<PanelProcedencia procedencia={documental} />);
    expect(screen.getByText("Documentación")).toHaveAttribute("data-nivel", "documental");
    const documentos = screen.getByRole("region", { name: "Documentos consultados" });
    expect(
      within(documentos)
        .getAllByRole("listitem")
        .map((li) => li.textContent),
    ).toEqual(["gestion_camas › GESTIÓN CAMAS › Visualizaciones", "inicio › INICIO"]);
    expect(screen.queryByRole("region", { name: "Cómo comprobarlo" })).toBeNull();
    expect(screen.queryByRole("img")).toBeNull();
  });
});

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
        { id: "s", x: 40, y: 2700, ancho: 220, alto: 60, z: 1, tipo: "segmentador", papel: "segmentador_a_usar", paso: 3 },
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
        { id: "s", x: 40, y: 20, ancho: 220, alto: 60, z: 1, tipo: "segmentador", papel: "segmentador_a_usar", paso: 3 },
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
