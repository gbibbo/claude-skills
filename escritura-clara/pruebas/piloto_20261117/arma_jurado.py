"""Arma los archivos ciegos del jurado del piloto y, después, puntúa sus veredictos.

    python arma_jurado.py armar            escribe jurado/juez<N>_<idioma>.md, jurado/para_chatgpt.md y jurado/clave.json
    python arma_jurado.py puntuar          lee jurado/veredicto_juez<N>_<idioma>.json y aplica REGLA.md

El orden A y B de cada caso se sortea con una semilla fija por juez.
"""
import json
import pathlib
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent
CASOS = json.loads((AQUI / "casos.json").read_text(encoding="utf-8"))
J = AQUI / "jurado"

CONSIGNA = {
    "es": """# Evaluación de textos

Vas a evaluar pares de textos. En cada caso hay un lector, un material de partida (un texto original o unas notas) y dos versiones, A y B, escritas a partir de ese material para ese lector. No sabés quién escribió cada una. Juzgá cada caso por separado. El orden A y B no significa nada y cambia de un caso a otro.

Para cada versión, hacé esto.

1. **Fidelidad.** Compará la versión con el material de partida, dato por dato. Listá cada error: un dato cambiado, un dato del material que falta, un dato agregado que el material no trae, o una relación cambiada (quién hace qué, si algo es obligación o permiso, una condición o excepción, una causa, un orden o un plazo, a quiénes alcanza). Marcá cada error como grave si por culpa de él el lector haría otra cosa o entendería otra cosa, y como leve si no. Un cálculo correcto hecho a partir de datos del material no es un error. Una explicación agregada para ese lector no es un error si es correcta. Si no hay errores, la lista queda vacía.
2. **Claridad**, de 1 a 5. Si ese lector lo entiende en una sola lectura, sin volver atrás.
3. **Concisión**, de 1 a 5. Si no hay palabras ni contenido que ese lector no necesite. Un texto más corto no es mejor por ser más corto.
4. **Adecuación al lector**, de 1 a 5. Si responde lo que ese lector vino a buscar, con su vocabulario, y le alcanza para actuar.

Después decí cuál de las dos preferís para ese lector, A, B o empate, con una oración de motivo.

Tu respuesta es SOLO un arreglo JSON, sin texto antes ni después, con un objeto por caso y exactamente esta forma.

[{"caso": "id del caso", "A": {"errores": [{"grave": true, "detalle": "…"}], "claridad": 4, "concision": 3, "adecuacion": 4}, "B": {"errores": [], "claridad": 3, "concision": 4, "adecuacion": 3}, "preferencia": "A", "motivo": "…"}]
""",
    "en": """# Text evaluation

You are going to evaluate pairs of texts. Each case has a reader, a source material (an original text or a set of notes) and two versions, A and B, written from that material for that reader. You do not know who wrote each one. Judge each case on its own. The order A and B means nothing and changes from case to case.

For each version, do this.

1. **Fidelity.** Compare the version with the source material, fact by fact. List every error: a changed fact, a fact from the material that is missing, an added fact that the material does not contain, or a changed relation (who does what, whether something is an obligation or a permission, a condition or exception, a cause, an order or a deadline, who is covered). Mark each error as serious if it would make the reader do or understand something different, and minor if not. A correct calculation made from facts in the material is not an error. An explanation added for that reader is not an error if it is correct. If there are no errors, the list is empty.
2. **Clarity**, 1 to 5. Whether that reader understands it in one reading, without going back.
3. **Concision**, 1 to 5. Whether there are no words or content that reader does not need. A shorter text is not better for being shorter.
4. **Fit to the reader**, 1 to 5. Whether it answers what that reader came for, in their vocabulary, and is enough for them to act.

Then say which of the two you prefer for that reader, A, B or tie ("empate"), with one sentence of reason.

Your answer is ONLY a JSON array, with no text before or after, one object per case, in exactly this shape.

[{"caso": "case id", "A": {"errores": [{"grave": true, "detalle": "…"}], "claridad": 4, "concision": 3, "adecuacion": 4}, "B": {"errores": [], "claridad": 3, "concision": 4, "adecuacion": 3}, "preferencia": "A", "motivo": "…"}]
""",
}
ROT = {
    "es": ("Caso", "Lector", "Material de partida (texto original)", "Material de partida (notas)", "Versión"),
    "en": ("Case", "Reader", "Source material (original text)", "Source material (notes)", "Version"),
}


def lee(ruta):
    return ruta.read_text(encoding="utf-8").strip()


def bloque_caso(c, orden):
    caso, lector, orig, notas, ver = ROT[c["idioma"]]
    mat = orig if c["modo"] == "revisar" else notas
    partes = [f"## {caso} `{c['id']}`", f"**{lector}.** {c['lector']}", f"### {mat}", "```text", lee(AQUI / "textos" / f"{c['id']}.txt"), "```"]
    for letra, brazo in zip("AB", orden):
        partes += [f"### {ver} {letra}", "```text", lee(AQUI / "salidas" / brazo / f"{c['id']}.txt"), "```"]
    return "\n\n".join(partes)


def armar():
    J.mkdir(exist_ok=True)
    clave = {}
    for juez in ("juez1", "juez2", "chatgpt"):
        rng = random.Random({"juez1": 20261171, "juez2": 20261172, "chatgpt": 20261173}[juez])
        clave[juez] = {}
        por_idioma = {"es": [], "en": []}
        for c in CASOS:
            orden = ["base", "skill"]
            rng.shuffle(orden)
            clave[juez][c["id"]] = {"A": orden[0], "B": orden[1]}
            por_idioma[c["idioma"]].append(bloque_caso(c, orden))
        if juez == "chatgpt":
            texto = CONSIGNA["es"] + "\nLos seis primeros casos están en español y los seis últimos en inglés. La consigna es la misma para todos.\n\n" + "\n\n".join(por_idioma["es"] + por_idioma["en"])
            (J / "para_chatgpt.md").write_text(texto + "\n", encoding="utf-8")
        else:
            for idi in ("es", "en"):
                (J / f"{juez}_{idi}.md").write_text(CONSIGNA[idi] + "\n" + "\n\n".join(por_idioma[idi]) + "\n", encoding="utf-8")
    (J / "clave.json").write_text(json.dumps(clave, ensure_ascii=False, indent=1), encoding="utf-8")
    for f in sorted(J.glob("*.md")):
        print(f.name, len(f.read_text(encoding="utf-8").split()), "palabras")


def puntuar(jueces=("juez1", "juez2")):
    clave = json.loads((J / "clave.json").read_text(encoding="utf-8"))
    ver = {}
    for juez in jueces:
        for idi in ("es", "en"):
            f = J / f"veredicto_{juez}_{idi}.json"
            for v in json.loads(f.read_text(encoding="utf-8")):
                k = clave[juez][v["caso"]]
                d = {}
                for letra in "AB":
                    d[k[letra]] = v[letra]
                pref = v["preferencia"].strip().upper()
                d["pref"] = k[pref] if pref in ("A", "B") else "empate"
                d["motivo"] = v.get("motivo", "")
                ver.setdefault(v["caso"], {})[juez] = d
    filas, tot = [], {"skill": 0, "base": 0, "empate": 0}
    graves = {"skill": 0, "base": 0}
    notas = {b: {m: [] for m in ("claridad", "concision", "adecuacion")} for b in ("skill", "base")}
    por = {}
    for c in CASOS:
        v = ver.get(c["id"], {})
        if len(v) < len(jueces):
            print("falta veredicto de", c["id"])
            continue
        prefs = [v[j]["pref"] for j in jueces]
        veto = {}
        for b in ("skill", "base"):
            g = [sum(1 for e in v[j][b]["errores"] if e.get("grave")) for j in jueces]
            veto[b] = all(x > 0 for x in g)
            graves[b] += sum(g)
            for m in notas[b]:
                notas[b][m] += [v[j][b][m] for j in jueces]
        gana = "empate"
        for b, otro in (("skill", "base"), ("base", "skill")):
            if b in prefs and otro not in prefs:
                gana = b
        if veto["skill"] and not veto["base"]:
            gana = "base"
        elif veto["base"] and not veto["skill"]:
            gana = "skill"
        elif veto["base"] and veto["skill"]:
            gana = "empate"
        tot[gana] += 1
        for clave_g in (c["idioma"], c["modo"]):
            por.setdefault(clave_g, {"skill": 0, "base": 0, "empate": 0})[gana] += 1
        filas.append((c["id"], prefs, veto, gana))
    for cid, prefs, veto, gana in filas:
        vt = ", ".join(f"veto {b}" for b in veto if veto[b])
        print(f"{cid:18s} jueces {prefs}  {vt}  ->  {gana}")
    print("total", tot)
    print("por idioma y modo", por)
    print("errores graves señalados (suma de los jueces)", graves)
    for b in notas:
        print(b, {m: round(sum(x) / len(x), 2) for m, x in notas[b].items() if x})
    dif = tot["skill"] - tot["base"]
    peor = any(d["base"] > d["skill"] for d in por.values())
    if dif >= 4 and not peor and graves["skill"] <= graves["base"]:
        print("REGLA: la skill mejora")
    elif dif <= 1 or graves["skill"] > graves["base"]:
        print("REGLA: la skill no mejora")
    else:
        print("REGLA: incierto")
    (J / "veredictos_decodificados.json").write_text(json.dumps(ver, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:2] == ["armar"]:
        armar()
    elif sys.argv[1:2] == ["puntuar"]:
        puntuar(tuple(sys.argv[2:]) or ("juez1", "juez2"))
    else:
        print(__doc__)
