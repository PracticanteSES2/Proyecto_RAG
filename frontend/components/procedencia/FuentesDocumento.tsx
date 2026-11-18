import type { DocumentoFuente } from "@/lib/api/tiposProcedencia";
import { IconoDocumento } from "@/components/ui/Iconos";

/** Documentos de donde salió una respuesta documental: documento › página › sección. */
export function FuentesDocumento({ documentos }: { documentos: DocumentoFuente[] }) {
  if (!documentos.length) return null;
  return (
    <section aria-label="Documentos consultados">
      <h4 className="text-xs font-semibold tracking-wide text-fg-muted uppercase">Documentos consultados</h4>
      <ul className="mt-1 space-y-1">
        {documentos.map((documento) => {
          const texto = [documento.documento, documento.pagina, documento.seccion].filter(Boolean).join(" › ");
          return (
            <li key={texto} className="flex items-start gap-1.5">
              <IconoDocumento tamano={14} className="mt-0.5 shrink-0 text-fg-muted" />
              <span className="break-words">{texto}</span>
            </li>
          );
        })}
      </ul>
    </section>
  );
}
