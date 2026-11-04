"""Lista las líneas cortas del PDF compilado, que ocupan un renglón entero para pocas letras.

Uso: python -I lineas_cortas.py <articulo.pdf> [--max 10] [--hasta 4] [--cuerpo 10]

Arma los renglones de cada columna con la posición del texto y lista los del cuerpo que tienen
--max caracteres o menos. Casi siempre son la última línea de un párrafo («rion.»). Reescribir el
párrafo para que esa palabra suba a la línea anterior gana un renglón. Ignora la letra más chica que
el cuerpo (figuras, tablas, notas y epígrafes), los encabezados de sección y los renglones sin
letras. Con --hasta N mira solo hasta la página N. Termina con código 1 si encuentra alguna, para
usarlo como control. Indicación de Gabriel del 3 de noviembre de 2026. Requiere pypdf.
"""
import argparse
import re
import sys
from collections import defaultdict

from pypdf import PdfReader

sys.stdout.reconfigure(encoding="utf-8")

ENCABEZADO = re.compile(r"^(\d+(\.\d+)*\.\s|[A-Z0-9 .,()\-]+$)")


def renglones(pagina):
    ancho = float(pagina.mediabox.width)
    trozos = []

    def visitar(texto, cm, tm, fuente, tam):
        if not texto.strip():
            return
        x = tm[4] * cm[0] + tm[5] * cm[2] + cm[4]
        y = tm[4] * cm[1] + tm[5] * cm[3] + cm[5]
        escala = abs(tm[3] * cm[3]) or 1.0
        trozos.append((x, y, tam * escala, texto))

    pagina.extract_text(visitor_text=visitar)
    lineas = defaultdict(list)
    for x, y, tam, texto in trozos:
        lineas[(0 if x < ancho / 2 else 1, round(y))].append((x, tam, texto))
    for (columna, y), partes in sorted(lineas.items(), key=lambda k: (k[0][0], -k[0][1])):
        partes.sort()
        texto = re.sub(r"\s+", " ", "".join(p[2] for p in partes)).strip()
        yield columna, y, max(p[1] for p in partes), texto


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pdf")
    ap.add_argument("--max", type=int, default=10, help="caracteres por renglón para avisar")
    ap.add_argument("--hasta", type=int, help="última página que se mira")
    ap.add_argument("--cuerpo", type=float, default=10.0, help="tamaño de la letra del cuerpo en pt")
    a = ap.parse_args()
    paginas = PdfReader(a.pdf).pages[: a.hasta] if a.hasta else PdfReader(a.pdf).pages
    cortas = 0
    for n, pagina in enumerate(paginas, start=1):
        for columna, y, tam, texto in renglones(pagina):
            if tam < a.cuerpo - 0.5 or len(texto) > a.max or not re.search(r"[A-Za-z]", texto):
                continue
            if ENCABEZADO.match(texto):
                continue
            cortas += 1
            lado = "izquierda" if columna == 0 else "derecha"
            print(f"página {n}, columna {lado}, altura {y}: {texto!r} ({len(texto)} caracteres)")
    print(f"{cortas} líneas de {a.max} caracteres o menos")
    sys.exit(1 if cortas else 0)


if __name__ == "__main__":
    main()
