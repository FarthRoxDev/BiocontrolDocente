#!/usr/bin/env python3
"""
Arma EL LIBRO COMPLETO: los cinco modulos en un solo PDF, con paginacion
continua, portada general e indice general.

    python3 build/scripts/construir_libro_completo.py                 # libro del productor
    python3 build/scripts/construir_libro_completo.py --edicion docente

No es la concatenacion de los PDF por capitulo: eso daria folios que
vuelven a empezar en cada modulo y cinco portadas. Aqui se arma un unico
documento HTML con todo el contenido y se pagina de una sola vez, igual
que un libro impreso de verdad.

Los capitulos van en el ORDEN DEL TEMARIO (campo `modulo` de cada
meta.yaml), que no coincide con el orden de las carpetas capNN.
"""
import argparse, importlib.util, json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

# Se reutiliza el motor de un capitulo en vez de duplicarlo.
_spec = importlib.util.spec_from_file_location(
    "construir_libro", Path(__file__).with_name("construir_libro.py"))
cl = importlib.util.module_from_spec(_spec)
# Registrarlo antes de ejecutarlo: dataclasses resuelve sus anotaciones
# buscando el modulo en sys.modules y falla si no esta.
sys.modules["construir_libro"] = cl
_spec.loader.exec_module(cl)

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markupsafe import Markup


def orden_temario(caps):
    """Ordena por el numero de modulo del temario: 1, 2, 3.1, 3.2, 4."""
    def clave(c):
        m = cl.leer_yaml(RAIZ / "contenido" / "capitulos" / c / "meta.yaml")
        mod = str(m.get("modulo", "99"))
        partes = [int(x) for x in re.findall(r"\d+", mod)] or [99]
        return partes + [0] * (3 - len(partes))
    return sorted(caps, key=clave)


def preparar_capitulo(cap: str, es_docente: bool) -> dict:
    """Devuelve el HTML y los metadatos de un capitulo, ya renderizado."""
    dir_cap = RAIZ / "contenido" / "capitulos" / cap
    meta = cl.leer_yaml(dir_cap / "meta.yaml")
    fuente = dir_cap / "02-libro.md"
    fm, cuerpo_md = cl.partir_frontmatter(fuente.read_text(encoding="utf-8"))
    meta = {**meta, **fm}

    n = int(re.search(r"(\d+)", cap).group(1))
    aparte: dict = {}
    cuerpo_html = cl.render_nodos(cl.parsear_bloques(cuerpo_md), fuente.parent, aparte)

    ejercicios_md = dir_cap / "03-ejercicios.md"
    if ejercicios_md.exists():
        _, extra = cl.partir_frontmatter(ejercicios_md.read_text(encoding="utf-8"))
        cl.render_nodos(cl.parsear_bloques(extra), ejercicios_md.parent, aparte)

    # La guia docente se arma aparte y se imprime despues de los ejercicios
    # del modulo, fuera del indice: la edicion docente tiene que paginar el
    # libro del productor igual hasta donde empieza la guia.
    guia_html = ""
    if es_docente:
        doc_md = dir_cap / "04-docente.md"
        if doc_md.exists():
            _, cuerpo_doc = cl.partir_frontmatter(doc_md.read_text(encoding="utf-8"))
            cuerpo_doc = re.sub(r"(?m)^#\s+.*$", "", cuerpo_doc, count=1)
            html_doc = cl.render_nodos(cl.parsear_bloques(cuerpo_doc), doc_md.parent, {})
            guia_html = ('<section class="bc-docente bc-libro" id="guia-' + cap + '">'
                         '<p class="bc-docente__rotulo">Guía de clase · Módulo '
                         + str(meta.get("modulo", n)) + '</p>'
                         '<h1>' + str(meta.get("titulo", cap)) + '</h1>'
                         + html_doc + '</section>')

    # quitar el h1 propio: el titulo lo compone la apertura
    cuerpo_html = re.sub(r"<h1[^>]*>.*?</h1>", "", cuerpo_html, count=1, flags=re.DOTALL)
    modulo = str(meta.get("modulo", n))
    cuerpo_html, indice, numeracion_propia = cl.preparar_headings(cuerpo_html, modulo)

    return {
        "id": cap,
        "numero_int": n,
        "modulo": modulo,
        "titulo": meta.get("titulo", cap),
        "bajada": meta.get("bajada") or meta.get("subtitulo", ""),
        "docente": meta.get("docente") or "",
        "duracion": meta.get("duracion", ""),
        "cuerpo_html": Markup(cuerpo_html),
        "indice": indice,
        "numeracion_propia": numeracion_propia,
        "resumen": [Markup(r) for r in (aparte.get("resumen") or meta.get("resumen") or [])],
        "ejercicios": aparte.get("ejercicios", []),
        "clave": aparte.get("clave", []),
        "instruccion": meta.get("instruccion_ejercicios"),
        "guia_html": Markup(guia_html),
        "meta": meta,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Construye el libro completo en un solo PDF.")
    ap.add_argument("--edicion", choices=("productor", "docente"), default="productor")
    ap.add_argument("--papel", choices=("blanco", "crema"), default="blanco")
    ap.add_argument("--salida", default="salidas/libro-completo")
    ap.add_argument("--sin-pdf", action="store_true")
    a = ap.parse_args(argv)

    es_docente = a.edicion == "docente"
    dir_caps = RAIZ / "contenido" / "capitulos"
    caps = orden_temario([d.name for d in dir_caps.iterdir()
                          if d.is_dir() and (d / "02-libro.md").exists()])
    if not caps:
        print("error: no hay capitulos que construir", file=sys.stderr)
        return 2

    salida = Path(a.salida)
    if not salida.is_absolute():
        salida = RAIZ / salida
    salida.mkdir(parents=True, exist_ok=True)

    tokens = cl.CSS_TOKENS.read_text(encoding="utf-8")
    css_libro = cl.CSS_LIBRO.read_text(encoding="utf-8")
    if es_docente:
        css_doc = cl.CSS_LIBRO.parent / "docente.css"
        if css_doc.exists():
            css_libro += "\n" + css_doc.read_text(encoding="utf-8")
    if a.papel == "crema":
        tokens = re.sub(r"--bc-papel:\s*#[0-9A-Fa-f]{3,8};", "--bc-papel:#FAF7F0;", tokens)
        tokens = re.sub(r"--bc-papel-alt:\s*#[0-9A-Fa-f]{3,8};", "--bc-papel-alt:#F2EDE2;", tokens)

    print(f"Capitulos, en orden del temario: {', '.join(caps)}")
    capitulos = [preparar_capitulo(c, es_docente) for c in caps]

    primero = capitulos[0]["meta"]
    libro = {
        "coleccion": primero.get("coleccion", ""),
        "titulo": primero.get("libro", "Biotecnología agrícola aplicada"),
        "subtitulo": primero.get("libro_subtitulo", ""),
        "proyecto": primero.get("proyecto", ""),
        "editor": primero.get("editor", "Tecnológico de Costa Rica"),
        "edicion": primero.get("edicion", "Primera edición"),
        "anio": primero.get("anio", 2026),
        "nota_legal": primero.get("nota_legal", ""),
        "es_docente": es_docente,
    }

    dir_marca = RAIZ / "diseno" / "assets" / "marca"
    marca = {c: (dir_marca / f).resolve().as_uri() if (dir_marca / f).exists() else ""
             for c, f in (("logo", "tec-logo.svg"), ("logo_blanco", "tec-logo-blanco.svg"))}

    env = Environment(loader=FileSystemLoader(str(cl.DIR_PLANTILLAS)), autoescape=True,
                      undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
    plantilla = env.get_template("libro-completo.html")

    def render():
        return plantilla.render(css_tokens=Markup(tokens), css_libro=Markup(css_libro),
                                libro=libro, marca=marca, capitulos=capitulos)

    sufijo = "docente" if es_docente else "productor"
    archivo_html = salida / f"libro-{sufijo}.html"
    archivo_html.write_text(render(), encoding="utf-8")
    print(f"HTML  → {archivo_html}")
    if a.sin_pdf:
        return 0

    ancho_mm = (cl.leer_token_mm(tokens, "bc-pagina-ancho", 210.0)
                - cl.leer_token_mm(tokens, "bc-margen-int", 22.0)
                - cl.leer_token_mm(tokens, "bc-margen-ext", 16.0))
    alto_mm = (cl.leer_token_mm(tokens, "bc-pagina-alto", 297.0)
               - cl.leer_token_mm(tokens, "bc-margen-sup", 18.0)
               - cl.leer_token_mm(tokens, "bc-margen-inf", 18.0))

    archivo_pdf = salida / f"libro-{sufijo}.pdf"
    titulo_corrido = libro["titulo"] + (" · Edición docente" if es_docente else "")

    def medir(pdf):
        """Pagina real de cada modulo, de cada una de sus secciones (todos
        los niveles) y de sus ejercicios y su clave, leida del PDF ya
        paginado. El indice general repite los titulos, asi que la busqueda
        arranca despues de el y avanza en orden: los titulos repetidos en
        todos los modulos ("Clave de respuestas") se resuelven uno por uno."""
        buscados = []
        for c in capitulos:
            buscados.append((f'cap-{c["id"]}', c["titulo"]))
            for it in c["indice"]:
                buscados.append((f'sec-{c["id"]}-{it["slug"]}', it["titulo"]))
            if c["ejercicios"]:
                buscados.append((f'ej-{c["id"]}', f'Ejercicios del módulo {c["modulo"]}'))
            if c["clave"]:
                buscados.append((f'clave-{c["id"]}', "Clave de respuestas"))
        return cl.paginas_por_texto(pdf, buscados, desde_marca="Indice general",
                                    ordenado=True)

    # Dos pasadas: la primera mide en que pagina cae cada seccion, la
    # segunda imprime esos folios en el indice general.
    for pasada in (1, 2):
        cl.exportar(archivo_html, archivo_pdf, tokens, titulo_corrido,
                    libro["titulo"], ancho_mm * cl.MM_A_PX, alto_mm * cl.MM_A_PX)
        if pasada == 2:
            break
        paginas = medir(archivo_pdf)
        for c in capitulos:
            c["pagina"] = paginas.get(f'cap-{c["id"]}')
            for it in c["indice"]:
                it["pagina"] = paginas.get(f'sec-{c["id"]}-{it["slug"]}')
        archivo_html.write_text(render(), encoding="utf-8")

    total = cl.paginas_del_pdf(archivo_pdf)
    print(f"PDF   → {archivo_pdf} ({total} páginas)")

    # --- Mapa de paginas GLOBAL, por modulo ---------------------------
    # Es la referencia de todo el proyecto: diapositivas, guion docente y
    # ejercicios citan estas paginas, porque en clase se reparte el libro
    # completo. Lo leen realinear_paginas.py y verificar_sync.py. Sale solo
    # de la edicion del productor, que es la que tienen los productores; la
    # docente pagina igual hasta el apendice.
    if not es_docente:
        final = medir(archivo_pdf)
        dir_mapas = salida / "mapas"
        dir_mapas.mkdir(parents=True, exist_ok=True)
        aperturas = [final.get(f'cap-{c["id"]}') for c in capitulos]
        for k, c in enumerate(capitulos):
            inicio = aperturas[k]
            sig = next((a for a in aperturas[k + 1:] if a), None)
            fin_mod = (sig - 1) if sig else total
            mapa = {
                "capitulo": c["id"],
                "modulo": c["modulo"],
                "titulo": c["titulo"],
                "referencia": "libro completo",
                "total_paginas": total,
                "rango": [inicio, fin_mod],
                "paginas": {
                    "apertura": inicio,
                    "ejercicios": final.get(f'ej-{c["id"]}'),
                    "clave": final.get(f'clave-{c["id"]}'),
                },
                "secciones": [
                    {"nivel": it["nivel"], "numero": it["numero"], "titulo": it["titulo"],
                     "slug": it["slug"], "pagina": final.get(f'sec-{c["id"]}-{it["slug"]}')}
                    for it in c["indice"]
                ],
            }
            faltan = [x["titulo"] for x in mapa["secciones"] if not x["pagina"]]
            if faltan:
                print(f"  aviso: {c['id']}: no se encontro la pagina de {len(faltan)} "
                      f"seccion(es): {faltan[:3]}", file=sys.stderr)
            (dir_mapas / f'{c["id"]}-paginas.json').write_text(
                json.dumps(mapa, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"MAPAS → {dir_mapas} (paginacion global de los {len(capitulos)} modulos)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
