"""Estima cuántas columnas ocupa el cuerpo de un .tex con el formato de ICASSP, sin compilar.

Uso: python -I estimar_paginas.py <articulo.tex> [--salida texto_plano.txt]

Sirve solo mientras no haya LaTeX. No reemplaza a paginas_pdf.py de la skill. Supone el área de
texto de la plantilla de ICASSP (7 x 9 pulgadas, dos columnas de 3.39 pulgadas) y calcula dos
escenarios, letra de 10 pt (54 líneas de unos 54 caracteres por columna) y de 9 pt (60 líneas de
unos 60 caracteres). Cuenta cada párrafo como ceil(caracteres / caracteres por línea) líneas, los
títulos de sección como 2.5 líneas y los de subsección como 2, el bloque de título como 12 líneas
en cada columna, y los flotantes por su altura más la leyenda. Ubica en qué columna empieza cada
sección y dónde caerían los flotantes si LaTeX los pusiera arriba de la columna en la que aparecen.
Con --salida escribe el texto plano del cuerpo, párrafo por párrafo, para la lectura de control.
"""
import argparse
import math
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

ESCENARIOS = {"10 pt": dict(cpl=54, lineas=54, pt_linea=12.0),
              "9 pt": dict(cpl=60, lineas=60, pt_linea=10.8)}


def plano(t):
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"~?\\cite\{[^}]*\}", " [1]", t)
    t = re.sub(r"\\(emph|textbf|textit|todo)\{([^}]*)\}", r"\2", t)
    t = re.sub(r"\\ref\{[^}]*\}", "1", t)
    t = t.replace("``", '"').replace("''", '"').replace("~", " ").replace("\\%", "%")
    t = t.replace("\\,", " ").replace("$", "")
    t = re.sub(r"\\label\{[^}]*\}", "", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", "", t)
    t = re.sub(r"[{}]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def bloques(tex):
    cuerpo = tex[tex.index(r"\begin{document}") + len(r"\begin{document}"):tex.index(r"\bibliographystyle")]
    cuerpo = re.sub(r"(?<!\\)%.*", "", cuerpo)
    salida = []
    patron = re.compile(r"(\\begin\{(abstract|keywords|table|figure)\}.*?\\end\{\2\})|(\\(sub)?section\{[^}]*\})", re.S)
    pos = 0
    for m in patron.finditer(cuerpo):
        previo = cuerpo[pos:m.start()]
        for par in re.split(r"\n\s*\n", previo):
            if plano(par):
                salida.append(("parrafo", plano(par)))
        if m.group(1):
            tipo = m.group(2)
            contenido = m.group(1)
            if tipo in ("table", "figure"):
                cap = re.search(r"\\caption\{(.*?)\}\s*\\label", contenido, re.S)
                salida.append((tipo, plano(cap.group(1)) if cap else ""))
            else:
                salida.append((tipo, plano(re.sub(r"\\(begin|end)\{[a-z]+\}", "", contenido))))
        else:
            nivel = "subseccion" if m.group(4) else "seccion"
            salida.append((nivel, plano(re.search(r"\{([^}]*)\}", m.group(3)).group(1))))
        pos = m.end()
    for par in re.split(r"\n\s*\n", cuerpo[pos:]):
        if plano(par) and "maketitle" not in par:
            salida.append(("parrafo", plano(par)))
    return salida


def altura(tipo, texto, esc):
    cpl = esc["cpl"]
    if tipo == "parrafo":
        return math.ceil(len(texto) / cpl)
    if tipo == "abstract":
        return 2 + math.ceil(len(texto) / cpl)
    if tipo == "keywords":
        return 1 + math.ceil((len(texto) + 20) / cpl)
    if tipo == "seccion":
        return 2.5
    if tipo == "subseccion":
        return 2.0
    if tipo == "figure":  # 1.95 pulgadas de figura, leyenda en letra un punto menor, separación
        return 1.95 * 72 / esc["pt_linea"] + math.ceil(len(texto) / (cpl * 1.1)) + 1.5
    if tipo == "table":  # 11 renglones en \small más leyenda y separación
        return 11 * 0.9 + math.ceil(len(texto) / (cpl * 1.1)) + 1.5
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tex")
    ap.add_argument("--salida")
    a = ap.parse_args()
    bl = bloques(open(a.tex, encoding="utf-8").read())
    if a.salida:
        with open(a.salida, "w", encoding="utf-8") as f:
            n = 0
            for tipo, texto in bl:
                if tipo == "parrafo":
                    n += 1
                    f.write(f"[P{n}] {texto}\n\n")
                else:
                    f.write(f"[{tipo.upper()}] {texto}\n\n")
    palabras = sum(len(t.split()) for tipo, t in bl if tipo in ("parrafo", "abstract"))
    print(f"Palabras de texto corrido (resumen y párrafos): {palabras}")
    for nombre, esc in ESCENARIOS.items():
        col, usado = 1, 12.0  # el bloque del título ocupa la parte alta de las dos columnas
        cap = esc["lineas"]
        marcas = []
        flot_pendientes = []
        for tipo, texto in bl:
            h = altura(tipo, texto, esc)
            if tipo in ("table", "figure"):
                flot_pendientes.append((tipo, h, col))
                usado += h  # ocupa lugar en la columna actual o la siguiente
                continue
            if tipo in ("seccion", "subseccion"):
                marcas.append((texto, col, round(usado)))
            usado += h
            while usado > cap:
                usado -= cap
                col += 1
                if col == 2:
                    usado += 12.0  # el título también ocupa la segunda columna
        total = (col - 1) + usado / cap
        print(f"\nEscenario {nombre}: cuerpo en {total:.2f} columnas de 8 ({total / 2:.2f} páginas)")
        for texto, c, linea in marcas:
            print(f"  {texto:28s} empieza en la columna {c} (página {math.ceil(c / 2)}), línea {linea}")
        for tipo, h, c in flot_pendientes:
            print(f"  {tipo} ({h:.0f} líneas) aparece en el .tex en la columna {c}. Con [t] LaTeX puede ponerlo arriba de esa columna, antes del párrafo que lo presenta, o arriba de la siguiente")


if __name__ == "__main__":
    main()
