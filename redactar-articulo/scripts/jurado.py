"""Jurado ciego. Compara el resumen, su primera oración y la introducción de un artículo con los de artículos
publicados del mismo lugar, sin que los jueces sepan cuál es cuál, y decide con una regla fijada de antemano.

Subcomandos
  extraer <tex> --id ID --salida items/ID.json
      Texto plano del resumen y de la introducción de un .tex, con la misma limpieza que los publicados.
  armar --reales corpus_jurado/ --candidatos items/a.json items/b.json --salida ronda/ [--semilla 1]
      Escribe en ronda/ un archivo de consigna por tarea (prompts/), la lista de tareas (tareas.json), la clave
      que dice qué texto es cada letra (clave.json, que los jueces no leen) y los textos normalizados (items.json).
  puntuar --ronda ronda/ --veredictos veredictos.jsonl
      Aplica la regla y escribe ronda/informe.md. Cada línea de veredictos.jsonl es
      {"tarea": ..., "modelo": ..., "veredicto": {...}} con el JSON que devolvió el juez.

Las tareas son cinco.
  resumen       cinco resúmenes, uno candidato y cuatro publicados, para ordenar y señalar
  introduccion  lo mismo con las introducciones
  primera       ocho primeras oraciones de resumen, una candidata y siete publicadas
  lector        un lector en frío lee resumen e introducción y anota dónde tropieza
  apertura      cinco aperturas (título, dos primeras oraciones del resumen y primer párrafo de la introducción)
Cada tarea la responden varios modelos, uno por juez. Las rondas nulas, solo con textos publicados, dan la
distribución de referencia.

La regla, fijada el 28 de octubre de 2026 antes de ver un veredicto. En cada tarea, el candidato pasa si su
percentil medio no es peor que el cuartil peor de los publicados (Q75 de sus percentiles medios en las rondas
nulas) y si lo señalan para reescribir no más seguido que al publicado en el Q75. En el lector, si sus
tropiezos por cada mil palabras no superan el Q75 de los publicados y su facilidad no baja del Q25. Pasa el
artículo si pasa las cuatro tareas.
"""
import argparse
import hashlib
import json
import random
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

LETRAS = "ABCDEFGH"
TOPE_INTRO = 750


# ---------------------------------------------------------------- texto

def limpiar(s):
    s = s.replace("``", '"').replace("''", '"').replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
    s = re.sub(r"`([^`']*)'", r"'\1'", s)
    return re.sub(r"\s+", " ", s).strip()


def sin_llaves(s, i):
    """Devuelve el contenido entre llaves que empieza en s[i] == '{' y el índice siguiente al cierre."""
    prof, j = 0, i
    while j < len(s):
        if s[j] == "{":
            prof += 1
        elif s[j] == "}":
            prof -= 1
            if prof == 0:
                return s[i + 1:j], j + 1
        j += 1
    return s[i + 1:], len(s)


def quitar_comando(s, nombre, reemplazo=None):
    """Quita \\nombre{...} con llaves anidadas. reemplazo(contenido) devuelve lo que queda en su lugar."""
    patron = re.compile(r"\\" + nombre + r"\*?(\[[^\]]*\])?\s*\{")
    while True:
        m = patron.search(s)
        if not m:
            return s
        contenido, fin = sin_llaves(s, m.end() - 1)
        s = s[:m.start()] + (reemplazo(contenido) if reemplazo else "") + s[fin:]


MATES = {r"\le": "≤", r"\leq": "≤", r"\ge": "≥", r"\geq": "≥", r"\times": "×", r"\approx": "≈", r"\pm": "±",
         r"\%": "%", r"\sim": "~", r"\cdot": "·", r"\rightarrow": "→", r"\to": "→", r"\mu": "μ", r"\alpha": "α",
         r"\beta": "β", r"\lambda": "λ", r"\theta": "θ", r"\sigma": "σ", r"\tau": "τ", r"\Delta": "Δ",
         r"\delta": "δ", r"\infty": "∞", r"\ldots": "…", r"\dots": "…", r"\neq": "≠", r"\,": " ", r"\;": " "}


def mates(s):
    for k in sorted(MATES, key=len, reverse=True):
        s = s.replace(k, MATES[k])
    s = re.sub(r"\\(?:mathrm|text|textrm|mathit|mathbf|operatorname|mbox)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    return s.replace("{", "").replace("}", "").replace("^", "").replace("_", "")


def tex_a_texto(s, citas):
    s = re.sub(r"(?<!\\)%.*", "", s)
    s = re.sub(r"\\(noindent|par|newline|smallskip|medskip|bigskip|centering|small|footnotesize)(?![a-zA-Z])", " ", s)
    for nombre in ("todo", "chk", "label", "footnote", "thanks", "vspace", "hspace", "addlinespace"):
        s = quitar_comando(s, nombre)

    def cita(c):
        nums = []
        for k in [x.strip() for x in c.split(",") if x.strip()]:
            citas.setdefault(k, len(citas) + 1)
            nums.append(str(citas[k]))
        return "[" + ", ".join(nums) + "]"

    s = quitar_comando(s, "cite[pt]?", cita)
    refs = {}
    s = quitar_comando(s, "(?:auto|eq|c|C)?ref", lambda c: str(refs.setdefault(c, len(refs) + 1)))
    for nombre in ("emph", "textit", "textbf", "texttt", "textsc", "underline", "mbox", "url", "textrm", "textsf"):
        s = quitar_comando(s, nombre, lambda c: c)
    s = re.sub(r"\$([^$]*)\$", lambda m: mates(m.group(1)), s)
    s = re.sub(r"\\item\s*", "\n\n• ", s)
    s = re.sub(r"\\(?:begin|end)\{[^}]*\}", "\n\n", s)
    s = s.replace("~", " ").replace("\\%", "%").replace("\\&", "&").replace("\\_", "_").replace("\\#", "#")
    s = s.replace("---", "—").replace("--", "–").replace("\\\\", " ")
    s = re.sub(r"\\[a-zA-Z]+\*?", " ", s)
    s = s.replace("{", "").replace("}", "")
    return s


def parrafos_de(s):
    return [limpiar(p) for p in re.split(r"\n\s*\n", s) if limpiar(p)]


def unir_listas(pars):
    """Une un rótulo de lista suelto («1.», «•») con el párrafo que lo sigue."""
    out = []
    for p in pars:
        if out and re.fullmatch(r"(\(?\d+[.)]|•|-|[a-z][.)])", out[-1]):
            out[-1] = (out[-1] + " " + p.lstrip("• ")).strip()
        else:
            out.append(p)
    return out


ABREV = ["e.g.", "i.e.", "et al.", "etc.", "vs.", "Fig.", "Figs.", "Eq.", "Sec.", "cf.", "approx.", "resp.", "Tab.",
         "No.", "Dr.", "Prof."]


def oraciones(texto):
    t = texto
    for i, a in enumerate(ABREV):
        t = t.replace(a, a.replace(".", f"\u0000{i}\u0001"))
    t = re.sub(r"(\d)\.(\d)", "\\1\u0002\\2", t)
    partes = re.split(r"(?<=[.!?])[\"')\]]?\s+(?=[A-Z\"(\[])", t)
    out = []
    for p in partes:
        for i, a in enumerate(ABREV):
            p = p.replace(a.replace(".", f"\u0000{i}\u0001"), a)
        out.append(p.replace("\u0002", "."))
    return [o.strip() for o in out if o.strip()]


def recortar(pars, tope=TOPE_INTRO):
    out, n = [], 0
    for p in pars:
        w = len(p.split())
        if out and n + w > tope:
            out.append("[…]")
            break
        out.append(p)
        n += w
    return out


def item_normalizado(id_, resumen, intro_pars, titulo=""):
    resumen = limpiar(resumen)
    intro = recortar(unir_listas([limpiar(p) for p in intro_pars if limpiar(p)]))
    return {"id": id_, "titulo": limpiar(titulo), "resumen": resumen, "primera": oraciones(resumen)[0],
            "introduccion": intro, "palabras": len(resumen.split()) + sum(len(p.split()) for p in intro)}


def extraer(args):
    t = Path(args.tex).read_text(encoding="utf-8")
    a = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", t, re.S)
    m = re.search(r"\\section\*?\{\s*Introduction\s*\}(.*?)(?=\\section|\\end\{document\})", t, re.S | re.I)
    if not a or not m:
        sys.exit("no encontré el resumen o la sección Introduction")
    citas = {}
    resumen = " ".join(parrafos_de(tex_a_texto(a.group(1), citas)))
    intro = parrafos_de(tex_a_texto(m.group(1), citas))
    ti = re.search(r"\\title\{(.*?)\}\s*\n", t, re.S)
    titulo = " ".join(parrafos_de(tex_a_texto(ti.group(1), {}))) if ti else ""
    item = item_normalizado(args.id, resumen, intro, titulo)
    Path(args.salida).parent.mkdir(parents=True, exist_ok=True)
    Path(args.salida).write_text(json.dumps(item, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{args.id}: resumen de {len(resumen.split())} palabras, introducción de {len(item['introduccion'])} párrafos")
    print("primera oración:", item["primera"])


# ---------------------------------------------------------------- consignas

COMUN = ("They were extracted automatically from different sources, so ignore formatting, citation numbers, "
         "British or American spelling and how symbols are rendered. Judge only the writing, that is, how well each "
         "text presents its work to a reader of the field. Do not judge the novelty or importance of the work, and "
         "do not favour a topic because you know it better. Do not use any tool, file or web search. Everything you "
         "need is below.")

CONSIGNA_GRUPO = """You are an experienced reviewer for IEEE ICASSP, the main conference on acoustics, speech and signal processing, and you have reviewed many papers in audio and speech processing.

Below are {n} {plural} from different papers in audio and speech processing, labelled {letras}. {comun}

Read all of them before answering. Then:
1. Rank them from best written to worst written. No ties.
2. If any of them would make you, as a reviewer, ask the authors to rewrite it before publication, give its letter, otherwise "none". Name at most one, the one that most needs it.
3. If any of them seems not to come from a paper written by experienced researchers in the field, give its letter, otherwise "none".
4. In one or two sentences, say what most weakens the text you ranked last, quoting the words that show it.

Return only a JSON object with these keys: "orden" (the letters as one string, from best to worst; with three texts it would look like "BCA"), "reescribir" (a letter or "none"), "ajeno" (a letter or "none"), "motivo" (your sentences for point 4).

{textos}"""

CONSIGNA_PRIMERA = """You are an experienced reviewer for IEEE ICASSP, the main conference on acoustics, speech and signal processing, and you have reviewed many papers in audio and speech processing.

Below are the first sentences of eight abstracts from different papers in audio and speech processing, numbered 1 to 8. The first sentence of an abstract is where a reviewer decides how to read the rest. Judge each one as the opening of an abstract for a reader of the field. {comun}

1. Rank them from the best opening to the weakest. No ties.
2. If any of them would make an experienced reviewer doubt the authors' command of scientific writing, give its number, otherwise 0. Name at most one.
3. In one sentence, say what is wrong with the one you ranked last.

Return only a JSON object with these keys: "orden" (the eight numbers as a list, from best to worst; with four sentences it would look like [3, 1, 4, 2]), "dudosa" (a number from 1 to 8, or 0), "motivo" (your sentence for point 3).

{textos}"""

CONSIGNA_APERTURA = """You are an experienced reviewer for IEEE ICASSP, the main conference on acoustics, speech and signal processing, and you have reviewed many papers in audio and speech processing.

Below are the openings of {n} different papers in audio and speech processing, labelled {letras}. Each opening is the title, the first two sentences of the abstract and the first paragraph of the introduction. This is what a reader sees first and what an experienced reviewer uses to judge the level of a paper. {comun}

Judge each opening as a reader of the field who does not know the work. Does the title say directly and briefly what the paper is about? Is each sentence understood fully on a first reading? Do the first sentences set the context of the problem before going into specifics, or do they jump into details, numbers or the results of other studies too early? Does the introduction start smoothly from the field and why the problem matters?

1. Rank the openings from best to worst. No ties.
2. If any of them would make you, as a reviewer, doubt the level of the paper, give its letter, otherwise "none". Name at most one.
3. If any of them seems not to come from a paper written by experienced researchers in the field, give its letter, otherwise "none".
4. In one or two sentences, say what most weakens the opening you ranked last, quoting the words that show it.

Return only a JSON object with these keys: "orden" (the letters as one string, from best to worst; with three texts it would look like "BCA"), "reescribir" (the letter for point 2, or "none"), "ajeno" (a letter or "none"), "motivo" (your sentences for point 4).

{textos}"""

CONSIGNA_LECTOR = """You are a researcher in audio and speech processing. Below is the beginning of a paper, its abstract and its introduction, which you are reading for the first time. Read it once, in order, as you normally would, and note your reactions as you go. Ignore formatting, citation numbers, British or American spelling and how symbols are rendered. Do not use any tool, file or web search. Everything you need is below.

Then report:
1. Every place where you had to stop, reread or go back to understand. Quote at most 15 words and say why in a few words.
2. Every term, abbreviation or idea that was used before you knew what it meant. Quote it.
3. Every statement that you did not believe, or that was not justified where it appeared. Quote it.
4. In one sentence each, the problem the paper addresses, why it matters, what the authors did, and what they found.
5. How easy the text was to follow, from 1 (very hard) to 5 (very easy).

Return only a JSON object with these keys: "tropiezos" (a list of objects with "cita" and "motivo"), "antes_de_tiempo" (a list of quotes), "sin_sustento" (a list of quotes), "problema", "importancia", "hecho", "hallazgo" (one sentence each), "facilidad" (an integer from 1 to 5).

=== Abstract ===
{resumen}

=== Introduction ===
{intro}"""


def consigna(tipo, textos):
    if tipo in ("resumen", "introduccion"):
        nombre = "Abstract" if tipo == "resumen" else "Introduction"
        letras = LETRAS[:len(textos)]
        bloque = "\n\n".join(f"=== {nombre} {l} ===\n{t}" for l, t in zip(letras, textos))
        return CONSIGNA_GRUPO.format(n=len(textos), plural="abstracts" if tipo == "resumen" else "introductions",
                                     letras=", ".join(letras[:-1]) + " and " + letras[-1], comun=COMUN,
                                     textos=bloque)
    if tipo == "primera":
        bloque = "\n".join(f"{i + 1}. {t}" for i, t in enumerate(textos))
        return CONSIGNA_PRIMERA.format(comun=COMUN, textos=bloque)
    if tipo == "apertura":
        letras = LETRAS[:len(textos)]
        bloque = "\n\n".join(f"=== Opening {l} ===\n{t}" for l, t in zip(letras, textos))
        return CONSIGNA_APERTURA.format(n=len(textos), letras=", ".join(letras[:-1]) + " and " + letras[-1],
                                        comun=COMUN, textos=bloque)
    raise ValueError(tipo)


def texto(item, tipo):
    if tipo == "resumen":
        return item["resumen"]
    if tipo == "introduccion":
        return "\n\n".join(item["introduccion"])
    if tipo == "apertura":
        dos = " ".join(oraciones(item["resumen"])[:2])
        return (f"Title: {item.get('titulo', '')}\n\nAbstract, first two sentences: {dos}\n\n"
                f"Introduction, first paragraph: {item['introduccion'][0]}")
    return item["primera"]


# ---------------------------------------------------------------- armar

def semilla(*partes):
    return int(hashlib.sha256("|".join(map(str, partes)).encode()).hexdigest()[:12], 16)


def cargar_reales(carpeta):
    items = {}
    for f in sorted(Path(carpeta).glob("*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        items["real:" + r["id"]] = item_normalizado("real:" + r["id"], r["resumen"], r["introduccion"], r.get("titulo", ""))
    return items


def rondas_nulas(reales, k, veces, rng):
    """Grupos de k textos publicados. En cada una de `veces` vueltas se barajan todos y se cortan en grupos de k,
    así nadie se repite dentro de un grupo y cada uno aparece hasta `veces` veces."""
    grupos = []
    for _ in range(veces):
        bolsa = list(reales)
        rng.shuffle(bolsa)
        grupos += [bolsa[i:i + k] for i in range(0, len(bolsa) - len(bolsa) % k, k)]
    return grupos


def armar(args):
    reales = cargar_reales(args.reales)
    cands = {}
    for f in args.candidatos:
        c = json.loads(Path(f).read_text(encoding="utf-8"))
        cands["cand:" + c["id"]] = dict(c, id="cand:" + c["id"])
    items = dict(reales, **cands)
    ids_reales = sorted(reales)
    salida = Path(args.salida)
    (salida / "prompts").mkdir(parents=True, exist_ok=True)
    tareas, clave = [], {}

    def nueva(tid, tipo, orden, grupo):
        if tipo == "lector":
            it = items[orden[0]]
            p = CONSIGNA_LECTOR.format(resumen=it["resumen"], intro="\n\n".join(it["introduccion"]))
        else:
            p = consigna(tipo, [texto(items[i], tipo) for i in orden])
        (salida / "prompts" / f"{tid}.txt").write_text(p, encoding="utf-8")
        tareas.append({"id": tid, "tipo": tipo, "archivo": str((salida / "prompts" / f"{tid}.txt").resolve())})
        clave[tid] = {"tipo": tipo, "orden": orden, "grupo": grupo}

    tipos = args.tipos.split(",")
    for tipo, k in (("resumen", 5), ("introduccion", 5), ("primera", 8), ("apertura", 5)):
        if tipo not in tipos:
            continue
        for c in sorted(cands):
            rng = random.Random(semilla(args.semilla, tipo, c))
            inicio = rng.randrange(k)
            for t in range(args.repeticiones):
                otros = rng.sample(ids_reales, k - 1)
                pos = (inicio + t) % k
                orden = otros[:pos] + [c] + otros[pos:]
                nueva(f"{tipo}__{c.split(':', 1)[1]}__{t}", tipo, orden, c)
        if not args.sin_nulas:
            rng = random.Random(semilla(args.semilla, tipo, "nula"))
            for n, g in enumerate(rondas_nulas(ids_reales, k, args.veces_nula, rng)):
                nueva(f"{tipo}__nula__{n}", tipo, g, "nula")
    for i in (sorted(cands) + ([] if args.sin_nulas else ids_reales)) if "lector" in tipos else []:
        nueva(f"lector__{i.split(':', 1)[1]}", "lector", [i], i)
    (salida / "tareas.json").write_text(json.dumps(tareas, ensure_ascii=False, indent=1), encoding="utf-8")
    (salida / "clave.json").write_text(json.dumps(clave, ensure_ascii=False, indent=1), encoding="utf-8")
    (salida / "items.json").write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    por_tipo = defaultdict(int)
    for t in tareas:
        por_tipo[t["tipo"]] += 1
    print(f"{len(tareas)} tareas en {salida}: " + ", ".join(f"{k} {v}" for k, v in por_tipo.items()))


# ---------------------------------------------------------------- puntuar

def cuantil(xs, q):
    xs = sorted(xs)
    if not xs:
        return float("nan")
    pos = q * (len(xs) - 1)
    lo = int(pos)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (pos - lo)


def leer_veredictos(ruta):
    out = []
    for linea in Path(ruta).read_text(encoding="utf-8").splitlines():
        if linea.strip():
            out.append(json.loads(linea))
    return out


def puntuar(args):
    ronda = Path(args.ronda)
    clave = json.loads((ronda / "clave.json").read_text(encoding="utf-8"))
    items = json.loads((ronda / "items.json").read_text(encoding="utf-8"))
    vs = leer_veredictos(args.veredictos)
    if args.referencia:
        ref = Path(args.referencia)
        for tid, k in json.loads((ref / "clave.json").read_text(encoding="utf-8")).items():
            if k["grupo"] == "nula" or (k["tipo"] == "lector" and k["orden"][0].startswith("real:")):
                clave.setdefault(tid, k)
        for i, it in json.loads((ref / "items.json").read_text(encoding="utf-8")).items():
            items.setdefault(i, it)
        vs += [v for v in leer_veredictos(ref / "veredictos.jsonl") if clave.get(v["tarea"], {}).get("grupo") == "nula"
               or v["tarea"].startswith("lector__") and ("real:" + v["tarea"].split("__", 1)[1]) in items]
    if args.modelo:
        vs = [v for v in vs if str(v.get("modelo", "")).startswith(args.modelo)]
    tipos_regla = args.tipos.split(",")
    perc = defaultdict(lambda: defaultdict(list))      # tipo -> item -> percentiles (solo grupos válidos)
    flag = defaultdict(lambda: defaultdict(list))      # tipo -> item -> 0/1 señalado para reescribir o dudoso
    ajeno = defaultdict(lambda: defaultdict(list))
    distractor = defaultdict(lambda: defaultdict(list))  # publicados juzgados junto a un candidato
    flag_d = defaultdict(lambda: defaultdict(list))
    motivos = defaultdict(list)                        # (tipo, item) -> motivos cuando quedó último o señalado
    lector = defaultdict(list)                         # item -> (densidad, facilidad)
    lector_txt = defaultdict(list)
    invalidos = 0
    for v in vs:
        k = clave.get(v["tarea"])
        ver = v.get("veredicto")
        if not k or not isinstance(ver, dict):
            invalidos += 1
            continue
        tipo, orden, grupo = k["tipo"], k["orden"], k["grupo"]
        if tipo == "lector":
            it = orden[0]
            n = sum(len(ver.get(c) or []) for c in ("tropiezos", "antes_de_tiempo", "sin_sustento"))
            try:
                fac = int(ver.get("facilidad"))
            except (TypeError, ValueError):
                invalidos += 1
                continue
            lector[it].append((1000 * n / max(items[it]["palabras"], 1), fac))
            lector_txt[it].append(ver)
            continue
        n = len(orden)
        if tipo == "primera":
            try:
                rk = [int(x) for x in ver.get("orden", [])]
            except (TypeError, ValueError):
                invalidos += 1
                continue
            if sorted(rk) != list(range(1, n + 1)):
                invalidos += 1
                continue
            posicion = {orden[x - 1]: i for i, x in enumerate(rk)}
            try:
                d = int(ver.get("dudosa", 0) or 0)
            except (TypeError, ValueError):
                d = 0
            senalado = orden[d - 1] if 1 <= d <= n else None
            extra = None
        else:
            letras = LETRAS[:n]
            rk = re.sub(r"[^A-H]", "", str(ver.get("orden", "")).upper())
            if sorted(rk) != list(letras):
                invalidos += 1
                continue
            posicion = {orden[letras.index(x)]: i for i, x in enumerate(rk)}
            r = str(ver.get("reescribir", "none")).strip().upper()[:1]
            senalado = orden[letras.index(r)] if r in letras else None
            a = str(ver.get("ajeno", "none")).strip().upper()[:1]
            extra = orden[letras.index(a)] if a in letras else None
        for it, i in posicion.items():
            es_cand = it.startswith("cand:")
            if not es_cand and grupo != "nula":
                distractor[tipo][it].append(i / (n - 1))
                flag_d[tipo][it].append(1 if senalado == it else 0)
            if es_cand or grupo == "nula":
                perc[tipo][it].append(i / (n - 1))
                flag[tipo][it].append(1 if senalado == it else 0)
                if tipo != "primera":
                    ajeno[tipo][it].append(1 if extra == it else 0)
            if es_cand and (i == n - 1 or senalado == it):
                motivos[(tipo, it)].append(f"[{v.get('modelo', '?')}] {ver.get('motivo', '')}")
    cands = sorted({i for t in clave.values() for i in t["orden"] if i.startswith("cand:")})
    reales = sorted(i for i in items if i.startswith("real:"))
    lineas = ["# Informe del jurado", "",
              f"Veredictos leídos {len(vs)}, inválidos {invalidos}. Regla fijada antes de ver los veredictos "
              "(ver el encabezado de `jurado.py`).", ""]
    umbral = {}
    sin_nulas = []
    for tipo in ("resumen", "introduccion", "primera", "apertura"):
        mp = [statistics.mean(perc[tipo][r]) for r in reales if perc[tipo][r]]
        mf = [statistics.mean(flag[tipo][r]) for r in reales if flag[tipo][r]]
        if not mp and distractor[tipo]:
            # Sin rondas nulas, la referencia son los publicados de los grupos con candidato. Es más indulgente con el
            # candidato, porque cada publicado compite también contra él, y se declara en el informe.
            mp = [statistics.mean(v) for v in distractor[tipo].values()]
            mf = [statistics.mean(v) for v in flag_d[tipo].values()]
            sin_nulas.append(tipo)
        umbral[tipo] = (cuantil(mp, 0.75), cuantil(mf, 0.75), statistics.median(mp) if mp else float("nan"))
    dens = [statistics.mean(x[0] for x in lector[r]) for r in reales if lector[r]]
    facs = [statistics.mean(x[1] for x in lector[r]) for r in reales if lector[r]]
    umbral["lector"] = (cuantil(dens, 0.75), cuantil(facs, 0.25), statistics.median(dens) if dens else float("nan"))
    lineas += ["## Referencia de los publicados", "",
               "| Tarea | Mediana | Umbral Q75 del percentil | Umbral Q75 de señalados | Ajeno, mediana y Q75 |",
               "| --- | --- | --- | --- | --- |"]
    for tipo in ("resumen", "introduccion", "primera", "apertura"):
        u = umbral[tipo]
        ma = [statistics.mean(ajeno[tipo][r]) for r in reales if ajeno[tipo][r]]
        aj = f"{statistics.median(ma):.2f} y {cuantil(ma, 0.75):.2f}" if ma else "no aplica"
        nota = " (sin rondas nulas, referencia de los grupos con candidato)" if tipo in sin_nulas else ""
        lineas.append(f"| {tipo}{nota} | {u[2]:.2f} | {u[0]:.2f} | {u[1]:.2f} | {aj} |")
    u = umbral["lector"]
    lineas += ["", f"Lector en frío: mediana de tropiezos por mil palabras {u[2]:.1f}, umbral Q75 {u[0]:.1f}, "
               f"umbral Q25 de facilidad {u[1]:.2f}.", ""]
    lineas += ["## Candidatos", "",
               "Percentil 0 es el mejor y 1 el peor. Entre paréntesis, la cantidad de juicios.", "",
               "| Candidato | Resumen | Introducción | Primera oración | Lector | Apertura | Veredicto |",
               "| --- | --- | --- | --- | --- | --- | --- |"]
    resultado = {}
    for c in cands:
        celdas, pasa_todo = [], True
        for tipo in ("resumen", "introduccion", "primera", "lector", "apertura"):
            cuenta = tipo in tipos_regla
            if tipo == "lector":
                if not lector[c]:
                    texto_celda, ok = "sin datos", False
                elif umbral["lector"][0] != umbral["lector"][0]:
                    texto_celda, ok = "sin referencia", False
                else:
                    d = statistics.mean(x[0] for x in lector[c])
                    fa = statistics.mean(x[1] for x in lector[c])
                    ok = d <= umbral["lector"][0] and fa >= umbral["lector"][1]
                    texto_celda = f"{'pasa' if ok else 'NO'} {d:.1f}/mil, facilidad {fa:.1f} ({len(lector[c])})"
            else:
                p, f = perc[tipo][c], flag[tipo][c]
                if not p:
                    texto_celda, ok = "sin datos", False
                else:
                    mp, mf = statistics.mean(p), statistics.mean(f)
                    aj = f", ajeno {statistics.mean(ajeno[tipo][c]):.2f}" if ajeno[tipo][c] else ""
                    if umbral[tipo][0] != umbral[tipo][0]:
                        texto_celda, ok = f"sin referencia {mp:.2f}, señalado {mf:.2f}{aj} ({len(p)})", False
                    else:
                        # La apertura tiene que quedar en la mitad mejor, porque es lo que el lector ve primero.
                        tope = umbral[tipo][2] if tipo == "apertura" else umbral[tipo][0]
                        ok = mp <= tope and mf <= umbral[tipo][1]
                        texto_celda = f"{'pasa' if ok else 'NO'} {mp:.2f}, señalado {mf:.2f}{aj} ({len(p)})"
            if cuenta:
                pasa_todo &= ok
            else:
                texto_celda = f"({texto_celda}, no cuenta)" if texto_celda != "sin datos" else "no cuenta"
            celdas.append(texto_celda)
        resultado[c] = pasa_todo
        lineas.append(f"| {c.split(':', 1)[1]} | " + " | ".join(celdas) + f" | {'PASA' if pasa_todo else 'NO PASA'} |")
    lineas += ["", "## Publicados que no pasarían", ""]
    for r in reales:
        malos = []
        for tipo in ("resumen", "introduccion", "primera", "apertura"):
            if perc[tipo][r] and (statistics.mean(perc[tipo][r]) > umbral[tipo][0]
                                  or statistics.mean(flag[tipo][r]) > umbral[tipo][1]):
                malos.append(tipo)
        if malos:
            lineas.append(f"- {r.split(':', 1)[1]}: {', '.join(malos)}")
    lineas += ["", "## Por qué quedaron últimos o señalados", ""]
    for c in cands:
        lineas.append(f"### {c.split(':', 1)[1]}")
        for tipo in ("resumen", "introduccion", "primera", "apertura"):
            for m in motivos[(tipo, c)]:
                lineas.append(f"- {tipo}: {m}")
        for ver in lector_txt[c]:
            for t in (ver.get("tropiezos") or [])[:6]:
                if isinstance(t, dict):
                    lineas.append(f"- lector: «{t.get('cita', '')}» {t.get('motivo', '')}")
        lineas.append("")
    (ronda / "informe.md").write_text("\n".join(lineas), encoding="utf-8")
    (ronda / "resultado.json").write_text(json.dumps(resultado, indent=1), encoding="utf-8")
    print("\n".join(lineas[:40]))


def diario(args):
    """Pasa a veredictos.jsonl el diario de un workflow cuyos agentes se rotularon «tarea|modelo»."""
    rotulo, n = {}, 0
    with open(args.salida, "a", encoding="utf-8") as out:
        for ruta in args.diarios:
            for linea in Path(ruta).read_text(encoding="utf-8").splitlines():
                d = json.loads(linea)
                if d.get("type") == "started":
                    rotulo[d["agentId"]] = d.get("label", "")
                elif d.get("type") == "result" and isinstance(d.get("result"), dict):
                    tarea, _, modelo = rotulo.get(d["agentId"], "").partition("|")
                    if tarea:
                        out.write(json.dumps({"tarea": tarea, "modelo": modelo, "veredicto": d["result"]},
                                             ensure_ascii=False) + "\n")
                        n += 1
    print(f"{n} veredictos agregados a {args.salida}")


NUMERO = re.compile(r"(?<![A-Za-z])[-−]?\d+(?:[.,]\d+)?\s?%?")
PRIMERA_PERSONA = re.compile(r"\b(we|our|this paper|this work|this study)\b", re.I)


def medir(item):
    ors = oraciones(item["resumen"])
    nums = [len(NUMERO.findall(o)) for o in ors]
    yo = next((i + 1 for i, o in enumerate(ors) if PRIMERA_PERSONA.search(o)), 99)
    return {"cifras en el resumen": sum(nums), "oraciones con cifra (fracción)": sum(1 for x in nums if x) / len(ors),
            "cifras en la primera oración": nums[0], "palabras de la primera oración": len(ors[0].split()),
            "oración donde entra «we» o «this paper»": yo,
            "palabras por oración": statistics.mean(len(o.split()) for o in ors)}


def rasgos(args):
    """Compara rasgos medibles del resumen con los del corpus publicado. Avisa lo que cae fuera del 90 % del corpus."""
    reales = cargar_reales(args.corpus)
    tabla = defaultdict(list)
    for it in reales.values():
        for k, v in medir(it).items():
            tabla[k].append(v)
    fuera = 0
    for f in args.candidatos:
        c = json.loads(Path(f).read_text(encoding="utf-8"))
        print(f"## {c['id']}")
        for k, v in medir(c).items():
            lo, hi = cuantil(tabla[k], 0.05), cuantil(tabla[k], 0.95)
            marca = "" if lo <= v <= hi else "   << fuera de lo publicado"
            fuera += bool(marca)
            print(f"{k}: {v:.2f} (publicados, mediana {statistics.median(tabla[k]):.2f}, del 5 al 95 % entre "
                  f"{lo:.2f} y {hi:.2f}){marca}")
    print(f"{len(reales)} artículos publicados de referencia")
    sys.exit(1 if fuera else 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    j = sub.add_parser("diario")
    j.add_argument("diarios", nargs="+")
    j.add_argument("--salida", required=True)
    e = sub.add_parser("extraer")
    e.add_argument("tex")
    e.add_argument("--id", required=True)
    e.add_argument("--salida", required=True)
    a = sub.add_parser("armar")
    a.add_argument("--reales", required=True)
    a.add_argument("--candidatos", nargs="+", required=True)
    a.add_argument("--salida", required=True)
    a.add_argument("--semilla", default="1")
    a.add_argument("--repeticiones", type=int, default=4)
    a.add_argument("--veces-nula", type=int, default=4)
    a.add_argument("--sin-nulas", action="store_true",
                   help="sin rondas nulas ni lectores de publicados, cuando la referencia ya está juzgada")
    a.add_argument("--tipos", default="resumen,introduccion,primera,lector")
    p = sub.add_parser("puntuar")
    p.add_argument("--ronda", required=True)
    p.add_argument("--veredictos", required=True)
    p.add_argument("--referencia", help="ronda ya juzgada de la que se toman las rondas nulas y sus veredictos")
    p.add_argument("--modelo", help="usar solo los veredictos de este modelo, por ejemplo opus")
    p.add_argument("--tipos", default="resumen,introduccion,primera,lector", help="tareas que deciden el veredicto")
    r = sub.add_parser("rasgos")
    r.add_argument("--corpus", required=True)
    r.add_argument("--candidatos", nargs="+", required=True)
    args = ap.parse_args()
    {"extraer": extraer, "armar": armar, "puntuar": puntuar, "diario": diario, "rasgos": rasgos}[args.cmd](args)


if __name__ == "__main__":
    main()
