"""Dice en qué página del PDF compilado empieza cada sección, para controlar el límite de páginas.

Uso: python -I paginas_pdf.py <articulo.pdf> "Acknowledg" "References" [--hasta 4]

Para cada marca imprime la primera página donde aparece, sin distinguir mayúsculas, y el total de
páginas. Con --hasta N termina con código 1 si alguna marca cae después de la página N, que sirve
para controlar que el cuerpo y los agradecimientos terminen en la página que pide el congreso.
Requiere pypdf.
"""
import argparse
import re
import sys

from pypdf import PdfReader

sys.stdout.reconfigure(encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pdf")
    ap.add_argument("marcas", nargs="+")
    ap.add_argument("--hasta", type=int)
    a = ap.parse_args()
    paginas = [re.sub(r"\s+", " ", p.extract_text() or "").lower() for p in PdfReader(a.pdf).pages]
    print(f"{len(paginas)} páginas")
    fuera = False
    for m in a.marcas:
        donde = next((i for i, t in enumerate(paginas, start=1) if m.lower() in t), None)
        aviso = ""
        if a.hasta and (donde is None or donde > a.hasta):
            aviso, fuera = f"  FUERA DEL LÍMITE de {a.hasta}", True
        print(f"{m}: página {donde if donde else 'no encontrada'}{aviso}")
    sys.exit(1 if fuera else 0)


if __name__ == "__main__":
    main()
