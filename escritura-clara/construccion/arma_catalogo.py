"""Arma referencias/reglas_*.md y citas.jsonl desde catalogo_src.py y extraccion/*.jsonl."""
import collections
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
import catalogo_src as C

EXTRA = {
    "P-01": ["govuk#46", "govuk#2"], "P-03": ["govuk#1"], "P-06": ["govuk#20"],
    "D-01": ["govuk#22", "govuk#23"], "D-06": ["govuk#47"], "D-07": ["govuk#24", "govuk#33", "govuk#35", "govuk#27"],
    "D-08": ["govuk#26", "govuk#28"], "D-09": ["govuk#58", "govuk#60", "govuk#32"], "D-15": ["govuk#28"],
    "PA-03": ["govuk#18"], "PA-05": ["govuk#30"], "O-01": ["govuk#19"], "O-02": ["govuk#15", "govuk#16"],
    "L-01": ["govuk#3"], "L-02": ["govuk#7", "govuk#4"], "L-07": ["govuk#5"],
    "T-01": ["govuk#55", "govuk#57"], "T-02": ["govuk#48", "govuk#51"], "V-01": ["govuk#53"],
    "EN-01": ["govuk#11", "govuk#13", "govuk#14"], "EN-03": ["govuk#6"], "EN-08": ["govuk#56", "govuk#55"],
    "EN-09": ["govuk#9", "govuk#10"],
}
NUEVAS = {
    ("COMUNES", "Documento"): [
        ("D-16", "Un enlace dice adónde lleva", "R",
         "El texto de un enlace nombra lo que el lector va a encontrar. «Clic aquí» y «más información» no dicen nada. El enlace va en el punto del texto donde sirve, no amontonado al final.",
         "",
         [],
         ["federal#101", "govuk#70", "govuk#67", "govuk#68"]),
    ],
    ("COMUNES", "Palabra"): [
        ("L-12", "Las palabras del lector", "R",
         "Las cosas se nombran como las llama quien lee, no con el nombre oficial o interno. Las palabras que la gente usa en sus consultas y en sus búsquedas son la guía.",
         "",
         [("Sistema de retención infantil", "Silla para niños en el auto", "Agesic")],
         ["agesic#14", "agesic#15", "govuk#37", "govuk#8", "govuk#36"]),
    ],
}
for (cual, sec), reglas in NUEVAS.items():
    ids = {r[0] for r in getattr(C, cual)[sec]}
    getattr(C, cual)[sec].extend(r for r in reglas if r[0] not in ids)

EX = {}


def entrada(ref):
    f, i = ref.split("#")
    if f not in EX:
        EX[f] = [json.loads(l) for l in open(f"extraccion/{f}.jsonl", encoding="utf-8") if l.strip()]
    return EX[f][int(i)]


NOMBRE = {"rae": "RAE", "agesic": "Agesic", "ec_es": "CE", "sec": "SEC", "federal": "Federal PLG", "govuk": "GOV.UK"}
ORDEN = ["rae", "agesic", "ec_es", "sec", "federal", "govuk"]


def lugar(f, loc):
    if f == "rae":
        return int(loc.split()[-1]) - 2
    if f == "sec":
        return int(loc.split()[-1]) - 6
    if f == "ec_es":
        return int(loc.split()[-1])
    if f == "agesic":
        return loc.replace("sección ", "").split("/")[-1]
    if f == "federal":
        return loc.replace("archivo ", "").replace(".md", "").replace("/index", "").split("/")[-1]
    return loc.replace("sección ", "")


def fuentes_md(refs):
    por = {}
    for r in refs:
        e = entrada(r)
        por.setdefault(e["fuente"], [])
        l = lugar(e["fuente"], e["loc"])
        if l not in por[e["fuente"]]:
            por[e["fuente"]].append(l)
    partes = []
    for f in ORDEN:
        if f not in por:
            continue
        ls = por[f]
        if isinstance(ls[0], int):
            partes.append(f"{NOMBRE[f]} p. " + ", ".join(map(str, sorted(ls))))
        else:
            partes.append(f"{NOMBRE[f]} ({', '.join(ls)})")
    return ". ".join(partes) + "."


NIVEL = {"O": ("Obligación", "Obligation"), "R": ("Recomendación", "Recommendation"), "H": ("Heurística", "Heuristic")}
ETI = {"es": ("Límite", "Ejemplo", "Fuentes"), "en": ("Limit", "Example", "Sources")}
citas, avisos, usados = [], [], set()


def bloque(regla, idi):
    rid, tit, niv, txt, lim, ejs, refs = regla
    refs = list(refs) + [r for r in EXTRA.get(rid, []) if r not in refs]
    fams = {entrada(r)["fuente"] for r in refs}
    if niv == "R" and len(fams) < 2 and not rid.startswith(("ES", "EN")):
        avisos.append(f"{rid} es recomendación con una sola fuente ({fams})")
    if niv == "H" and len(fams) >= 3:
        avisos.append(f"{rid} es heurística con {len(fams)} fuentes, revisar el nivel")
    for r in refs:
        e = entrada(r)
        usados.add(r)
        citas.append({"regla": rid, "fuente": e["fuente"], "loc": e["loc"], "cita": e["cita"]})
    L, E, F = ETI[idi]
    out = [f"### {rid} · {tit}", "", f"**{NIVEL[niv][0 if idi == 'es' else 1]}.** {txt}", ""]
    if lim:
        out.append(f"- **{L}.** {lim}")
    for a, d, quien in ejs:
        if d.startswith("("):
            out.append(f"- **{E}.** «{a}» {d} ({quien})")
        elif d and idi == "es":
            out.append(f"- **{E}.** «{a}» pasa a «{d}» ({quien})")
        elif d:
            out.append(f"- **{E}.** \"{a}\" becomes \"{d}\" ({quien})")
        else:
            out.append(f"- **{E}.** «{a}» ({quien})")
    out.append(f"- **{F}.** {fuentes_md(refs)}")
    out.append("")
    return "\n".join(out)


def archivo(cab, datos, idi):
    partes = [cab.rstrip() + "\n"]
    for sec, reglas in datos.items():
        partes.append(f"## {sec}\n")
        for r in reglas:
            partes.append(bloque(r, idi))
    return "\n".join(partes).rstrip() + "\n"


ref = pathlib.Path("../referencias")
for nombre, datos, idi in (("comunes", C.COMUNES, "es"), ("es", C.ES, "es"), ("en", C.EN, "en")):
    cab = open(f"cab_{nombre}.md", encoding="utf-8").read()
    (ref / f"reglas_{nombre}.md").write_text(archivo(cab, datos, idi), encoding="utf-8")
with open(ref / "citas.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for c in citas:
        f.write(json.dumps(c, ensure_ascii=False) + "\n")
n = {k: sum(len(v) for v in d.values()) for k, d in (("comunes", C.COMUNES), ("es", C.ES), ("en", C.EN))}
print("reglas", n, "citas", len(citas))
print("entradas usadas por fuente", dict(collections.Counter(r.split("#")[0] for r in usados)))
for a in avisos:
    print("AVISO", a)
for f in ("reglas_comunes.md", "reglas_es.md", "reglas_en.md"):
    print(f, len((ref / f).read_text(encoding="utf-8").split()), "palabras")
