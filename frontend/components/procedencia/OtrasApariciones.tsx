import type { OtraAparicion } from "@/lib/api/tiposProcedencia";

/**
 * Otros visuales del tablero que muestran el mismo indicador. El backend manda hasta cinco y cuántos quedan
 * sin listar (`restantes`): aquí no se cuenta nada.
 */
export function OtrasApariciones({ apariciones, restantes }: { apariciones: OtraAparicion[]; restantes: number }) {
  if (!apariciones.length) return null;
  return (
    <section aria-label="También aparece en">
      <h4 className="text-xs font-semibold tracking-wide text-fg-muted uppercase">También aparece en</h4>
      <ul className="mt-1 space-y-0.5">
        {apariciones.map((aparicion, i) => (
          <li key={`${i}-${aparicion.texto}`}>
            {aparicion.texto}
            {aparicion.tipo_legible && <span className="text-fg-muted"> ({aparicion.tipo_legible})</span>}
          </li>
        ))}
      </ul>
      {restantes > 0 && <p className="mt-0.5 text-xs text-fg-muted">y {restantes} más.</p>}
    </section>
  );
}
