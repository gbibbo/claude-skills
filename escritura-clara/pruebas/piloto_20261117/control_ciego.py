"""Controla que ningún archivo del jurado delate el brazo, y copia cada archivo de juez a una carpeta sin la clave.

    python control_ciego.py

Busca rutas, el nombre de la skill y vocabulario del procedimiento en jurado/*.md. Si encuentra algo,
lo imprime con su contexto y sale con 1. Si no, copia los archivos a ../ciego_20261117/ y no imprime nada.
"""
import pathlib
import re
import shutil
import sys

sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent
J = AQUI / "jurado"
DESTINO = AQUI.parent / "ciego_20261117"
# 2026-11-17. «cuarto grado de consanguinidad» viene del original de es_decreto y no delata a ningún brazo. Se excluye.
DELATORES = [
    r"skill", r"escritura[- ]clara", r"salidas", r"escritores", r"\bbase\b", r"_piloto", r"congelada", r"\\VS\\", r"claude-skills",
    r"notas de (entrega|trabajo)", r"delivery notes", r"working notes", r"inventario", r"inventory",
    r"\bpulir\b", r"\breescribir\b", r"\badaptar\b", r"fidelidad\.py", r"lector supuesto", r"assumed reader",
    r"tropiezo", r"stumble", r"\bgrado\b(?! de consanguinidad)", r"Gabriel", r"catálogo", r"\bSKILL\b",
]


def main():
    problemas = []
    for f in sorted(J.glob("*.md")):
        t = f.read_text(encoding="utf-8")
        for p in DELATORES:
            for m in re.finditer(p, t, flags=re.IGNORECASE):
                a, b = max(0, m.start() - 60), min(len(t), m.end() + 60)
                problemas.append(f"{f.name}: «{m.group(0)}» en …{t[a:b]!r}…")
    if problemas:
        print("\n".join(problemas))
        return 1
    DESTINO.mkdir(exist_ok=True)
    for f in sorted(J.glob("juez*.md")):
        shutil.copy2(f, DESTINO / f.name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
