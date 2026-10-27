"""Cuenta las palabras del resumen y los términos del glosario en el cuerpo de un .tex, y controla la prosa.

Uso: python -I control_tex.py <articulo.tex> [--terminos "base model" "fine-tuned model"]
                                             [--prohibidos "the LoRA" adapter unadapted]
                                             [--permitidos "target speaker"] [--prosa]

El cuerpo va de \\begin{document} hasta los agradecimientos, la bibliografía o el apéndice, lo que
llegue primero. Se ignoran los comentarios de LaTeX. Cada término se busca como palabra entera, sin
distinguir mayúsculas, y si tiene varias palabras admite cualquier espacio entre ellas. Las frases de
--permitidos se quitan antes de buscar los prohibidos, para el caso en que un término prohibido es
parte de un término exacto («target» en «target speaker»). Con --prosa se listan, con su línea, los
punto y coma, los dos puntos y los guiones largos del cuerpo, fuera de fórmulas, referencias, URL y
texto citado entre comillas. Termina con código 1 si aparece un término prohibido o, con --prosa,
una de esas marcas. El conteo de palabras del resumen es aproximado, cuenta lo que quedaría impreso.
"""
import argparse
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

FIN_CUERPO = r"\\section\*?\{Acknowledg|\\bibliography|\\appendix|\\end\{document\}"
NO_PROSA = [
    r"\\begin\{(equation|align|table|tabular)\*?\}.*?\\end\{\1\*?\}",
    r"\$[^$]*\$",
    r"``.*?''",
    r"\\(label|ref|eqref|cite|citep|citet|url|href|includegraphics|begin|end|cmidrule|usepackage)"
    r"\*?(\[[^]]*\]|\([^)]*\))*\{[^}]*\}",
]


def sin_comentarios(tex):
    return re.sub(r"(?<!\\)%.*", "", tex)


def blanquear(texto, patron, flags=0):
    """Reemplaza cada coincidencia por espacios del mismo largo, conservando los saltos de línea."""
    return re.sub(patron, lambda m: re.sub(r"[^\n]", " ", m.group(0)), texto, flags=flags)


def palabras_resumen(tex):
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, re.S)
    if not m:
        return None
    t = re.sub(r"~?\\cite\{[^}]*\}", "", m.group(1))
    t = re.sub(r"\$[^$]*\$", "X", t)
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^]]*\])?", " ", t)
    t = re.sub(r"[{}`']", "", t)
    return len(t.split())


def contar(cuerpo, termino):
    patron = r"\b" + r"\s+".join(re.escape(p) for p in termino.split()) + r"\b"
    return len(re.findall(patron, cuerpo, re.I))


def marcas_de_prosa(cuerpo, primera_linea):
    texto = cuerpo
    for patron in NO_PROSA:
        texto = blanquear(texto, patron, re.S)
    out = []
    for i, (limpia, original) in enumerate(zip(texto.split("\n"), cuerpo.split("\n"))):
        nombres = [n for m, n in ((";", "punto y coma"), (":", "dos puntos"), ("—", "guion largo"),
                                  ("---", "guion largo")) if m in limpia]
        for nombre in dict.fromkeys(nombres):
            out.append((primera_linea + i, nombre, original.strip()[:100]))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("tex")
    ap.add_argument("--terminos", nargs="*", default=[])
    ap.add_argument("--prohibidos", nargs="*", default=[])
    ap.add_argument("--permitidos", nargs="*", default=[])
    ap.add_argument("--prosa", action="store_true")
    a = ap.parse_args()
    tex = sin_comentarios(open(a.tex, encoding="utf-8").read())
    inicio = tex.find(r"\begin{document}")
    fin = re.search(FIN_CUERPO, tex[inicio:])
    cuerpo = tex[inicio:inicio + fin.start()] if fin else tex[inicio:]
    print(f"Resumen: {palabras_resumen(tex)} palabras")
    for t in a.terminos:
        print(f"  {contar(cuerpo, t):4d}  {t}")
    filtrado = cuerpo
    for p in a.permitidos:
        filtrado = re.sub(r"\s+".join(re.escape(w) for w in p.split()), " ", filtrado, flags=re.I)
    hay = False
    for t in a.prohibidos:
        n = contar(filtrado, t)
        if n:
            hay = True
            print(f"  {n:4d}  {t}  PROHIBIDO")
    if a.prohibidos and not hay:
        print("Ningún término prohibido en el cuerpo")
    if a.prosa:
        marcas = marcas_de_prosa(cuerpo, tex[:inicio].count("\n") + 1)
        for linea, nombre, texto in marcas:
            print(f"  línea {linea}, {nombre}: {texto}")
        print(f"Prosa: {len(marcas)} marcas" if marcas else "Prosa sin punto y coma, dos puntos ni guiones largos")
        hay = hay or bool(marcas)
    sys.exit(1 if hay else 0)


if __name__ == "__main__":
    main()
