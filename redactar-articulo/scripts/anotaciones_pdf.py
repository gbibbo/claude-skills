"""Lista las anotaciones de un PDF comentado, con el texto marcado y el texto cercano.

Uso: python -I anotaciones_pdf.py <comentado.pdf>

Para cada anotación (resaltado, subrayado, nota, cuadro de texto) imprime la página, el tipo, la
altura en la página, el autor, el comentario y el texto que cubre el resaltado. Si la anotación no
trae texto marcado (una nota suelta o un resaltado que pypdf no puede leer), imprime las líneas de
texto cercanas para ubicarla por posición. Las anotaciones salen en el orden de la página, de arriba
abajo. Requiere pypdf.
"""
import sys

from pypdf import PdfReader

sys.stdout.reconfigure(encoding="utf-8")


def fragmentos(page):
    """Fragmentos de texto de la página con su origen (x, y) en coordenadas de la página."""
    out = []

    def visitor(text, cm, tm, font_dict, font_size):
        if text.strip():
            out.append((tm[4] * cm[0] + cm[4], tm[5] * cm[3] + cm[5], text))

    page.extract_text(visitor_text=visitor)
    return out


def dentro(frags, x0, y0, x1, y1, margen=2):
    sel = [f for f in frags if x0 - margen <= f[0] <= x1 + margen and y0 - margen <= f[1] <= y1 + margen]
    return sorted(sel, key=lambda f: (-f[1], f[0]))


def cerca(frags, r, ancho):
    """Líneas a la altura de la anotación, solo de la columna donde está la anotación."""
    medio = 0.48 * ancho
    dos_columnas = sum(medio <= x <= 0.62 * ancho for x, _, _ in frags) >= 10
    if dos_columnas and r[0] >= medio:
        columna = lambda x: x >= medio
    elif dos_columnas:
        columna = lambda x: x < medio
    else:
        columna = lambda x: True
    lineas = {}
    for x, y, t in frags:
        if r[1] - 6 <= y <= r[3] + 6 and columna(x):
            lineas.setdefault(round(y), []).append(t)
    return [(y, "".join(lineas[y]).replace("\n", " ").strip()) for y in sorted(lineas, reverse=True)]


def main(path):
    reader = PdfReader(path)
    total = 0
    for pno, page in enumerate(reader.pages, start=1):
        annots = [a.get_object() for a in (page.get("/Annots") or [])]
        annots = [a for a in annots if a.get("/Subtype") not in ("/Link", "/Popup", "/Widget")]
        if not annots:
            continue
        frags = fragmentos(page)
        annots.sort(key=lambda a: -float(a.get("/Rect", [0, 0, 0, 0])[3]))
        for a in annots:
            total += 1
            r = [float(v) for v in a.get("/Rect", [0, 0, 0, 0])]
            q = [float(v) for v in a.get("/QuadPoints", [])]
            marcado = []
            for i in range(0, len(q), 8):
                xs, ys = q[i:i + 8:2], q[i + 1:i + 8:2]
                marcado.append("".join(t for _, _, t in dentro(frags, min(xs), min(ys), max(xs), max(ys))))
            marcado = " | ".join(m.replace("\n", " ").strip() for m in marcado if m.strip())
            print(f"--- #{total} p{pno} {a.get('/Subtype')} y={r[3]:.0f} x={r[0]:.0f} autor={a.get('/T')}")
            if marcado:
                print(f"    MARCADO: {marcado}")
            else:
                for y, texto in cerca(frags, r, float(page.mediabox.width)):
                    print(f"    CERCA y={y}: {texto[:120]}")
            if a.get("/Contents"):
                print(f"    COMENTARIO: {a.get('/Contents')}")
    print(f"{total} anotaciones")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
