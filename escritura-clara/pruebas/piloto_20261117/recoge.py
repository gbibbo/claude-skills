"""Copia los textos, notas y notas de trabajo de cada escritor a salidas/<brazo>/ y salidas/skill/trabajo/.

Comprueba que estén los doce textos de cada brazo. Imprime solo lo que falta.
"""
import json
import pathlib
import shutil
import sys

sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent
ids = [c["id"] for c in json.loads((AQUI / "casos.json").read_text(encoding="utf-8"))]
falta = []
for brazo in ("base", "skill"):
    (AQUI / "salidas" / brazo / "trabajo").mkdir(parents=True, exist_ok=True)
    for d in sorted((AQUI / "escritores").glob(brazo + "_*")):
        for f in d.glob("*.txt"):
            destino = AQUI / "salidas" / brazo / ("trabajo" if f.name.endswith(".trabajo.txt") else "") / f.name
            shutil.copy2(f, destino)
    for i in ids:
        if not (AQUI / "salidas" / brazo / f"{i}.txt").exists():
            falta.append(f"{brazo}/{i}.txt")
if falta:
    print("faltan", falta)
    sys.exit(1)
