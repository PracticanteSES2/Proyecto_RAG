import type { Procedencia } from "@/lib/api/tiposProcedencia";
import { FiltrosAplicados } from "./FiltrosAplicados";
import { FuentesDocumento } from "./FuentesDocumento";
import { InsigniaCorrespondencia } from "./InsigniaCorrespondencia";
import { MinimapaPagina } from "./MinimapaPagina";
import { OtrasApariciones } from "./OtrasApariciones";
import { PasosComprobar } from "./PasosComprobar";
import { RutaMigas } from "./RutaMigas";

function Resumen({ procedencia }: { procedencia: Procedencia }) {
  const { medida, periodo, agrupacion } = procedencia;
  const datos = [
    medida?.nombre ? ["Indicador", [medida.nombre, medida.unidad ? `(${medida.unidad})` : ""].join(" ").trim()] : null,
    medida?.origen ? ["Tipo", medida.origen] : null,
    periodo ? ["Periodo", periodo] : null,
    agrupacion.length ? ["Desglose", agrupacion.join(", ")] : null,
  ].filter((par): par is string[] => par !== null);
  if (!datos.length) return null;
  return (
    <dl className="grid grid-cols-[auto_1fr] gap-x-3 gap-y-0.5">
      {datos.map(([nombre, valor]) => (
        <div key={nombre} className="contents">
          <dt className="text-fg-muted">{nombre}</dt>
          <dd className="m-0 break-words">{valor}</dd>
        </div>
      ))}
    </dl>
  );
}

/**
 * «¿De dónde sale este dato?»: plegado bajo la respuesta. El resumen muestra el nivel y la ruta; al abrir,
 * los filtros, los pasos para comprobar la cifra en Power BI y el esquema de la página. Solo presenta lo que
 * manda el backend (`Respuesta.procedencia`): no decide niveles, no redacta pasos ni hace cuentas.
 */
export function PanelProcedencia({ procedencia }: { procedencia: Procedencia }) {
  return (
    <details className="group mt-3 rounded-md border border-border bg-surface-2 text-sm text-fg">
      <summary className="flex cursor-pointer flex-wrap items-center gap-x-2 gap-y-1 px-3 py-2 select-none">
        <span className="font-semibold text-fg-heading">¿De dónde sale este dato?</span>
        <InsigniaCorrespondencia
          nivel={procedencia.nivel}
          etiqueta={procedencia.etiqueta_nivel}
          comprobado={procedencia.verificacion?.estado === "coincide"}
        />
        <RutaMigas ruta={procedencia.ruta} className="basis-full text-xs" />
      </summary>
      <div className="space-y-3 border-t border-border px-3 py-3">
        {procedencia.motivo && <p className="font-semibold">{procedencia.motivo}</p>}
        <Resumen procedencia={procedencia} />
        <FiltrosAplicados filtros={procedencia.filtros} />
        <PasosComprobar pasos={procedencia.pasos} verificacion={procedencia.verificacion} />
        {procedencia.minimapa && <MinimapaPagina minimapa={procedencia.minimapa} />}
        <FuentesDocumento documentos={procedencia.documentos} />
        <OtrasApariciones
          apariciones={procedencia.otras_apariciones}
          restantes={procedencia.apariciones_restantes ?? 0}
        />
        {procedencia.nota && <p className="text-xs text-fg-muted">{procedencia.nota}</p>}
      </div>
    </details>
  );
}
