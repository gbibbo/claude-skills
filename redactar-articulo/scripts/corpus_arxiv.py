"""Arma desde arXiv un corpus de artículos publicados en un lugar, para aprender su género y para el jurado.

Uso
  python -I corpus_arxiv.py buscar --lugar ICASSP --consulta "voice activity detection" \
      --consulta "sound event detection" --desde 2018 --excluir-autor Bibb --salida candidatos.json
  python -I corpus_arxiv.py bajar --candidatos candidatos.json --ids 1911.01255 2104.01778 --salida corpus

`buscar` consulta la API de arXiv y se queda con los artículos cuyo comentario nombra el lugar. Marca como
dudosos los que dicen «submitted» o «under review», porque pueden no haber sido aceptados. `bajar` toma el
resumen de la API y la introducción de la versión HTML de arXiv, párrafo por párrafo, y deja cada artículo en
<salida>/<id>.json. El HTML bajado queda en <salida>/_html y es dato, no se ejecuta. Solo usa la biblioteca
estándar.
"""
import argparse
import html
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

API = "https://export.arxiv.org/api/query"
NS = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
AGENTE = "redactar-articulo corpus_arxiv (uso académico)"
DUDOSO = re.compile(r"submit|submission|under review|in review|preprint|arxiv only", re.I)
ACEPTADO = re.compile(r"accepted|to appear|appear(s|ed)? in|published|camera[- ]ready|presented|proceedings", re.I)


def bajar_url(url, intentos=4, pausa=3.0):
    for i in range(intentos):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": AGENTE})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, b""
            time.sleep(pausa * (i + 1))
        except Exception:
            time.sleep(pausa * (i + 1))
    return 0, b""


def limpiar(s):
    return re.sub(r"\s+", " ", s).strip()


def buscar(args):
    vistos = {}
    for consulta in args.consulta:
        q = f'co:{args.lugar} AND (abs:"{consulta}" OR ti:"{consulta}")'
        url = API + "?" + urllib.parse.urlencode(
            {"search_query": q, "start": 0, "max_results": args.max, "sortBy": "relevance"})
        estado, cuerpo = bajar_url(url)
        time.sleep(3)
        if estado != 200:
            print(f"falló la consulta «{consulta}» ({estado})", file=sys.stderr)
            continue
        raiz = ET.fromstring(cuerpo)
        n = 0
        for e in raiz.findall("a:entry", NS):
            id_ = e.find("a:id", NS).text.rsplit("/abs/", 1)[1]
            base = re.sub(r"v\d+$", "", id_)
            autores = [a.find("a:name", NS).text for a in e.findall("a:author", NS)]
            if any(x.lower() in a.lower() for x in args.excluir_autor for a in autores):
                continue
            com = e.find("x:comment", NS)
            com = limpiar(com.text) if com is not None and com.text else ""
            if args.lugar.lower() not in com.lower():
                continue
            anio = int(e.find("a:published", NS).text[:4])
            if anio < args.desde:
                continue
            dudoso = bool(DUDOSO.search(com)) and not ACEPTADO.search(com)
            cats = [c.get("term") for c in e.findall("a:category", NS)]
            reg = vistos.setdefault(base, {
                "id": base, "titulo": limpiar(e.find("a:title", NS).text), "autores": autores,
                "comentario": com, "anio": anio, "aceptado": "dudoso" if dudoso else "sí", "categorias": cats,
                "resumen": limpiar(e.find("a:summary", NS).text), "consultas": []})
            reg["consultas"].append(consulta)
            n += 1
        print(f"«{consulta}»: {n} artículos de {args.lugar}")
    Path(args.salida).write_text(json.dumps(list(vistos.values()), ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(vistos)} candidatos en {args.salida}")


class Parrafos(HTMLParser):
    """Texto de los párrafos de un trozo de HTML de LaTeXML, sin notas, figuras ni títulos."""

    SALTAR_CLASES = ("ltx_note", "ltx_figure", "ltx_table", "ltx_float", "ltx_title", "ltx_bibliography")
    SALTAR_TAGS = {"figure", "table", "h1", "h2", "h3", "h4", "script", "style", "button"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parrafos, self.actual, self.pila, self.saltar, self.en_item = [], [], [], 0, 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        clase = a.get("class", "") or ""
        salta = tag in self.SALTAR_TAGS or any(c in clase for c in self.SALTAR_CLASES)
        self.pila.append((tag, salta))
        if salta:
            self.saltar += 1
            return
        if self.saltar:
            return
        if tag == "math":
            self.actual.append(" " + alt_a_texto(a.get("alttext", "")) + " ")
            self.saltar += 1
            self.pila[-1] = (tag, True)
            return
        if tag == "li":
            self.en_item += 1
        if tag == "p" and "ltx_p" in clase:
            self.cerrar()
            if self.en_item:
                self.actual.append("• ")

    def handle_endtag(self, tag):
        while self.pila:
            t, salta = self.pila.pop()
            if salta:
                self.saltar -= 1
            if t == "li" and not salta and not self.saltar:
                self.en_item -= 1
            if t == tag:
                break
        if tag == "p" and not self.saltar:
            self.cerrar()

    def handle_data(self, data):
        if not self.saltar:
            self.actual.append(data)

    def cerrar(self):
        txt = limpiar("".join(self.actual))
        if len(txt) > 1 and txt != "•":
            self.parrafos.append(txt)
        self.actual = []


SIMBOLOS = {r"\leq": "≤", r"\le": "≤", r"\geq": "≥", r"\ge": "≥", r"\times": "×", r"\approx": "≈",
            r"\pm": "±", r"\sim": "~", r"\%": "%", r"\cdot": "·", r"\infty": "∞", r"\rightarrow": "→",
            r"\to": "→", r"\mu": "μ", r"\alpha": "α", r"\beta": "β", r"\lambda": "λ", r"\theta": "θ",
            r"\sigma": "σ", r"\tau": "τ", r"\gamma": "γ", r"\delta": "δ", r"\epsilon": "ε", r"\ldots": "…",
            r"\dots": "…", r"\neq": "≠", r"\in": "∈", r"\,": " ", r"\;": " ", r"\!": "", r"~": " "}


def alt_a_texto(s):
    """Convierte la notación LaTeX simple de una fórmula en texto legible."""
    s = html.unescape(s)
    for k in sorted(SIMBOLOS, key=len, reverse=True):
        s = s.replace(k, SIMBOLOS[k])
    s = re.sub(r"\\(?:mathrm|text|textrm|mathit|mathbf|operatorname|mbox|textit|textbf|emph)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{", "").replace("}", "").replace("$", "")
    return limpiar(s)


def seccion_intro(doc):
    """El HTML de la sección cuyo título dice Introduction, hasta la sección siguiente."""
    for m in re.finditer(r'<section[^>]*class="ltx_section"[^>]*>', doc):
        resto = doc[m.end():]
        titulo = re.search(r"<h2[^>]*>(.*?)</h2>", resto, re.S)
        if not titulo or "introduc" not in re.sub(r"<[^>]+>", "", titulo.group(1)).lower():
            continue
        fin = re.search(r'<section[^>]*class="ltx_section"|<section[^>]*class="ltx_bibliography"|</article>', resto)
        return resto[: fin.start() if fin else len(resto)]
    return None


def bajar(args):
    cands = {c["id"]: c for c in json.loads(Path(args.candidatos).read_text(encoding="utf-8"))}
    ids = list(cands) if args.todos else args.ids
    salida = Path(args.salida)
    crudo = salida / "_html"
    crudo.mkdir(parents=True, exist_ok=True)
    for id_ in ids:
        c = cands.get(id_)
        if c is None:
            print(f"{id_}: no está en los candidatos", file=sys.stderr)
            continue
        intro, fuente = None, None
        for url in (f"https://arxiv.org/html/{id_}", f"https://ar5iv.labs.arxiv.org/html/{id_}"):
            estado, cuerpo = bajar_url(url)
            time.sleep(1.5)
            if estado != 200 or not cuerpo:
                continue
            doc = cuerpo.decode("utf-8", "replace")
            (crudo / f"{id_.replace('/', '_')}.html").write_text(doc, encoding="utf-8")
            trozo = seccion_intro(doc)
            if trozo:
                p = Parrafos()
                p.feed(trozo)
                p.cerrar()
                if p.parrafos:
                    intro, fuente = p.parrafos, url
                    break
        if not intro:
            print(f"{id_}: sin introducción legible en HTML")
            continue
        reg = dict(c)
        reg["resumen"] = alt_en_resumen(c["resumen"])
        reg["introduccion"] = intro
        reg["fuente_intro"] = fuente
        (salida / f"{id_.replace('/', '_')}.json").write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{id_}: {len(reg['resumen'].split())} palabras de resumen, {len(intro)} párrafos de introducción")


def alt_en_resumen(s):
    return limpiar(re.sub(r"\$([^$]*)\$", lambda m: alt_a_texto(m.group(1)), s))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("buscar")
    b.add_argument("--lugar", required=True)
    b.add_argument("--consulta", action="append", required=True)
    b.add_argument("--desde", type=int, default=2015)
    b.add_argument("--max", type=int, default=60)
    b.add_argument("--excluir-autor", action="append", default=[])
    b.add_argument("--salida", required=True)
    d = sub.add_parser("bajar")
    d.add_argument("--candidatos", required=True)
    d.add_argument("--ids", nargs="*", default=[])
    d.add_argument("--todos", action="store_true")
    d.add_argument("--salida", required=True)
    args = ap.parse_args()
    {"buscar": buscar, "bajar": bajar}[args.cmd](args)


if __name__ == "__main__":
    main()
