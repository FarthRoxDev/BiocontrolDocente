#!/usr/bin/env python3
"""
Corrige las páginas citadas EN PROSA («página 40», «páginas 38 y 40»,
«Libro pág. 12», «páginas 34–57») cuando un módulo cambia de largo.

realinear_paginas.py arregla las marcas <!-- pagina: N --> y los `pagina:`
de las diapositivas, porque esos van atados a una sección. Pero el guion
docente, los ejercicios y las notas del expositor citan páginas sueltas en
el texto, y esas nadie las mueve. Restar o sumar un número fijo no sirve:
cuando un docente manda figuras nuevas, su módulo se estira de forma
desigual (una sección crece dos páginas, la siguiente ninguna).

Por eso se compara por CONTENIDO: se guarda una copia del libro completo
ANTES del cambio, se reconstruye, y para cada página vieja se busca en el
libro nuevo la página donde quedó la mayor parte de su texto.

    cp salidas/libro-completo/libro-productor.pdf /tmp/antes.pdf   # antes de tocar nada
    ... cambios en el contenido ...
    python3 build/scripts/construir_libro_completo.py
    python3 build/scripts/remapear_paginas.py --antes /tmp/antes.pdf            # informa
    python3 build/scripts/remapear_paginas.py --antes /tmp/antes.pdf --escribir # corrige
    python3 build/scripts/realinear_paginas.py --capitulo capNN                 # afina, cada módulo
    python3 build/scripts/construir_libro_completo.py                           # reimprime

Conviene guardar también los mapas de antes (salidas/libro-completo/mapas/)
y pasarlos con --mapas-antes: así una cita a la página donde arranca una
sección sigue a la sección.

Requiere `pdftotext` (poppler). Toca 02-libro.md, 03-ejercicios.md,
04-docente.md y 05-diapositivas.md de todos los módulos. Se corre UNA vez
por cambio: correrlo dos veces con el mismo --antes movería todo de nuevo.
"""
import argparse, collections, re, shutil, subprocess, sys, unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
NUEVO = RAIZ / "salidas" / "libro-completo" / "libro-productor.pdf"
ARCHIVOS = ("02-libro.md", "03-ejercicios.md", "04-docente.md", "05-diapositivas.md")


def normalizar(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


def paginas_texto(pdf):
    if not shutil.which("pdftotext"):
        sys.exit("Falta pdftotext (paquete poppler-utils).")
    crudo = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True,
                           text=True, check=True).stdout
    return crudo.split("\f")[:-1] if crudo.endswith("\f") else crudo.split("\f")


def lineas_utiles(texto):
    out = []
    for l in texto.splitlines():
        n = normalizar(l)
        # fuera encabezados, folios y renglones cortos que se repiten en todo el libro
        if len(n) < 28 or n.startswith("biotecnologia agricola aplicada"):
            continue
        out.append(n)
    return out


def anclas_por_seccion(mapas_antes):
    """Página vieja → página nueva de la PRIMERA sección que empezaba en ella.

    Una cita a la página donde arranca una sección casi siempre quiere decir
    «la sección»: si la sección se corrió, la cita va con ella aunque la mayor
    parte del texto de esa página haya caído en otra."""
    import json
    anclas = {}
    nuevos = RAIZ / "salidas" / "libro-completo" / "mapas"
    for f in sorted(Path(mapas_antes).glob("cap*-paginas.json")):
        viejo = json.loads(f.read_text(encoding="utf-8"))
        g = nuevos / f.name
        if not g.exists():
            continue
        nuevo = json.loads(g.read_text(encoding="utf-8"))
        pag_nueva = {s["slug"]: s["pagina"] for s in nuevo.get("secciones", [])}
        for clave in ("apertura", "ejercicios", "clave"):
            pv, pn = viejo.get("paginas", {}).get(clave), nuevo.get("paginas", {}).get(clave)
            if pv and pn:
                anclas.setdefault(pv, pn)
        for s in viejo.get("secciones", []):
            if s["slug"] in pag_nueva:
                anclas.setdefault(s["pagina"], pag_nueva[s["slug"]])
    return anclas


def construir_mapa(antes, despues):
    indice = collections.defaultdict(set)
    for q, txt in enumerate(despues, 1):
        for l in lineas_utiles(txt):
            indice[l].add(q)
    mapa = {}
    for p, txt in enumerate(antes, 1):
        votos = collections.Counter()
        for l in lineas_utiles(txt):
            hits = indice.get(l)
            if hits and len(hits) <= 2:          # renglones únicos o casi
                for q in hits:
                    votos[q] += 1
        if votos:
            # la página con más renglones; empate → la primera
            mejor = max(votos.items(), key=lambda kv: (kv[1], -kv[0]))[0]
            mapa[p] = mejor
    return mapa


# «página 40», «páginas 38 y 40», «págs. 34–57», «pág. 12», «páginas 36, 39 y 49»
PATRON = re.compile(
    r"(?P<pre>\b[Pp]ág(?:ina)?s?\.?\s+)"
    r"(?P<lista>\d{1,3}(?:\s*(?:[–-]|,|\by\b|\ba\b)\s*\d{1,3})*)")
NUM = re.compile(r"\d{1,3}")


def remapear_texto(texto, mapa, cambios, ruta):
    def sub_lista(m):
        lista = m.group("lista")
        nueva = NUM.sub(lambda n: str(mapa.get(int(n.group()), int(n.group()))), lista)
        if nueva != lista:
            cambios.append((ruta, m.group(0), m.group("pre") + nueva))
        return m.group("pre") + nueva

    salida = []
    for linea in texto.splitlines(keepends=True):
        # Las marcas <!-- pagina: N --> y los `pagina:` también se pasan por el
        # mapa: realinear_paginas.py después afina las que van atadas a una
        # sección, pero las que no tienen sección (la portada del mazo) solo
        # se corrigen acá. Por eso este script va ANTES de realinear.
        m = re.match(r"(\s*(?:<!--\s*)?pagina:\s*)(\d{1,3})", linea)
        if m:
            n = int(m.group(2)); q = mapa.get(n, n)
            if q != n:
                cambios.append((ruta, m.group(0), m.group(1) + str(q)))
                linea = m.group(1) + str(q) + linea[m.end():]
            salida.append(linea)
            continue
        salida.append(PATRON.sub(sub_lista, linea))
    return "".join(salida)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--antes", required=True, help="PDF del libro completo antes del cambio")
    ap.add_argument("--despues", default=str(NUEVO))
    ap.add_argument("--mapas-antes", help="carpeta con los capNN-paginas.json de antes del cambio "
                    "(recomendado: las citas a una sección siguen a la sección)")
    ap.add_argument("--escribir", action="store_true")
    a = ap.parse_args()

    antes, despues = paginas_texto(a.antes), paginas_texto(a.despues)
    mapa = construir_mapa(antes, despues)
    if a.mapas_antes:
        for p, q in anclas_por_seccion(a.mapas_antes).items():
            if mapa.get(p) != q:
                print(f"  la página {p} abría una sección: va a {q} (por texto iba a {mapa.get(p)})")
            mapa[p] = q
    movidas = {p: q for p, q in mapa.items() if p != q}
    sin_mapa = [p for p in range(1, len(antes) + 1) if p not in mapa]
    print(f"Libro antes: {len(antes)} págs · después: {len(despues)} págs · "
          f"{len(movidas)} páginas cambian de número")
    if sin_mapa:
        print("  sin correspondencia (quedan igual):", sin_mapa)
    # avisar si el mapa no es monótono: señal de que algo se reordenó
    previo = 0
    for p in sorted(mapa):
        if mapa[p] < previo:
            print(f"  ojo: la página {p} cae en {mapa[p]}, antes que la anterior ({previo})")
        previo = max(previo, mapa[p])

    cambios = []
    for ruta in sorted((RAIZ / "contenido" / "capitulos").glob("cap*/")):
        for nombre in ARCHIVOS:
            f = ruta / nombre
            if not f.exists():
                continue
            viejo = f.read_text(encoding="utf-8")
            nuevo = remapear_texto(viejo, mapa, cambios, f.relative_to(RAIZ))
            if a.escribir and nuevo != viejo:
                f.write_text(nuevo, encoding="utf-8")
    por_archivo = collections.Counter(str(c[0]) for c in cambios)
    for f, n in sorted(por_archivo.items()):
        print(f"  {f}: {n} citas")
    print(f"Total: {len(cambios)} citas {'corregidas' if a.escribir else 'por corregir (use --escribir)'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
