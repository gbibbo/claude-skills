"""Extrae los seis textos de revisión del piloto del 17 de noviembre de 2026 desde fuentes_crudas/.

Escribe textos/<id>.txt. Cada recorte se eligió para que contenga lo que pregunta el lector del caso.
"""
import html
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent
CR = AQUI / "fuentes_crudas"
OUT = AQUI / "textos"
OUT.mkdir(exist_ok=True)
GITDOC = pathlib.Path("C:/Program Files/Git/mingw64/share/doc/git-doc")


def guarda(nombre, texto):
    texto = re.sub(r"\n{3,}", "\n\n", texto).strip() + "\n"
    (OUT / f"{nombre}.txt").write_text(texto, encoding="utf-8")
    print(nombre, len(texto.split()), "palabras")


def html_a_texto(fragmento):
    f = re.sub(r"<blockquote.*?</blockquote>", "", fragmento, flags=re.S)
    f = re.sub(r"<p class=\"(?:bloque|linkSubir|nota_pie)[^\"]*\".*?</p>", "", f, flags=re.S)
    f = re.sub(r"</(?:p|h[1-6]|li|div)>", "\n\n", f)
    f = re.sub(r"<br\s*/?>", "\n", f)
    f = html.unescape(re.sub(r"<[^>]+>", "", f))
    return "\n".join(re.sub(r"[ \t\u00a0]+", " ", l).strip() for l in f.splitlines())


# es_ley. Real Decreto Legislativo 1/2007 (España), artículos 102, 103 y 104.
b = (CR / "boe_rdl1_2007.html").read_text(encoding="utf-8")
partes = []
for a in ("a102", "a103", "a104"):
    m = re.search(r'<div class="bloque" id="' + a + r'">(.*?)<div class="bloque"', b, re.S)
    partes.append(html_a_texto(m.group(1)))
guarda("es_ley", "\n\n".join(partes))

# es_decreto. Decreto 199/007 (Uruguay), monotributo, artículos 2 a 5.
d = json.loads((CR / "impo_199-2007.json").read_bytes().decode("cp1252"))
partes = ["Decreto N° 199/007. Reglamentación de la Ley N° 18.083, relativo al Monotributo."]
for art in d["articulos"]:
    if art["nroArticulo"] in ("2", "3", "4", "5"):
        t = re.sub(r"[ \t]+", " ", art["textoArticulo"]).strip()
        t = re.sub(r"\s*\n\s*", "\n", t)
        partes.append(f"Artículo {art['nroArticulo']}. {t}")
guarda("es_decreto", "\n\n".join(partes))

# es_tecnico. Libro de Git en español, 2.4 Fundamentos de Git, Deshacer cosas.
g = (CR / "git_es_deshacer.html").read_text(encoding="utf-8")
ini = g.index('<h2 id="r_undoing">')
fin = g.index("</div>", g.rindex('<div class="sect3"')) if False else len(g)
m = re.search(r'<h2 id="r_undoing">.*?(?=<div id="nav"|<div class="nav|<footer|<div id="footer)', g[ini:], re.S)
frag = m.group(0) if m else g[ini:ini + 40000]
codigos = []


def protege(x):
    codigos.append("\n".join("    " + l for l in html.unescape(re.sub(r"<[^>]+>", "", x.group(1))).strip("\n").splitlines()))
    return f"<p>@@CODIGO{len(codigos) - 1}@@</p>"


frag = re.sub(r"<pre[^>]*>(.*?)</pre>", protege, frag, flags=re.S)
t = html_a_texto(frag)
t = re.sub(r"@@CODIGO(\d+)@@", lambda x: codigos[int(x.group(1))], t)
guarda("es_tecnico", t)

# en_legal. Creative Commons Attribution 4.0, sección 3.
c = (CR / "ccby4.txt").read_text(encoding="utf-8")
ini = c.index("Section 3 -- License Conditions.")
fin = c.index("Section 4 -- Sui Generis Database Rights.")
guarda("en_legal", c[ini:fin])

# en_admin. Federal Register 2026-13675, resumen.
fr = json.loads((CR / "fr_lista.json").read_text(encoding="utf-8"))
r = next(x for x in fr["results"] if x["document_number"] == "2026-13675")
guarda("en_admin", r["title"] + "\n\nSUMMARY: " + r["abstract"])

# en_technical. git-bisect, DESCRIPTION, Basic bisect commands y Bisect reset, en AsciiDoc.
lineas = (GITDOC / "git-bisect.adoc").read_text(encoding="utf-8").splitlines()
ini = next(i for i, l in enumerate(lineas) if l.strip() == "DESCRIPTION")
fin = next(i for i, l in enumerate(lineas) if l.strip() == "Alternate terms")
guarda("en_technical", "\n".join(lineas[ini:fin]))
