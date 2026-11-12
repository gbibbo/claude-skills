"""Baja las fuentes del catálogo y las pasa a texto con localizador.

Uso:
    python -I bajar_fuentes.py [DESTINO]

DESTINO es `_fuentes` en la raíz del repo si no se indica. Deja los originales
en DESTINO/orig y un texto por fuente en DESTINO/txt, donde cada tramo empieza
con un marcador «=== fuente · localizador ===». Esos marcadores son los que usa
referencias/citas.jsonl, y scripts/verificar_citas.py busca cada cita en su
tramo.

Las fuentes no se guardan en el repo. Varias tienen derechos reservados y se
pueden volver a bajar. Lo que ya está en DESTINO/orig no se baja de nuevo.

Necesita pypdf para los PDF y git para las guías federales de Estados Unidos.
Espera un segundo entre pedidos al mismo sitio.
"""
import html.parser
import pathlib
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")

PDFS = {
    "rae": "https://www.asale.org/sites/default/files/2025-10/Gu%C3%ADa%20panhisp%C3%A1nica%20de%20lenguaje%20claro%20y%20accesible.pdf",
    "sec": "https://www.sec.gov/pdf/handbook.pdf",
    "ec_es": "https://op.europa.eu/o/opportal-service/download-handler?identifier=bb87884e-4cb6-4985-b796-70784ee181ce&format=pdf&language=es&productionSystem=cellar&part=",

}
AGESIC = "https://www.gub.uy/ayuda/comunicacion/publicaciones/guia-lenguaje-claro/"
AGESIC_CAPITULOS = ["presentacion", "introduccion-lenguaje-claro", "comprender-personas-usuarias",
                    "leen-buscan-personas-entorno", "pautas-para-redaccion-clara", "ortografia-gramatica",
                    "evaluar-mejorar-contenidos"]
GOVUK = "https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/"
GOVUK_PAGINAS = ["clear-language", "clear-structure", "clear-titles", "meet-user-needs", "right-tone",
                 "summaries", "add-links"]
FEDERAL_REPO = "https://github.com/GSA/plainlanguage.gov.git"
SALTAR = ("script", "style", "nav", "header", "footer", "noscript", "svg", "form")


class Pagina(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.out, self.salta = [], [], 0

    def handle_starttag(self, t, a):
        a = dict(a)
        if t in SALTAR:
            self.salta += 1
        if t == "a" and a.get("href"):
            self.links.append(a["href"])
        if t in ("h1", "h2", "h3", "h4"):
            self.out.append("\n\n" + "#" * int(t[1]) + " ")
        if t in ("p", "div", "section", "tr", "br", "ul", "ol", "table"):
            self.out.append("\n")
        if t == "li":
            self.out.append("\n- ")
        if t in ("td", "th"):
            self.out.append(" | ")

    def handle_endtag(self, t):
        if t in SALTAR:
            self.salta = max(0, self.salta - 1)
        if t in ("h1", "h2", "h3", "h4", "p", "li"):
            self.out.append("\n")

    def handle_data(self, d):
        if not self.salta:
            self.out.append(d)


def lee_html(ruta):
    p = Pagina()
    p.feed(pathlib.Path(ruta).read_text(encoding="utf-8", errors="replace"))
    t = "".join(p.out)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n\s*\n+", "\n\n", t)
    return t.strip(), p.links


def baja(url, destino):
    destino = pathlib.Path(destino)
    if destino.exists() and destino.stat().st_size > 0:
        return
    destino.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=120) as r:
        datos = r.read()
    if not datos:
        raise RuntimeError(f"{url} devolvió un archivo vacío")
    destino.write_bytes(datos)
    time.sleep(1)


def pdf_a_texto(ruta, fuente):
    from pypdf import PdfReader
    partes = []
    for i, pag in enumerate(PdfReader(ruta).pages, 1):
        t = pag.extract_text() or ""
        t = re.sub(r"35848_\S+\.indd.*", "", t).replace("­", "")
        t = re.sub(r"[ \t]+\n", "\n", t).strip()
        partes.append(f"\n\n=== {fuente} · pdf-pág {i} ===\n{t}")
    return "".join(partes)


def agesic(orig):
    paginas = []
    for c in AGESIC_CAPITULOS:
        f = orig / f"agesic_{c}.html"
        baja(AGESIC + "guia-lenguaje-claro/" + c, f)
        paginas.append((c, f))
    sub = set()
    for _, f in paginas:
        for h in lee_html(f)[1]:
            m = re.match(r"/ayuda/comunicacion/publicaciones/guia-lenguaje-claro/([^?#]+)$", h.strip())
            if m and not m.group(1).startswith("guia-lenguaje-claro"):
                sub.add(m.group(1))
    for s in sorted(sub):
        baja(AGESIC + s, orig / "agesic_sub" / (s.replace("/", "__") + ".html"))

    def cuerpo(f):
        t = lee_html(f)[0]
        m = re.search(r"LinkedIn\s*\n(.*?)\n###\s*Etiquetas", t, re.S)
        return re.sub(r"\n\s*-\s*\n", "\n", m.group(1) if m else t).strip()

    partes = []
    for c, f in paginas:
        partes.append(f"\n\n=== agesic · sección {c} ===\n" + cuerpo(f))
        for s in sorted((orig / "agesic_sub").glob("*.html")):
            if s.name.split("__")[0].startswith(c):
                partes.append(f"\n\n=== agesic · sección {s.stem.replace('__', '/')} ===\n" + cuerpo(s))
    return "".join(partes)


def govuk(orig):
    partes = []
    for p in GOVUK_PAGINAS:
        f = orig / f"govuk_{p}.html"
        baja(GOVUK + p + "/", f)
        partes.append(f"\n\n=== govuk · sección {p} ===\n" + lee_html(f)[0])
    return "".join(partes)


def federal(orig):
    repo = orig / "federal_repo"
    if not (repo / "_pages" / "guidelines").is_dir():
        subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse", FEDERAL_REPO, str(repo)], check=True)
        subprocess.run(["git", "-C", str(repo), "sparse-checkout", "set", "_pages/guidelines"], check=True)
    base = repo / "_pages" / "guidelines"
    partes = []
    for f in sorted(base.rglob("*.md"), key=lambda p: p.relative_to(base).as_posix()):
        partes.append(f"\n\n=== federal · archivo {f.relative_to(base).as_posix()} ===\n" + f.read_text(encoding="utf-8", errors="replace"))
    return "".join(partes)


def main(argv):
    destino = pathlib.Path(argv[0]) if argv else pathlib.Path(__file__).resolve().parent.parent.parent / "_fuentes"
    orig, txt = destino / "orig", destino / "txt"
    orig.mkdir(parents=True, exist_ok=True)
    txt.mkdir(parents=True, exist_ok=True)
    for fuente, url in PDFS.items():
        f = orig / f"{fuente}.pdf"
        baja(url, f)
        (txt / f"{fuente}.txt").write_text(pdf_a_texto(f, fuente), encoding="utf-8")
    (txt / "agesic.txt").write_text(agesic(orig), encoding="utf-8")
    (txt / "govuk.txt").write_text(govuk(orig), encoding="utf-8")
    (txt / "federal.txt").write_text(federal(orig), encoding="utf-8")
    for f in sorted(txt.glob("*.txt")):
        t = f.read_text(encoding="utf-8")
        print(f"{f.name}  {len(t)} caracteres, {t.count('=== ')} tramos")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
