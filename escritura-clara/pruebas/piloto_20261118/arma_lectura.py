"""Arma la lectura a ciegas de Gabriel del piloto 4 y controla que ningún texto delate su brazo.

    python arma_lectura.py      escribe jurado/para_gabriel.md y jurado/clave_gabriel.json

Antes comprueba que estén los ocho textos. Si el control de delatores marca algo, lo imprime y sale con 1
sin escribir nada. Si no, no imprime nada salvo el conteo de palabras.
"""
import json
import pathlib
import random
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent
J = AQUI / "jurado"
CASOS = json.loads((AQUI / "casos.json").read_text(encoding="utf-8"))
ROT = {"es": ("Caso", "Lector", "Material de partida (texto original)", "Material de partida (notas)", "Versión"),
       "en": ("Case", "Reader", "Source material (original text)", "Source material (notes)", "Version")}
DELATORES = [
    r"skill", r"escritura[- ]clara", r"escritores", r"\bbase\b", r"_piloto", r"congelada", r"\\VS\\", r"claude-skills",
    r"notas de (entrega|trabajo)", r"delivery notes", r"working notes", r"inventario", r"inventory",
    r"\bpulir\b", r"\breescribir\b", r"\badaptar\b", r"fidelidad\.py", r"lector supuesto", r"assumed reader",
    r"tropiezo", r"stumble", r"\bgrado\b", r"Gabriel", r"catálogo", r"\bSKILL\b",
]
CABECERA = """# Lectura a ciegas del piloto 4

Son cuatro casos nuevos. En cada uno hay un lector, un material de partida (un texto original o unas notas) y dos versiones, A y B. Una la escribió un agente con la skill y la otra el mismo modelo sin ella. El archivo no dice cuál es cuál, y el orden cambia de un caso a otro.

## Cómo leer cada caso

1. Leé primero quién es el lector y qué quiere. Leé las dos versiones como si fueras esa persona.
2. Después mirá el material de partida, para ver si alguna versión dice algo que el material no dice o calla algo que ese lector necesita.

## Qué valorar, en este orden

1. Si le contesta lo que vino a buscar y le alcanza para actuar.
2. Si es correcta. Un dato cambiado o inventado pesa más que cualquier problema de estilo.
3. Si se entiende en una sola lectura, sin volver atrás.
4. Si le sobra algo. Un texto no es mejor por ser más corto ni por ser más completo.
5. Cómo suena. Lo que a vos te molestaría leer cuenta.

## Qué anotar

Para cada caso, A, B o empate, y el motivo en una línea. Si ves un error, anotalo con la versión en que está.
"""


def lee(ruta):
    return ruta.read_text(encoding="utf-8").strip()


falta = [f"{b}/{c['id']}.txt" for b in ("base", "skill") for c in CASOS if not (AQUI / "escritores" / b / f"{c['id']}.txt").exists()]
if falta:
    print("faltan", falta)
    sys.exit(1)

rng = random.Random(20261181)
clave, bloques = {}, []
for c in CASOS:
    orden = ("base", "skill") if rng.random() < 0.5 else ("skill", "base")
    clave[c["id"]] = {"A": orden[0], "B": orden[1]}
    caso, lector, orig, notas, ver = ROT[c["idioma"]]
    partes = [f"## {caso} `{c['id']}`", f"**{lector}.** {c['lector']}", f"### {orig if c['modo'] == 'revisar' else notas}",
              "````text", lee(AQUI / "textos" / f"{c['id']}.txt"), "````"]
    for letra, brazo in zip("AB", orden):
        partes += [f"### {ver} {letra}", "````text", lee(AQUI / "escritores" / brazo / f"{c['id']}.txt"), "````"]
    bloques.append("\n\n".join(partes))
texto = CABECERA + "\n" + "\n\n".join(bloques) + "\n"

cuerpo = texto[len(CABECERA):]
problemas = []
for p in DELATORES:
    for m in re.finditer(p, cuerpo, flags=re.IGNORECASE):
        a, b = max(0, m.start() - 60), min(len(cuerpo), m.end() + 60)
        problemas.append(f"«{m.group(0)}» en …{cuerpo[a:b]!r}…")
if problemas:
    print("\n".join(problemas))
    sys.exit(1)

J.mkdir(exist_ok=True)
(J / "para_gabriel.md").write_text(texto, encoding="utf-8")
(J / "clave_gabriel.json").write_text(json.dumps(clave, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(texto.split()), "palabras")
