import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it } from "vitest";
import { PanelProcedencia } from "@/components/procedencia/PanelProcedencia";
import type { FiltroProcedencia, Procedencia } from "@/lib/api/tiposProcedencia";
import { procedenciaEgresos } from "@/lib/mock/procedenciaDemo";
import { documental, ENLACE, exacta, mapa } from "./procedenciaDatos";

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
