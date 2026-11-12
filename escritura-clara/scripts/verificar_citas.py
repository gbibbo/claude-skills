"""Controla que cada regla del catálogo tenga una cita que existe en su fuente.

Uso:
    python -I verificar_citas.py                      controla el catálogo de la skill
    python -I verificar_citas.py --fuentes DIR        con los textos de las fuentes en DIR
    python -I verificar_citas.py --extraccion A.jsonl [B.jsonl ...] --fuentes DIR
                                                      controla archivos de extracción

El catálogo son los archivos referencias/reglas_*.md. Cada regla empieza con un
encabezado «### X-00 · título». Sus citas están en referencias/citas.jsonl, un
objeto por línea con las claves regla, fuente, loc y cita.

Controla tres cosas.
1. Toda regla del catálogo tiene al menos una cita, y toda cita apunta a una
   regla que existe.
2. Toda fuente citada figura en referencias/fuentes.md.
3. Si están los textos de las fuentes (los arma scripts/bajar_fuentes.py), cada
   cita aparece palabra por palabra en el tramo que indica su localizador. La
   comparación ignora mayúsculas, espacios, saltos de línea y el tipo de
   comillas, y nada más.

Sin los textos de las fuentes hace solo los controles 1 y 2 y lo dice. Sale
con 1 si algo falla. Solo usa la biblioteca estándar.
"""
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
SKILL = pathlib.Path(__file__).resolve().parent.parent
MARCA = re.compile(r"^=== (\S+) · (.+?) ===$", re.M)


def norma(s):
    s = s.replace("­", "").lower()
    s = re.sub(r"[‘’´`]", "'", s)
    s = re.sub(r"[“”«»]", '"', s)
    s = re.sub(r"[‐‑‒–—]", "-", s)
    return re.sub(r"\s+", "", s)


def carga_fuentes(carpeta):
    """Devuelve {fuente: {loc: texto normalizado}}."""
    fuentes = {}
    for f in sorted(pathlib.Path(carpeta).glob("*.txt")):
        t = f.read_text(encoding="utf-8")
        partes = MARCA.split(t)
        for i in range(1, len(partes) - 2, 3):
            fuente, loc, cuerpo = partes[i], partes[i + 1], partes[i + 2]
            fuentes.setdefault(fuente, {})[loc] = norma(cuerpo)
    return fuentes


def busca(fuentes, fuente, loc, cita):
    """'' si está donde dice, el localizador real si está en otro tramo, None si no está."""
    tramos = fuentes.get(fuente)
    if tramos is None:
        return None
    c = norma(cita)
    if c and c in tramos.get(loc, ""):
        return ""
    for otro, cuerpo in tramos.items():
        if c and c in cuerpo:
            return otro
    return None


def lee_jsonl(ruta):
    filas = []
    for n, linea in enumerate(pathlib.Path(ruta).read_text(encoding="utf-8").splitlines(), 1):
        if linea.strip():
            try:
                filas.append(json.loads(linea))
            except json.JSONDecodeError as e:
                print(f"{ruta}:{n} no es JSON válido ({e})")
                filas.append(None)
    return filas


def controla_citas(filas, fuentes, etiqueta):
    mal = 0
    for i, fila in enumerate(filas, 1):
        if fila is None:
            mal += 1
            continue
        quien = fila.get("regla", f"entrada {i}")
        palabras = len(fila.get("cita", "").split())
        if palabras < 5:
            print(f"{etiqueta} {quien}  la cita tiene {palabras} palabras, menos de 5")
            mal += 1
            continue
        r = busca(fuentes, fila.get("fuente"), fila.get("loc"), fila["cita"])
        if r is None:
            print(f"{etiqueta} {quien}  la cita no está en {fila.get('fuente')}  «{fila['cita'][:70]}»")
            mal += 1
        elif r:
            print(f"{etiqueta} {quien}  la cita está en «{r}» y no en «{fila.get('loc')}»")
            mal += 1
    return mal


def main(argv):
    carpeta = None
    if "--fuentes" in argv:
        carpeta = argv[argv.index("--fuentes") + 1]
    elif (SKILL.parent / "_fuentes" / "txt").is_dir():
        carpeta = SKILL.parent / "_fuentes" / "txt"
    fuentes = carga_fuentes(carpeta) if carpeta else {}

    if "--extraccion" in argv:
        i = argv.index("--extraccion") + 1
        archivos = [a for a in argv[i:] if not a.startswith("--") and a != str(carpeta)]
        if not fuentes:
            print("Para controlar una extracción hacen falta los textos de las fuentes (--fuentes DIR).")
            return 1
        mal = 0
        for a in archivos:
            filas = lee_jsonl(a)
            m = controla_citas(filas, fuentes, pathlib.Path(a).name)
            print(f"{pathlib.Path(a).name}  {len(filas)} entradas, {m} con problemas")
            mal += m
        return 1 if mal else 0

    ref = SKILL / "referencias"
    reglas = {}
    for f in sorted(ref.glob("reglas_*.md")):
        for m in re.finditer(r"^### ([A-Z]{1,3}-\d{2}) · ", f.read_text(encoding="utf-8"), re.M):
            if m.group(1) in reglas:
                print(f"La regla {m.group(1)} está dos veces ({reglas[m.group(1)]} y {f.name})")
            reglas[m.group(1)] = f.name
    citas = lee_jsonl(ref / "citas.jsonl")
    mal = sum(1 for c in citas if c is None)
    citas = [c for c in citas if c]
    con_cita = {c["regla"] for c in citas}
    for r in sorted(set(reglas) - con_cita):
        print(f"La regla {r} ({reglas[r]}) no tiene ninguna cita")
        mal += 1
    for r in sorted(con_cita - set(reglas)):
        print(f"citas.jsonl cita la regla {r}, que no está en el catálogo")
        mal += 1
    inventario = (ref / "fuentes.md").read_text(encoding="utf-8")
    for fte in sorted({c["fuente"] for c in citas}):
        if f"`{fte}`" not in inventario:
            print(f"La fuente {fte} no figura en referencias/fuentes.md")
            mal += 1
    if fuentes:
        mal += controla_citas(citas, fuentes, "citas.jsonl")
    else:
        print("No están los textos de las fuentes. Se controló que cada regla tenga cita, no que la cita exista. Para el control completo, scripts/bajar_fuentes.py.")
    if mal:
        print(f"{mal} problemas en {len(reglas)} reglas y {len(citas)} citas")
    return 1 if mal else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
