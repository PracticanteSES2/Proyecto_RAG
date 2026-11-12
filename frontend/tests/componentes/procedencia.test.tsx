import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";
import { MensajeAsistente } from "@/components/chat/MensajeAsistente";
import { MinimapaPagina } from "@/components/procedencia/MinimapaPagina";
import { PanelProcedencia } from "@/components/procedencia/PanelProcedencia";
import type { Minimapa, Procedencia } from "@/lib/api/tiposProcedencia";
import { procedenciaEgresos, procedenciaOcupacion } from "@/lib/mock/procedenciaDemo";
import { mensaje, props, respuesta } from "./ayudas";

const ENLACE = { titulo: "Capacidad instalada · Ocupación", url: "https://app.powerbi.com/x" };
const exacta = procedenciaOcupacion(ENLACE);
const mapa = exacta.minimapa as Minimapa;

const documental: Procedencia = {
  nivel: "documental",
  etiqueta_nivel: "Documentación",
  ruta: [
    { tipo: "documento", texto: "gestion_camas.md" },
    { tipo: "pagina", texto: "GESTIÓN CAMAS" },
    { tipo: "seccion", texto: "Visualizaciones" },
  ],
  filtros: [],
  agrupacion: [],
  pasos: [],
  otras_apariciones: [],
  total_apariciones: 0,
  documentos: [
    { documento: "gestion_camas.md", pagina: "GESTIÓN CAMAS", seccion: "Visualizaciones" },
    { documento: "inicio.md", pagina: "INICIO", seccion: null },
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
    const insignia = within(resumen).getByText("Ruta exacta");
    expect(insignia).toHaveAttribute("data-nivel", "exacta");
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
    rerender(<PanelProcedencia procedencia={{ ...exacta, total_apariciones: 9 }} />);
    const otras = screen.getByRole("region", { name: "También aparece en" });
    expect(within(otras).getAllByRole("listitem")).toHaveLength(2);
    expect(otras).toHaveTextContent("y 6 más.");
  });

  it("en una respuesta documental lista los documentos y no muestra pasos ni minimapa", () => {
    render(<PanelProcedencia procedencia={documental} />);
    expect(screen.getByText("Documentación")).toHaveAttribute("data-nivel", "documental");
    const documentos = screen.getByRole("region", { name: "Documentos consultados" });
    expect(
      within(documentos)
        .getAllByRole("listitem")
        .map((li) => li.textContent),
    ).toEqual(["gestion_camas.md › GESTIÓN CAMAS › Visualizaciones", "inicio.md › INICIO"]);
    expect(screen.queryByRole("region", { name: "Cómo comprobarlo" })).toBeNull();
    expect(screen.queryByRole("img")).toBeNull();
  });
});

describe("MinimapaPagina", () => {
  it("dibuja la página con viewBox y describe el origen y los segmentadores a usar", () => {
    render(<MinimapaPagina minimapa={mapa} />);
    const esquema = screen.getByRole("img");
    expect(esquema).toHaveAttribute("viewBox", "0 0 1280 720");
    expect(esquema).toHaveAccessibleName(
      "Esquema de la página. El visual de la cifra es tarjeta «% OCUPACIÓN» (paso 4). Segmentador «FECHA» (paso 3).",
    );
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

  it("lleva la leyenda de los papeles presentes y la nota de esquema aproximado", () => {
    render(<MinimapaPagina minimapa={mapa} />);
    expect(screen.getByText("Visual de la cifra")).toBeInTheDocument();
    expect(screen.getByText("Segmentador que debes usar")).toBeInTheDocument();
    expect(screen.getByText(/Esquema aproximado/)).toBeInTheDocument();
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
