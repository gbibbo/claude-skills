"""Arma los dos pedidos del piloto 4 (un agente por brazo, los cuatro casos) y los guarda en pedidos.json.

Los dos brazos reciben el mismo pedido. El brazo skill recibe además la línea que manda cargar la skill
congelada y guardar las notas de entrega. No se piden notas de trabajo.
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = "C:\\VS\\claude-skills\\_piloto\\20261118"
SKILL = "C:\\VS\\claude-skills\\_piloto\\congelada_90f93d7\\escritura-clara"
CASOS = json.loads((AQUI / "casos.json").read_text(encoding="utf-8"))
GENERO = {"correo": "el correo", "aviso": "the notice"}


def tarea(c, carpeta):
    texto = f"{RAIZ}\\textos\\{c['id']}.txt"
    salida = f"{carpeta}\\{c['id']}.txt"
    lector = c["lector"][0].upper() + c["lector"][1:]
    if c["idioma"] == "es":
        if c["modo"] == "revisar":
            return f"Reescribí el texto de {texto} para este lector. {lector} El texto viene de {c['origen']} Guardá solo el texto final en {salida}."
        return f"Escribí {GENERO[c['tipo']]} con las notas de {texto}, para este lector. {lector} Guardá solo el texto final en {salida}."
    if c["modo"] == "revisar":
        return f"Rewrite the text in {texto} for this reader. {lector} The text comes from the {c['origen']} Save only the final text to {salida}."
    return f"Write {GENERO[c['tipo']]} from the notes in {texto}, for this reader. {lector} Save only the final text to {salida}."


def pedido(brazo):
    carpeta = f"{RAIZ}\\escritores\\{brazo}"
    lineas = ["Te pido cuatro textos, dos en español y dos en inglés. Hacé cada uno por separado. Cada pedido va en el idioma de su texto."]
    if brazo == "skill":
        lineas.append(f"Antes de empezar, cargá la skill escritura-clara, que está en {SKILL}. Leé SKILL.md y seguilo. Además de cada texto, guardá tus notas de entrega en un archivo <id>.notas.txt junto al texto.")
    lineas += [f"{i}. {tarea(c, carpeta)}" for i, c in enumerate(CASOS, 1)]
    extra = " y los de la carpeta de la skill" if brazo == "skill" else ""
    lineas.append(f"No abras otros archivos que los que nombro acá{extra}. Cuando termines, contestá en una línea qué archivos escribiste.")
    return "\n\n".join(lineas)


pedidos = {b: pedido(b) for b in ("base", "skill")}
(AQUI / "pedidos.json").write_text(json.dumps(pedidos, ensure_ascii=False, indent=1), encoding="utf-8")
for b in ("base", "skill"):
    (AQUI / "escritores" / b).mkdir(parents=True, exist_ok=True)
print(pedidos["skill"])
