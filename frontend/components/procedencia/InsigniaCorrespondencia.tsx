import type { ReactNode } from "react";
import type { NivelProcedencia } from "@/lib/api/tiposProcedencia";
import { IconoBase } from "@/components/ui/IconoBase";
import { IconoCheck, IconoDocumento } from "@/components/ui/Iconos";

const CLASES: Record<NivelProcedencia, string> = {
  exacta: "border-success-border bg-success-bg text-success",
  aproximada: "border-warning-border bg-warning-bg text-warning",
  calculada: "border-info-border bg-info-bg text-info",
  documental: "border-diag-border bg-diag-bg text-diag",
};

const ICONOS: Record<NivelProcedencia, ReactNode> = {
  exacta: <IconoCheck tamano={12} />,
  aproximada: (
    <IconoBase tamano={12}>
      <path d="M4 9c3-3 5-3 8 0s5 3 8 0M4 16c3-3 5-3 8 0s5 3 8 0" />
    </IconoBase>
  ),
  calculada: (
    <IconoBase tamano={12}>
      <rect x="5" y="3" width="14" height="18" rx="2" />
      <path d="M9 7h6M9 12h.01M15 12h.01M9 16h.01M15 16h.01" />
    </IconoBase>
  ),
  documental: <IconoDocumento tamano={12} />,
};

/** Nivel de correspondencia con el tablero: icono + texto (el color nunca es la única señal). */
export function InsigniaCorrespondencia({ nivel, etiqueta }: { nivel: NivelProcedencia; etiqueta: string }) {
  return (
    <span
      data-nivel={nivel}
      className={`inline-flex shrink-0 items-center gap-1 rounded-pill border px-2 py-0.5 text-xs font-semibold ${CLASES[nivel]}`}
    >
      {ICONOS[nivel]}
      {etiqueta}
    </span>
  );
}
