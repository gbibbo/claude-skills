"""Arma la infraestructura del piloto 3 a partir de la del piloto 2, con los cambios anotados.

Escribe REGLA.md, arma_jurado.py, arma_pedidos.py, control_ciego.py y recoge.py en esta carpeta.
"""
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent
P2 = AQUI.parent.parent / "escritura-clara" / "pruebas" / "piloto_20261112"
SKILL_SHA = "a0d4725"

regla_p1 = (P2 / "REGLA.md").read_text(encoding="utf-8").split("---\n\n", 1)[1]
cab = ("# Piloto 3 de escritura-clara · regla fijada antes de ver resultados\n\n"
       "Copiada el 17 de noviembre de 2026 de la del piloto del 11 de noviembre, sin cambios en el diseño ni en la regla de decisión, "
       "antes de que existiera ninguna salida de este piloto. Es la segunda y última vuelta de corregir y probar que fija `CONTINUAR.md`. "
       "Los casos son doce nuevos (`casos.json`). En los seis de revisión el lector pregunta por una parte del texto. "
       f"La skill que se prueba es el commit `{SKILL_SHA}` de `gbibbo/claude-skills`, copiada a una carpeta aparte sin `pruebas/`, `construccion/` ni `CONTINUAR.md`. "
       "Cambio de procedimiento respecto del piloto 2, que no toca la regla. Cada escritor guarda en su propia carpeta (`escritores/<brazo>_<grupo>/`), "
       "porque en el piloto 2 dos escritores del mismo brazo alcanzaron con un grep archivos de otro.\n\n"
       "Lo que sigue es la regla del 11 de noviembre, textual.\n\n---\n\n")
(AQUI / "REGLA.md").write_text(cab + regla_p1, encoding="utf-8")

j = (P2 / "arma_jurado.py").read_text(encoding="utf-8")
j = j.replace('{"juez1": 20261121, "juez2": 20261122, "chatgpt": 20261123}', '{"juez1": 20261171, "juez2": 20261172, "chatgpt": 20261173}')
assert "20261171" in j
(AQUI / "arma_jurado.py").write_text(j, encoding="utf-8")

p = (P2 / "arma_pedidos.py").read_text(encoding="utf-8")
p = p.replace("_piloto\\\\20261112", "_piloto\\\\20261117").replace("congelada_cc027f2", f"congelada_{SKILL_SHA}")
p = p.replace('salida = f"{RAIZ}\\\\salidas\\\\{brazo}\\\\{c[\'id\']}.txt"', 'salida = f"{CARPETA}\\\\{c[\'id\']}.txt"')
p = p.replace("def tarea(c, brazo):", "def tarea(c, brazo):\n    global CARPETA")
p = p.replace("def pedido(grupo, brazo):\n", "def pedido(grupo, brazo):\n    global CARPETA\n    CARPETA = f\"{RAIZ}\\\\escritores\\\\{brazo}_{grupo}\"\n")
p = p.replace("y tus notas de trabajo en {RAIZ}\\\\salidas\\\\skill\\\\trabajo.", "y tus notas de trabajo en un archivo <id>.trabajo.txt en esa misma carpeta.")
p = p.replace("and your working notes in {RAIZ}\\\\salidas\\\\skill\\\\trabajo.", "and your working notes in a file <id>.trabajo.txt in that same folder.")
assert "20261117" in p and SKILL_SHA in p and "CARPETA" in p and "trabajo.txt en esa misma" in p, "parche de pedidos incompleto"
(AQUI / "arma_pedidos.py").write_text(p, encoding="utf-8")

c = (P2 / "control_ciego.py").read_text(encoding="utf-8")
c = c.replace("ciego_20261112", "ciego_20261117").replace('r"salidas",', 'r"salidas", r"escritores",')
(AQUI / "control_ciego.py").write_text(c, encoding="utf-8")

(AQUI / "recoge.py").write_text('''"""Copia los textos, notas y notas de trabajo de cada escritor a salidas/<brazo>/ y salidas/skill/trabajo/.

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
''', encoding="utf-8")
print("listo")
