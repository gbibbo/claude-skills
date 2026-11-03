"""Arma los archivos de los tres jueces ciegos de la prueba de las reglas (docs/PRUEBA_skill_20261103.md).

Cada juez recibe los cuerpos de los dos brazos, del resumen a la conclusión, como X e Y en un orden
al azar con su propia semilla. La clave queda en clave.json, que los jueces no ven."""
import json
import random
import re
import sys
from pathlib import Path

SP = Path(sys.argv[1])
OUT = SP / "jueces_reglas"
OUT.mkdir(exist_ok=True)

DEF = """Dos medidas, con estas definiciones.

1. Ideas repetidas. Una idea está repetida si se dice en dos o más lugares del texto, sea volver a explicarla, volver a dar la misma cifra o volver a justificar lo mismo, también dentro de un mismo párrafo. Una remisión breve a otra sección («Sec. 2», «as above») no es repetición. Que la conclusión o el resumen resuman no cuenta por sí solo, salvo que repitan cifras o explicaciones del cuerpo.

2. Enunciados que no se explican solos. Un enunciado no se explica solo si, leído en su lugar, no se entiende qué afirma o por qué es verdad sin abrir la referencia citada o sin ir a otra sección o al apéndice. La cita debe ser evidencia de que el enunciado es verdadero, no su argumento. También cuenta una inferencia («so…», «therefore…», «because…») cuya premisa no está en la oración ni antes, y un término o un objeto que se usa antes de definirse. Ejemplo de un caso que cuenta: «Speech detection in short clips is also a clean test of what such a model hears, because the label is simple and the evidence can be weakened in controlled steps, unlike frame-level voice activity detection [2, 3]». No dice en qué se diferencia de la detección cuadro a cuadro, y el lector tendría que abrir [2, 3] para saberlo."""

PROMPT = """Leé solo el archivo {path}. No abras ningún otro archivo ni busques nada más.

El archivo tiene dos textos en inglés, X e Y, que son el cuerpo de dos versiones de un mismo artículo de cuatro páginas para ICASSP, escritas desde el mismo contenido. Están en LaTeX. Leelos enteros, como un revisor exigente del área.

{defs}

Para cada texto, listá cada caso de cada medida. No inventes casos para equilibrar ni omitas casos para ser amable. Un caso dudoso va con "dudoso": true. Después decí cuál de los dos textos se lee mejor como artículo, o si empatan, en dos oraciones.

Devolvé solo este JSON, sin texto antes ni después:
{{"X": {{"repeticiones": [{{"idea": "...", "lugares": ["sección y comienzo de la oración", "..."], "dudoso": false}}], "no_autocontenidos": [{{"enunciado": "comienzo textual", "falta": "qué le falta", "dudoso": false}}]}}, "Y": {{"repeticiones": [], "no_autocontenidos": []}}, "preferido": "X" o "Y" o "empate", "por_que": "..."}}"""


def cuerpo(tex: str) -> str:
    a = tex.index(r"\begin{abstract}")
    m = re.search(r"\\section\*?\{Acknowledg|\\bibliographystyle|\\bibliography\{", tex)
    return tex[a:m.start() if m else len(tex)].strip()


textos = {arm: cuerpo((SP / f"brazo_{arm}" / "entrega" / "paper.tex").read_text(encoding="utf-8")) for arm in "AB"}
clave = {}
for k in (1, 2, 3):
    orden = ["A", "B"] if random.Random(1000 + k).random() < 0.5 else ["B", "A"]
    clave[f"juez_{k}"] = {"X": orden[0], "Y": orden[1]}
    f = OUT / f"juez_{k}.md"
    f.write_text(f"# Texto X\n\n{textos[orden[0]]}\n\n# Texto Y\n\n{textos[orden[1]]}\n", encoding="utf-8")
    (OUT / f"prompt_{k}.txt").write_text(PROMPT.format(path=f.as_posix(), defs=DEF), encoding="utf-8")
(OUT / "clave.json").write_text(json.dumps(clave, indent=1), encoding="utf-8")
print(json.dumps({k: len(v.split()) for k, v in textos.items()}), "palabras por cuerpo")
print("orden de X por juez", {k: v["X"] for k, v in clave.items()})
