import type { Minimapa, PapelVisual, VisualMinimapa } from "@/lib/api/tiposProcedencia";
import { DESTACADOS, escalaMinimapa, ventanaMinimapa } from "./ventanaMinimapa";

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
        // Un papel que este cliente no conoce se pinta como un visual de datos.
        className={CLASES[visual.papel] ?? CLASES.dato}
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

/**
 * Esquema de la página: el visual de origen y los segmentadores a usar van resaltados y con el número de su
 * paso. De una página alta solo se dibuja la franja donde están (ver `ventanaMinimapa`).
 */
export function MinimapaPagina({ minimapa }: { minimapa: Minimapa }) {
  const ventana = ventanaMinimapa(minimapa);
  const escala = escalaMinimapa(ventana);
  const papeles = new Set(minimapa.visuales.map((v) => v.papel));
  return (
    <figure className="m-0">
      <svg
        role="img"
        aria-label={minimapa.descripcion ?? "Esquema de la página."}
        viewBox={`${ventana.x} ${ventana.y} ${ventana.ancho} ${ventana.alto}`}
        preserveAspectRatio="xMidYMid meet"
        className="block max-h-80 w-full max-w-md rounded-md border border-border bg-surface"
      >
        {minimapa.visuales.map((visual, i) => (
          <Pieza key={`${i}-${visual.id}`} visual={visual} escala={escala} />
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
        {ventana.recortada && <p className="mt-1">La página es larga: se muestra solo la parte donde está la cifra.</p>}
        {minimapa.nota && <p className="mt-1">{minimapa.nota}</p>}
      </figcaption>
    </figure>
  );
}
