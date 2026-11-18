import type { FiltroProcedencia } from "@/lib/api/tiposProcedencia";

// Rótulos de las enumeraciones cerradas del contrato (única excepción a «los textos llegan del backend»).
const COMO: Record<FiltroProcedencia["como_aplicarlo"], string> = {
  enlace: "va en el enlace",
  segmentador: "ponlo en el segmentador",
  ya_aplicado: "ya aplicado",
  no_disponible: "no se puede poner con clics",
};

const AMBITO: Record<NonNullable<FiltroProcedencia["ambito"]>, string> = {
  visual: "del visual",
  pagina: "de la página",
  informe: "del informe",
};

/** «(de la página, ya aplicado)». Un valor que este cliente no conoce se omite en vez de pintar «undefined». */
function aclaracion(filtro: FiltroProcedencia): string {
  const partes = [filtro.ambito ? AMBITO[filtro.ambito] : null, COMO[filtro.como_aplicarlo]].filter(Boolean);
  return partes.length ? `(${partes.join(", ")})` : "";
}

function Grupo({ titulo, filtros }: { titulo: string; filtros: FiltroProcedencia[] }) {
  if (!filtros.length) return null;
  return (
    <div>
      <h5 className="font-semibold text-fg">{titulo}</h5>
      <ul className="mt-1 space-y-1">
        {filtros.map((filtro, i) => (
          <li key={`${i}-${filtro.etiqueta}`} className="flex flex-wrap items-baseline gap-x-1.5">
            <span className="font-semibold">{filtro.etiqueta}:</span>
            <span className="break-words">{filtro.valor}</span>
            <span className="text-xs text-fg-muted">{aclaracion(filtro)}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}

/** Filtros de la cifra en dos grupos: lo que pidió el usuario y lo que el tablero ya trae. */
export function FiltrosAplicados({ filtros }: { filtros: FiltroProcedencia[] }) {
  if (!filtros.length) return null;
  return (
    <section aria-label="Filtros de la cifra" className="space-y-2">
      <h4 className="text-xs font-semibold tracking-wide text-fg-muted uppercase">Filtros</h4>
      <Grupo titulo="Lo que pediste" filtros={filtros.filter((f) => f.origen === "pregunta")} />
      <Grupo titulo="Lo que el tablero ya filtra" filtros={filtros.filter((f) => f.origen === "tablero")} />
    </section>
  );
}
