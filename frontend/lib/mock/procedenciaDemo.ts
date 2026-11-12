/** Procedencia de ejemplo para el mock (misma forma que `Respuesta.procedencia` del backend). */
import type { EnlacePowerBI, Procedencia } from "@/lib/api/tipos";

const NOTA =
  "La cifra puede variar si tu usuario de Power BI tiene otros permisos o si el tablero se actualizó después de esta respuesta.";

/** Tarjeta de una página con un segmentador que hay que tocar: nivel «exacta» con minimapa. */
export function procedenciaOcupacion(enlace: EnlacePowerBI): Procedencia {
  return {
    nivel: "exacta",
    etiqueta_nivel: "Ruta exacta",
    motivo: null,
    ruta: [
      { tipo: "tablero", texto: "Capacidad instalada" },
      { tipo: "pagina", texto: "Ocupación" },
      { tipo: "visual", texto: "% OCUPACIÓN" },
    ],
    visual: {
      id: "v-ocupacion",
      titulo: "% OCUPACIÓN",
      tipo: "card",
      tipo_legible: "tarjeta",
      ubicacion: "arriba a la derecha",
      inferido: false,
    },
    medida: { nombre: "% Ocupación", origen: "Medida del tablero", unidad: null },
    filtros: [
      {
        etiqueta: "Periodo",
        valor: "octubre 2026",
        origen: "pregunta",
        ambito: null,
        como_aplicarlo: "segmentador",
        segmentador_id: "s-fecha",
      },
      {
        etiqueta: "Servicio",
        valor: "no es BLOQUEAR, ATENCION DOMICILIARIA",
        origen: "tablero",
        ambito: "pagina",
        como_aplicarlo: "ya_aplicado",
        segmentador_id: null,
      },
    ],
    periodo: "octubre 2026",
    agrupacion: [],
    pasos: [
      { numero: 1, texto: "Pulsa «Abrir en Power BI»: se abre el informe Capacidad instalada en la página Ocupación." },
      {
        numero: 2,
        texto:
          "Si el botón «Restablecer» (barra superior de Power BI) está activo, púlsalo: quita los filtros que hayas dejado guardados en una visita anterior.",
      },
      { numero: 3, texto: "En el segmentador «FECHA» (arriba a la izquierda) elige octubre 2026." },
      { numero: 4, texto: "Mira la tarjeta «% OCUPACIÓN», arriba a la derecha." },
      { numero: 5, texto: "La cifra de ese visual debe ser la misma de la respuesta." },
    ],
    minimapa: {
      ancho: 1280,
      alto: 720,
      estimado: true,
      nota: "Esquema aproximado: el tablero publicado puede verse distinto.",
      visuales: [
        { id: "d-fondo", x: 0, y: 0, ancho: 1280, alto: 90, z: 0, tipo: "forma", papel: "decoracion" },
        {
          id: "s-fecha",
          x: 20,
          y: 20,
          ancho: 220,
          alto: 56,
          z: 1,
          tipo: "segmentador",
          papel: "segmentador_a_usar",
          rotulo: "FECHA",
          paso: 3,
        },
        {
          id: "s-servicio",
          x: 260,
          y: 20,
          ancho: 220,
          alto: 56,
          z: 2,
          tipo: "segmentador",
          papel: "segmentador",
          rotulo: "SERVICIO",
        },
        {
          id: "v-ocupacion",
          x: 980,
          y: 110,
          ancho: 280,
          alto: 140,
          z: 3,
          tipo: "tarjeta",
          papel: "origen",
          rotulo: "% OCUPACIÓN",
          paso: 4,
        },
        {
          id: "v-barras",
          x: 20,
          y: 110,
          ancho: 940,
          alto: 590,
          z: 4,
          tipo: "gráfico de barras",
          papel: "dato",
          rotulo: "Ocupación por servicio",
        },
        { id: "v-tabla", x: 980, y: 270, ancho: 280, alto: 430, z: 5, tipo: "tabla", papel: "dato", rotulo: "Detalle" },
      ],
    },
    otras_apariciones: [
      { texto: "Capacidad instalada › Inicio › % OCUPACIÓN", tipo_legible: "tarjeta" },
      { texto: "Capacidad instalada › Ocupación › Ocupación por servicio", tipo_legible: "gráfico de barras" },
    ],
    total_apariciones: 3,
    documentos: [],
    enlace,
    nota: NOTA,
  };
}

/** Tabla agrupada que el visual no desglosa igual: nivel «aproximada», sin minimapa. */
export function procedenciaEgresos(enlace: EnlacePowerBI): Procedencia {
  const motivo = "El visual no desglosa por servicio: el desglose lo hizo el asistente.";
  return {
    nivel: "aproximada",
    etiqueta_nivel: "Ruta aproximada",
    motivo,
    ruta: [
      { tipo: "tablero", texto: "Egresos hospitalarios" },
      { tipo: "pagina", texto: "Resumen mensual" },
      { tipo: "visual", texto: "EGRESOS" },
    ],
    visual: {
      id: "v-egresos",
      titulo: "EGRESOS",
      tipo: "card",
      tipo_legible: "tarjeta",
      ubicacion: null,
      inferido: false,
    },
    medida: { nombre: "Egresos", origen: "Medida del tablero", unidad: null },
    filtros: [
      {
        etiqueta: "Periodo",
        valor: "marzo 2026",
        origen: "pregunta",
        ambito: null,
        como_aplicarlo: "enlace",
        segmentador_id: null,
      },
    ],
    periodo: "marzo 2026",
    agrupacion: ["Servicio"],
    pasos: [
      {
        numero: 1,
        texto: "Pulsa «Abrir en Power BI»: se abre el informe Egresos hospitalarios en la página Resumen mensual.",
      },
      {
        numero: 2,
        texto:
          "El enlace ya aplica Periodo: marzo 2026. Lo verás en el panel «Filtros» (a la derecha); los segmentadores de la página no cambian, no hace falta moverlos.",
      },
      { numero: 3, texto: "Mira la tarjeta «EGRESOS»." },
      { numero: 4, texto: `Úsalo como referencia, la cifra puede no ser idéntica. ${motivo}` },
    ],
    minimapa: null,
    otras_apariciones: [],
    total_apariciones: 1,
    documentos: [],
    enlace,
    nota: NOTA,
  };
}
