"""Control mecánico de fidelidad entre un texto original y su versión revisada.

Uso:
    python -I fidelidad.py original.txt revisado.txt [--json]

Compara lo que se puede comparar sin entender el texto: cifras, fechas, citas
textuales, direcciones, código, siglas, nombres propios, negaciones, condiciones
y verbos de obligación. Es un detector parcial. Dos textos pueden pasar este
control y decir cosas distintas, porque la relación entre las afirmaciones
(causa, orden, quién hace qué) no se ve en una lista de palabras. Por eso la
skill pide además la comparación de afirmaciones que hace quien revisa.

Sale con código 1 si falta o sobra algo de los grupos que no admiten cambio
(cifras, citas textuales, direcciones y código), y con 0 si no. Los demás
grupos se informan como avisos para leer.

Solo usa la biblioteca estándar. Funciona con textos en español y en inglés.
"""
import json
import re
import sys
import unicodedata
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

NEGACIONES = {
    "es": ["no", "ni", "nunca", "jamás", "tampoco", "sin", "nadie", "nada",
           "ningún", "ninguno", "ninguna", "ningunos", "ningunas"],
    "en": ["not", "no", "never", "neither", "nor", "none", "nobody", "nothing",
           "without", "cannot"],
}
CONDICIONES = {
    "es": ["si", "salvo", "excepto", "solo", "sólo", "solamente", "únicamente",
           "a menos que", "siempre que", "a condición de", "en caso de",
           "mientras", "cuando", "hasta", "aunque", "al menos", "como máximo",
           "como mínimo", "a lo sumo", "por lo menos"],
    "en": ["if", "unless", "except", "only", "provided that", "as long as",
           "in case", "until", "when", "although", "at least", "at most",
           "no more than", "no less than", "up to"],
}
OBLIGACION = {
    "es": [r"deb\w+", r"tien\w* que", r"ten\w+ que", r"hay que", r"pued\w+",
           r"pod\w+", r"prohib\w+", r"oblig\w+", r"requier\w+", r"exig\w+",
           r"permit\w+", r"corresponde\w*"],
    "en": [r"must", r"shall", r"should", r"may", r"might", r"can", r"could",
           r"need\w* to", r"ha\w+ to", r"required", r"prohibit\w*", r"allow\w*",
           r"forbid\w*"],
}
CUANTIFICADORES = {
    "es": ["todos", "todas", "todo", "toda", "cada", "algunos", "algunas",
           "algún", "varios", "varias", "muchos", "muchas", "pocos", "pocas",
           "la mayoría", "siempre", "a veces", "casi", "apenas", "más de",
           "menos de", "cerca de", "aproximadamente", "unos", "unas"],
    "en": ["all", "every", "each", "some", "several", "many", "few", "most",
           "always", "sometimes", "often", "rarely", "almost", "nearly",
           "about", "approximately", "more than", "less than", "fewer than",
           "roughly"],
}
NUMEROS_PALABRA = {
    "es": ["cero", "dos", "tres", "cuatro", "cinco", "seis",
           "siete", "ocho", "nueve", "diez", "once", "doce", "quince", "veinte",
           "treinta", "cuarenta", "cincuenta", "cien", "ciento", "mil",
           "millón", "millones", "mitad", "tercio", "cuarto", "doble", "triple",
           "primero", "primera", "segundo", "segunda", "tercero", "tercera"],
    "en": ["zero", "two", "three", "four", "five", "six", "seven",
           "eight", "nine", "ten", "eleven", "twelve", "fifteen", "twenty",
           "thirty", "forty", "fifty", "hundred", "thousand", "million",
           "billion", "half", "third", "quarter", "double", "twice", "triple",
           "first", "second"],
}


PALABRAS_DE_INICIO = set("""el la los las un una unos unas en por para con sin de del al a y o pero si no se
su sus este esta estos estas ese esa eso esto como cuando donde que quien cada todo toda todos todas según desde hasta
the a an in on at for with without of to and or but if not this that these those each every all as when where it its
our your their we you they he she there here from by""".split())


def idioma(texto):
    """Adivina es o en por palabras frecuentes."""
    p = re.findall(r"[a-záéíóúñü]+", texto.lower())
    c = Counter(p)
    es = sum(c[w] for w in ("el", "la", "de", "que", "los", "las", "en", "y", "por", "para", "con", "una"))
    en = sum(c[w] for w in ("the", "of", "and", "to", "in", "is", "that", "for", "with", "are", "this"))
    return "es" if es >= en else "en"


def normaliza_numero(s):
    """Lleva 1.234,5 y 1,234.5 a una forma común. Devuelve la cadena canónica."""
    s = s.replace(" ", "").replace(" ", "").replace("−", "-")
    pct = s.endswith("%")
    s = s.rstrip("%")
    signo = "-" if s.startswith("-") else ""
    s = s.lstrip("+-")
    if "," in s and "." in s:
        dec = "," if s.rfind(",") > s.rfind(".") else "."
        mil = "." if dec == "," else ","
        s = s.replace(mil, "").replace(dec, ".")
    elif "," in s or "." in s:
        sep = "," if "," in s else "."
        partes = s.split(sep)
        if len(partes) > 2 or (len(partes) == 2 and len(partes[1]) == 3 and len(partes[0]) <= 3 and partes[0] != "0"):
            s = "".join(partes)  # separador de miles
        else:
            s = s.replace(sep, ".")
    if "." in s:
        s = s.rstrip("0").rstrip(".") or "0"
    s = s.lstrip("0") or "0"
    if s.startswith("."):
        s = "0" + s
    return signo + s + ("%" if pct else "")


def cuenta_frases(texto, frases):
    bajo = texto.lower()
    c = Counter()
    for f in frases:
        n = len(re.findall(r"(?<![\wáéíóúñü])" + re.escape(f) + r"(?![\wáéíóúñü])", bajo))
        if n:
            c[f] = n
    return c


def cuenta_patrones(texto, patrones):
    bajo = texto.lower()
    c = Counter()
    for p in patrones:
        for m in re.findall(r"(?<![\wáéíóúñü])(?:" + p + r")(?![\wáéíóúñü])", bajo):
            c[m] += 1
    return c


def extrae(texto, idi):
    d = {}
    # Lo que no admite cambio.
    codigo = re.findall(r"`[^`\n]+`", texto)
    urls = re.findall(r"(?:https?://|www\.)[^\s)>\]»\"”]+", texto)
    correos = re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", texto)
    sin = texto
    for x in codigo + urls + correos:
        sin = sin.replace(x, " ")
    # Los numerales y letras que encabezan un ítem de lista no son cifras del texto.
    sin = re.sub(r"(?m)^[ \t]*(?:[-*•#>]+[ \t]*)?(?:\d{1,2}|[a-zA-Z])[.)][ \t]", " ", sin)
    sin = sin.replace("sólo", "solo").replace("Sólo", "Solo")
    citas = re.findall(r"«([^»]{3,})»|“([^”]{3,})”|\"([^\"\n]{3,})\"", sin)
    citas = [" ".join(next(g for g in c if g).split()) for c in citas]
    nums = re.findall(r"(?<![\w.,])[-−+]?\d[\d., ]*\d\s?%|(?<![\w.,])[-−+]?\d\s?%|(?<![\w.,])[-−+]?\d[\d.,]*\d|(?<![\w.,])[-−+]?\d", sin)
    d["cifras"] = Counter(normaliza_numero(n) for n in nums)
    d["citas textuales"] = Counter(citas)
    d["direcciones y código"] = Counter([u.rstrip(".,;:") for u in urls] + correos + codigo)
    # Lo que se informa como aviso.
    d["siglas"] = Counter(re.findall(r"\b[A-ZÁÉÍÓÚÑ]{2,}[0-9]*\b", sin))
    propios = []
    for m in re.finditer(r"[A-ZÁÉÍÓÚÑ][\wáéíóúñü]+(?: (?:de |del |de la |of |the )?[A-ZÁÉÍÓÚÑ][\wáéíóúñü]+)*", sin):
        nombre = m.group(0)
        inicio = re.search(r"(?:^|[.!?:\n])[\s\-*•#>|«“\"(]*$", sin[max(0, m.start() - 8):m.start()]) is not None
        if inicio:
            # La mayúscula de comienzo de oración no dice nada. Se saca la primera
            # palabra si es una palabra común, y lo que queda vale si sigue en mayúscula.
            primera, _, resto = nombre.partition(" ")
            if primera.lower() in PALABRAS_DE_INICIO or not resto:
                nombre = resto
        if nombre and not nombre.isupper():
            propios.append(nombre)
    d["nombres propios"] = Counter(propios)
    d["números en palabras"] = cuenta_frases(sin, NUMEROS_PALABRA[idi])
    d["negaciones"] = cuenta_frases(sin, NEGACIONES[idi])
    if idi == "en":
        d["negaciones"]["n't"] = len(re.findall(r"n['’]t\b", sin.lower()))
        d["negaciones"] = +d["negaciones"]
    d["condiciones y límites"] = cuenta_frases(sin, CONDICIONES[idi])
    d["obligación y permiso"] = cuenta_patrones(sin, OBLIGACION[idi])
    d["cuantificadores"] = cuenta_frases(sin, CUANTIFICADORES[idi])
    return d


def sin_tildes(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def compara(a, b):
    falta = {k: n - b.get(k, 0) for k, n in a.items() if n > b.get(k, 0)}
    sobra = {k: n - a.get(k, 0) for k, n in b.items() if n > a.get(k, 0)}
    return falta, sobra


ESTRICTOS = ("cifras", "citas textuales", "direcciones y código")


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 2:
        print(__doc__)
        return 2
    orig = open(args[0], encoding="utf-8").read()
    rev = open(args[1], encoding="utf-8").read()
    idi_o, idi_r = idioma(orig), idioma(rev)
    eo, er = extrae(orig, idi_o), extrae(rev, idi_r)
    traduccion = idi_o != idi_r
    informe = {"idioma_original": idi_o, "idioma_revisado": idi_r, "grupos": {}}
    falla = False
    for g in eo:
        if traduccion and g not in ESTRICTOS and g != "siglas":
            continue  # las listas de palabras no se comparan entre idiomas
        falta, sobra = compara(eo[g], er[g])
        if g == "cifras":
            # Cuenta la presencia y no las veces. Repetir una cifra en un resumen no es un error.
            falta = {k: 1 for k in eo[g] if k not in er[g]}
            sobra = {k: 1 for k in er[g] if k not in eo[g]}
        if g in ("citas textuales", "direcciones y código"):
            # Vale como presente si el contenido está tal cual en el otro texto, con o sin comillas.
            def plano(t):
                return " ".join(t.replace("`", "").split())
            po_, pr_ = plano(orig), plano(rev)
            falta = {k: 1 for k in eo[g] if plano(k) not in pr_}
            sobra = {k: 1 for k in er[g] if plano(k) not in po_}
        if g == "nombres propios":
            # «María Pérez» y «Firmó María Pérez» son el mismo nombre para este control.
            def presente(n, otros):
                return any(n in o or o in n for o in otros)
            falta = {k: v for k, v in falta.items() if not presente(k, er[g])}
            sobra = {k: v for k, v in sobra.items() if not presente(k, eo[g])}
        if g == "citas textuales" and traduccion:
            falta, sobra = {}, {}
        if g in ("negaciones", "condiciones y límites", "obligación y permiso", "cuantificadores"):
            total_o, total_r = sum(eo[g].values()), sum(er[g].values())
            informe["grupos"][g] = {"original": total_o, "revisado": total_r, "falta": falta, "sobra": sobra}
        else:
            informe["grupos"][g] = {"falta": falta, "sobra": sobra}
        if g in ESTRICTOS and (falta or sobra):
            falla = True
    informe["resultado"] = "REVISAR" if falla else "sin diferencias en cifras, citas, direcciones ni código"
    po, pr = len(orig.split()), len(rev.split())
    informe["palabras"] = {"original": po, "revisado": pr}
    if "--json" in argv:
        print(json.dumps(informe, ensure_ascii=False, indent=1))
        return 1 if falla else 0
    print(f"Idioma  original {idi_o}, revisado {idi_r}.  Palabras  {po} y {pr}.")
    if traduccion:
        print("Los textos están en idiomas distintos. Solo se comparan cifras, direcciones, código y siglas.")
    for g, v in informe["grupos"].items():
        if not (v["falta"] or v["sobra"]):
            continue
        marca = "FALTA O SOBRA" if g in ESTRICTOS else "aviso"
        cab = f"[{marca}] {g}"
        if "original" in v:
            cab += f"  ({v['original']} en el original, {v['revisado']} en el revisado)"
        print(cab)
        if v["falta"]:
            print("   solo en el original  " + ", ".join(f"{k} ×{n}" if n > 1 else k for k, n in sorted(v["falta"].items())))
        if v["sobra"]:
            print("   solo en el revisado  " + ", ".join(f"{k} ×{n}" if n > 1 else k for k, n in sorted(v["sobra"].items())))
    print(informe["resultado"] + ".")
    if not falla:
        print("Este control no ve relaciones entre afirmaciones. Falta la comparación de afirmaciones.")
    return 1 if falla else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
