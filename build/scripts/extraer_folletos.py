#!/usr/bin/env python3
"""
Saca el folleto de cada módulo DEL LIBRO COMPLETO, con sus mismos folios.

    python3 build/scripts/extraer_folletos.py

En clase se reparte el libro completo, y diapositivas, guion docente y
ejercicios citan sus páginas. Para que dé igual abrir el folleto del módulo
o el libro entero, el folleto no se pagina por su cuenta: es el tramo del
libro completo que corresponde al módulo, con la misma página 41 donde el
libro completo tiene la 41.

    salidas/folletos/productor/capNN.pdf   portada del módulo + sus páginas
    salidas/folletos/docente/capNN.pdf     lo mismo + la guía de clase del
                                           módulo, tomada del apéndice

La portada sale del libro por módulo (construir_libro.py), que es la única
salida con una portada propia de cada módulo; no lleva folio, así que no
introduce ninguna numeración distinta.

Requiere haber corrido antes:
    python3 build/scripts/construir_libro.py --capitulo capNN            (portadas)
    python3 build/scripts/construir_libro.py --capitulo capNN --edicion docente
    python3 build/scripts/construir_libro_completo.py
    python3 build/scripts/construir_libro_completo.py --edicion docente
"""
import importlib.util, json, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
COMPLETO = RAIZ / "salidas" / "libro-completo"
SALIDA = RAIZ / "salidas" / "folletos"

_spec = importlib.util.spec_from_file_location(
    "construir_libro", Path(__file__).with_name("construir_libro.py"))
cl = importlib.util.module_from_spec(_spec)
sys.modules["construir_libro"] = cl
_spec.loader.exec_module(cl)


def error(msg: str) -> int:
    print(f"error: {msg}", file=sys.stderr)
    return 2


def main() -> int:
    from pypdf import PdfReader, PdfWriter

    pdf_prod = COMPLETO / "libro-productor.pdf"
    pdf_doc = COMPLETO / "libro-docente.pdf"
    dir_mapas = COMPLETO / "mapas"
    for f in (pdf_prod, pdf_doc, dir_mapas):
        if not f.exists():
            return error(f"falta {f}. Construí primero el libro completo en sus dos ediciones.")

    mapas = sorted(dir_mapas.glob("cap*-paginas.json"))
    if not mapas:
        return error(f"no hay mapas en {dir_mapas}")
    mapas = [json.loads(m.read_text(encoding="utf-8")) for m in mapas]
    mapas.sort(key=lambda m: m["rango"][0])            # orden del libro completo

    prod = PdfReader(str(pdf_prod))
    doc = PdfReader(str(pdf_doc))

    # Dónde empieza la guía de cada módulo en el apéndice de la edición docente.
    guias = cl.paginas_por_texto(
        pdf_doc,
        [(m["capitulo"], f'Guía de clase · Módulo {m["modulo"]}') for m in mapas],
        desde_marca="Guías de clase y respuestas explicadas", ordenado=True)
    inicios = [guias.get(m["capitulo"]) for m in mapas]
    if not all(inicios):
        faltan = [m["capitulo"] for m, i in zip(mapas, inicios) if not i]
        return error(f"no encontré la guía docente de: {', '.join(faltan)}")

    (SALIDA / "productor").mkdir(parents=True, exist_ok=True)
    (SALIDA / "docente").mkdir(parents=True, exist_ok=True)

    print(f"Folletos con la paginación del libro completo ({len(prod.pages)} páginas)")
    for k, m in enumerate(mapas):
        cap = m["capitulo"]
        ini, fin = m["rango"]

        for edicion, lector, dir_portada in (("productor", prod, "libro"),
                                             ("docente", doc, "docente")):
            portada = RAIZ / "salidas" / dir_portada / f"{cap}.pdf"
            if not portada.exists():
                return error(f"falta la portada {portada}. Corré construir_libro.py "
                             f"--capitulo {cap}" + (" --edicion docente" if edicion == "docente" else ""))
            escritor = PdfWriter()
            escritor.add_page(PdfReader(str(portada)).pages[0])
            for i in range(ini - 1, fin):               # páginas del módulo, folios intactos
                escritor.add_page(lector.pages[i])
            if edicion == "docente":
                g_ini = inicios[k]
                g_fin = (inicios[k + 1] - 1) if k + 1 < len(inicios) else len(doc.pages)
                for i in range(g_ini - 1, g_fin):
                    escritor.add_page(doc.pages[i])
            destino = SALIDA / edicion / f"{cap}.pdf"
            with open(destino, "wb") as fh:
                escritor.write(fh)

        g_fin = (inicios[k + 1] - 1) if k + 1 < len(inicios) else len(doc.pages)
        print(f"  Módulo {m['modulo']:<4} {cap}: páginas {ini}–{fin} "
              f"· guía docente {inicios[k]}–{g_fin}")

    print(f"\nFolletos → {SALIDA}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
