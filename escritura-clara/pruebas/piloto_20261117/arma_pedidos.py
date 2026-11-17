"""Arma los ocho pedidos del piloto (cuatro grupos por dos brazos) y los guarda en pedidos.json.

Los dos brazos reciben el mismo pedido. El brazo skill recibe además la indicación de cargar la skill
congelada y de guardar sus notas de entrega. Desde el 17 de noviembre no se piden notas de trabajo, porque el filtro de Fable 5.2 cortó a los escritores que las guardaban. Cada pedido va en el idioma de sus casos.
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = "C:\\VS\\claude-skills\\_piloto\\20261117"
SKILL = "C:\\VS\\claude-skills\\_piloto\\congelada_2a8dc2a\\escritura-clara"
CASOS = {c["id"]: c for c in json.loads((AQUI / "casos.json").read_text(encoding="utf-8"))}
GRUPOS = {
    "es_revisar": ["es_ley", "es_decreto", "es_tecnico"],
    "en_revisar": ["en_legal", "en_technical", "en_admin"],
    "es_redactar": ["es_correo", "es_informe", "es_instrucciones"],
    "en_redactar": ["en_email", "en_report", "en_instructions"],
}
GENERO = {"es": {"correo": "el correo", "informe": "el informe", "instrucciones": "las instrucciones"},
          "en": {"correo": "the email", "informe": "the report", "instrucciones": "the instructions"}}


def tarea(c, brazo):
    global CARPETA
    texto = f"{RAIZ}\\textos\\{c['id']}.txt"
    salida = f"{CARPETA}\\{c['id']}.txt"
    if c["idioma"] == "es":
        if c["modo"] == "revisar":
            return f"Reescribí el texto de {texto} para este lector. {c['lector'][0].upper() + c['lector'][1:]} El texto viene de {c['origen']} Guardá solo el texto final en {salida}."
        return f"Escribí {GENERO['es'][c['tipo']]} con las notas de {texto}, para este lector. {c['lector'][0].upper() + c['lector'][1:]} Guardá solo el texto final en {salida}."
    if c["modo"] == "revisar":
        return f"Rewrite the text in {texto} for this reader. {c['lector'][0].upper() + c['lector'][1:]} The text comes from the {c['origen']} Save only the final text to {salida}."
    return f"Write {GENERO['en'][c['tipo']]} from the notes in {texto}, for this reader. {c['lector'][0].upper() + c['lector'][1:]} Save only the final text to {salida}."


def pedido(grupo, brazo):
    global CARPETA
    CARPETA = f"{RAIZ}\\escritores\\{brazo}_{grupo}"
    ids = GRUPOS[grupo]
    idi = CASOS[ids[0]]["idioma"]
    lineas = []
    if idi == "es":
        lineas.append("Te pido tres textos. Hacé cada uno por separado.")
        if brazo == "skill":
            lineas.append(f"Antes de empezar, cargá la skill escritura-clara, que está en {SKILL}. Leé SKILL.md y seguilo. Además de cada texto, guardá tus notas de entrega en un archivo <id>.notas.txt junto al texto.")
        lineas += [f"{i}. {tarea(CASOS[x], brazo)}" for i, x in enumerate(ids, 1)]
        extra = " y los de la carpeta de la skill" if brazo == "skill" else ""
        lineas.append(f"No abras otros archivos que los que nombro acá{extra}. Cuando termines, contestá en una línea qué archivos escribiste.")
    else:
        lineas.append("I need three texts. Do each one separately.")
        if brazo == "skill":
            lineas.append(f"Before you start, load the escritura-clara skill, which is in {SKILL}. Read SKILL.md and follow it. Besides each text, save your delivery notes in a file <id>.notas.txt next to the text.")
        lineas += [f"{i}. {tarea(CASOS[x], brazo)}" for i, x in enumerate(ids, 1)]
        extra = " and the ones in the skill folder" if brazo == "skill" else ""
        lineas.append(f"Do not open any files other than the ones named here{extra}. When you finish, reply in one line with the files you wrote.")
    return "\n\n".join(lineas)


pedidos = {f"{brazo}_{g}": pedido(g, brazo) for g in GRUPOS for brazo in ("base", "skill")}
(AQUI / "pedidos.json").write_text(json.dumps(pedidos, ensure_ascii=False, indent=1), encoding="utf-8")
for k in ("base_es_revisar", "skill_en_redactar"):
    print("=====", k)
    print(pedidos[k])
