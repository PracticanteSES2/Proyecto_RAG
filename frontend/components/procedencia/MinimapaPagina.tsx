import type { Minimapa, PapelVisual, VisualMinimapa } from "@/lib/api/tiposProcedencia";

const CLASES: Record<PapelVisual, string> = {
  origen: "fill-success-bg stroke-success",
  segmentador_a_usar: "fill-info-bg stroke-primary",
  segmentador: "fill-surface-2 stroke-border-strong",
  dato: "fill-surface stroke-border-strong",
  decoracion: "fill-surface-2 stroke-border",
};

const LEYENDA: { papel: PapelVisual; texto: string }[] = [
  { papel: "origen", texto: "Visual de la cifra" },
  { papel: "segmentador_a_usar", texto: "Segmentador que debes usar" },
  { papel: "segmentador", texto: "Otros segmentadores" },
];

const DESTACADOS: PapelVisual[] = ["origen", "segmentador_a_usar"];

function descripcion(mapa: Minimapa): string {
  const origen = mapa.visuales.find((v) => v.papel === "origen");
  const usar = mapa.visuales.filter((v) => v.papel === "segmentador_a_usar");
  const partes = ["Esquema de la página."];
  if (origen) {
    partes.push(
      `El visual de la cifra es ${origen.tipo}${origen.rotulo ? ` «${origen.rotulo}»` : ""}${origen.paso ? ` (paso ${origen.paso})` : ""}.`,
    );
  }
  for (const s of usar) partes.push(`Segmentador «${s.rotulo ?? s.tipo}»${s.paso ? ` (paso ${s.paso})` : ""}.`);
  return partes.join(" ");
}

function Pieza({ visual, escala }: { visual: VisualMinimapa; escala: number }) {
  const destacado = DESTACADOS.includes(visual.papel);
  const radio = 11 * escala;
  return (
    <g data-papel={visual.papel}>
      <rect
        x={visual.x}
        y={visual.y}
        width={visual.ancho}
        height={visual.alto}
        rx={4 * escala}
        strokeWidth={(destacado ? 3 : 1) * escala}
        strokeDasharray={visual.papel === "segmentador_a_usar" ? `${6 * escala} ${4 * escala}` : undefined}
        className={CLASES[visual.papel]}
      />
      {destacado && visual.paso != null && (
        <>
          <circle cx={visual.x + radio} cy={visual.y + radio} r={radio} className="fill-primary" />
          <text
            x={visual.x + radio}
            y={visual.y + radio}
            textAnchor="middle"
            dominantBaseline="central"
            fontSize={13 * escala}
            fontWeight={700}
            className="fill-on-primary"
          >
            {visual.paso}
          </text>
        </>
      )}
    </g>
  );
}

/** Esquema de la página: el visual de origen y los segmentadores a usar van resaltados y con el número de su paso. */
export function MinimapaPagina({ minimapa }: { minimapa: Minimapa }) {
  // Las medidas del lienzo cambian de un tablero a otro: los trazos y números se escalan al ancho.
  const escala = Math.max(minimapa.ancho, 1) / 320;
  const papeles = new Set(minimapa.visuales.map((v) => v.papel));
  return (
    <figure className="m-0">
      <svg
        role="img"
        aria-label={descripcion(minimapa)}
        viewBox={`0 0 ${minimapa.ancho} ${minimapa.alto}`}
        preserveAspectRatio="xMidYMid meet"
        className="block max-h-80 w-full max-w-md rounded-md border border-border bg-surface"
      >
        {minimapa.visuales.map((visual) => (
          <Pieza key={visual.id} visual={visual} escala={escala} />
        ))}
      </svg>
      <figcaption className="mt-1.5 text-xs text-fg-muted">
        <ul className="flex flex-wrap gap-x-3 gap-y-1">
          {LEYENDA.filter((item) => papeles.has(item.papel)).map((item) => (
            <li key={item.papel} className="inline-flex items-center gap-1">
              <svg width={12} height={12} viewBox="0 0 12 12" aria-hidden="true">
                <rect x={1} y={1} width={10} height={10} rx={2} strokeWidth={2} className={CLASES[item.papel]} />
              </svg>
              {item.texto}
            </li>
          ))}
        </ul>
        {minimapa.nota && <p className="mt-1">{minimapa.nota}</p>}
      </figcaption>
    </figure>
  );
}
