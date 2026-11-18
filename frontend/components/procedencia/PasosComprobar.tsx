import type { PasoComprobar, Verificacion } from "@/lib/api/tiposProcedencia";

interface Props {
  pasos: PasoComprobar[];
  /** Verificación automática. Si coincide o difiere, el backend ya lo explica en el último paso. */
  verificacion?: Verificacion | null;
}

/** Pasos numerados para llegar a la misma cifra en Power BI (el backend los redacta). */
export function PasosComprobar({ pasos, verificacion }: Props) {
  if (!pasos.length) return null;
  return (
    <section aria-label="Cómo comprobarlo">
      <h4 className="text-xs font-semibold tracking-wide text-fg-muted uppercase">Cómo comprobarlo</h4>
      <ol className="mt-1.5 space-y-1.5">
        {pasos.map((paso) => (
          <li key={paso.numero} className="flex gap-2">
            <span
              aria-hidden="true"
              className="mt-0.5 inline-flex size-5 shrink-0 items-center justify-center rounded-pill bg-primary text-xs font-semibold text-on-primary"
            >
              {paso.numero}
            </span>
            <span>
              <span className="sr-only">Paso {paso.numero}: </span>
              {paso.texto}
            </span>
          </li>
        ))}
      </ol>
      {verificacion?.estado === "no_verificada" && verificacion.detalle && (
        <p data-verificacion="no_verificada" className="mt-1.5 text-xs text-fg-muted">
          {verificacion.detalle}
        </p>
      )}
    </section>
  );
}
