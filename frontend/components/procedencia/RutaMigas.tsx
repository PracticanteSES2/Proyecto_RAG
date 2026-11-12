import type { TramoRuta } from "@/lib/api/tiposProcedencia";

const NOMBRES: Record<TramoRuta["tipo"], string> = {
  tablero: "Tablero",
  pagina: "Página",
  visual: "Visual",
  documento: "Documento",
  seccion: "Sección",
};

/** Ruta tablero › página › visual (o documento › página › sección) en una línea. */
export function RutaMigas({ ruta, className = "" }: { ruta: TramoRuta[]; className?: string }) {
  if (!ruta.length) return null;
  return (
    <ol aria-label="Ruta del dato" className={`flex min-w-0 flex-wrap items-center gap-x-1.5 text-fg ${className}`}>
      {ruta.map((tramo, i) => (
        <li key={`${i}-${tramo.tipo}`} className="flex min-w-0 items-center gap-x-1.5">
          {i > 0 && (
            <span aria-hidden="true" className="text-fg-muted">
              ›
            </span>
          )}
          {NOMBRES[tramo.tipo] && <span className="sr-only">{NOMBRES[tramo.tipo]}: </span>}
          <span className={`truncate ${i === ruta.length - 1 ? "font-semibold" : ""}`}>{tramo.texto}</span>
        </li>
      ))}
    </ol>
  );
}
