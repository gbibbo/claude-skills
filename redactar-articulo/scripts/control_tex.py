"""Cuenta las palabras del resumen y los términos del glosario en el cuerpo de un .tex.

Uso: python -I control_tex.py <articulo.tex> [--terminos "base model" "fine-tuned model"]
                                             [--prohibidos "the LoRA" adapter unadapted]

El cuerpo va de \\begin{document} hasta los agradecimientos, la bibliografía o el apéndice, lo que
llegue primero. Se ignoran los comentarios de LaTeX. Cada término se busca como palabra entera, sin
distinguir mayúsculas, y si tiene varias palabras admite cualquier espacio entre ellas. Termina con
código 1 si algún término prohibido aparece en el cuerpo. El conteo de palabras del resumen es
aproximado, cuenta lo que quedaría impreso.
"""
import argparse
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

FIN_CUERPO = r"\\section\*?\{Acknowledg|\\bibliography|\\appendix|\\end\{document\}"


def sin_comentarios(tex):
    return re.sub(r"(?<!\\)%.*", "", tex)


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


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("tex")
    ap.add_argument("--terminos", nargs="*", default=[])
    ap.add_argument("--prohibidos", nargs="*", default=[])
    a = ap.parse_args()
    tex = sin_comentarios(open(a.tex, encoding="utf-8").read())
    inicio = tex.find(r"\begin{document}")
    fin = re.search(FIN_CUERPO, tex[inicio:])
    cuerpo = tex[inicio:inicio + fin.start()] if fin else tex[inicio:]
    print(f"Resumen: {palabras_resumen(tex)} palabras")
    for t in a.terminos:
        print(f"  {contar(cuerpo, t):4d}  {t}")
    hay = False
    for t in a.prohibidos:
        n = contar(cuerpo, t)
        if n:
            hay = True
            print(f"  {n:4d}  {t}  PROHIBIDO")
    if a.prohibidos and not hay:
        print("Ningún término prohibido en el cuerpo")
    sys.exit(1 if hay else 0)


if __name__ == "__main__":
    main()
