"""Extrae los seis textos de revisión del piloto del 12 de noviembre de 2026 desde fuentes_crudas/.

Escribe textos/<id>.txt. Cada recorte se eligió para que contenga lo que el lector del caso pregunta.
"""
import html
import json
import pathlib
import re
import sys
from html.parser import HTMLParser

sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent
CR = AQUI / "fuentes_crudas"
OUT = AQUI / "textos"
OUT.mkdir(exist_ok=True)


def guarda(nombre, texto):
    texto = re.sub(r"\n{3,}", "\n\n", texto).strip() + "\n"
    (OUT / f"{nombre}.txt").write_text(texto, encoding="utf-8")
    print(nombre, len(texto.split()), "palabras")


# en_legal. Apache License 2.0, sección 4 completa.
a = (CR / "apache.txt").read_text(encoding="utf-8")
ini = a.index("4. Redistribution.")
fin = a.index("5. Submission of Contributions.")
guarda("en_legal", "\n".join(l.strip() for l in a[ini:fin].splitlines()))

# en_technical. git-worktree, sección DESCRIPTION, tal cual en AsciiDoc.
w = pathlib.Path("C:/Program Files/Git/mingw64/share/doc/git-doc/git-worktree.adoc").read_text(encoding="utf-8")
ini = w.index("DESCRIPTION\n-----------")
fin = w.index("COMMANDS\n--------")
guarda("en_technical", w[ini:fin])

# en_admin. Federal Register 2026-16576, resumen.
fr = json.loads((CR / "fr_lista.json").read_text(encoding="utf-8"))
r = next(x for x in fr["results"] if x["document_number"] == "2026-16576")
guarda("en_admin", r["title"] + "\n\nSUMMARY: " + r["abstract"])

# es_decreto. Decreto 86/022 (Uruguay), teletrabajo, artículos 1, 3, 4, 5 y 9.
d = json.loads((CR / "impo_86.json").read_bytes().decode("cp1252"))
partes = [f"Decreto N° {d['nroNorma']}/022. {d['nombreNorma'].capitalize()}."]
for art in d["articulos"]:
    if art["nroArticulo"] in ("1", "3", "4", "5", "9"):
        t = re.sub(r"[ \t]+", " ", art["textoArticulo"]).strip()
        t = re.sub(r"\s*\n\s*", "\n", t)
        partes.append(f"Artículo {art['nroArticulo']}. {t}")
guarda("es_decreto", "\n\n".join(partes))

# es_ley. Ley 39/2015 (España), artículo 30, del BOE consolidado.
b = (CR / "boe_39.html").read_text(encoding="utf-8")
m = re.search(r'<div class="bloque" id="a30">(.*?)<div class="bloque"', b, re.S)
if not m:
    i = b.index("Artículo 30. Cómputo de plazos")
    m_txt = b[i:b.index("Artículo 31.", i)]
else:
    m_txt = m.group(1)
m_txt = re.sub(r"<blockquote.*?</blockquote>", "", m_txt, flags=re.S)
m_txt = re.sub(r"<p class=\"(?:nota_pie|linkSubir|bloque)[^\"]*\".*?</p>", "", m_txt, flags=re.S)
m_txt = re.sub(r"</p>", "\n\n", m_txt)
m_txt = html.unescape(re.sub(r"<[^>]+>", "", m_txt))
guarda("es_ley", "\n".join(l.strip() for l in m_txt.splitlines()))


# es_tecnico. Tutorial de Python en español, capítulo 12, secciones 12.1 y 12.2.
class Cuerpo(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.pre, self.dentro, self.salta, self.buf = [], 0, False, 0, []

    def handle_starttag(self, tag, attrs):
        at = dict(attrs)
        if tag == "section" and at.get("id") == "virtual-environments-and-packages":
            self.dentro = True
        if tag == "section" and at.get("id") in ("managing-packages-with-pip", "tut-pip"):
            self.dentro = False
        if not self.dentro:
            return
        if tag == "a" and "headerlink" in (at.get("class") or ""):
            self.salta += 1
        if tag == "pre":
            self.pre += 1
            self.out.append("\n\n")
        if tag in ("p", "h1", "h2", "h3", "li", "dt", "dd"):
            self.out.append("\n\n")
        if tag == "li":
            self.out.append("- ")
        if tag in ("h1", "h2", "h3"):
            self.out.append("## ")

    def handle_endtag(self, tag):
        if tag == "a" and self.salta:
            self.salta -= 1
        if tag == "pre" and self.pre:
            self.pre -= 1
            bloque = "".join(self.buf).strip("\n")
            self.out.append("\n".join("    " + l for l in bloque.split("\n")) + "\n\n")
            self.buf = []

    def handle_data(self, data):
        if not self.dentro or self.salta:
            return
        if self.pre:
            self.buf.append(data)
        else:
            self.out.append(re.sub(r"\s+", " ", data))


p = Cuerpo()
p.feed((CR / "venv_es.html").read_text(encoding="utf-8"))
t = "".join(p.out)
t = "\n".join(l.rstrip() for l in t.splitlines())
guarda("es_tecnico", t)
