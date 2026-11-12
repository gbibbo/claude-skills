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
grupos se informan como avisos para leer. Una cifra que sobra y nombra un ítem
numerado, o que sale de una cuenta con cifras del original, se avisa y no hace
fallar. Una cifra que falta hace fallar siempre.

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
           r"need\w* to", r"ha(?:s|ve|d|ving) to", r"required", r"prohibit\w*",
           r"allow(?:s|ed|ing)?", r"forbid\w*"],
}
# Lo que se parece a un verbo de obligación y no lo es. Se borra antes de contar.
NO_ES_OBLIGACION = {
    "es": [r"\bse deb\w+ a\b", r"\bdebid[oa]s? a\b", r"\bpoder(?:es)? (?:ejecutivo|legislativo|judicial)\b"],
    "en": [r"\ballowed amounts?\b"],
}
# El mes de mayo en inglés no es un permiso. Se mira antes de pasar a minúsculas.
MES_MAY = r"\b\d{1,2}(?:st|nd|rd|th)? May\b|\bMay \d{1,2}\b"
# Para que «seis» y «6» cuenten como la misma cifra. Sin «uno» ni «one», que casi siempre son artículos,
# ni «segundo» ni «second», que también son unidades de tiempo.
VALOR_PALABRA = {
    "es": {"cero": "0", "primero": "1", "primera": "1", "dos": "2", "tres": "3", "cuatro": "4",
           "cinco": "5", "seis": "6", "siete": "7", "ocho": "8", "nueve": "9", "diez": "10",
           "once": "11", "doce": "12", "trece": "13", "catorce": "14", "quince": "15",
           "dieciséis": "16", "diecisiete": "17", "dieciocho": "18", "diecinueve": "19",
           "veinte": "20", "treinta": "30", "cuarenta": "40", "cincuenta": "50", "cien": "100",
           "mil": "1000"},
    "en": {"zero": "0", "first": "1", "two": "2", "three": "3", "four": "4", "five": "5",
           "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10", "eleven": "11",
           "twelve": "12", "thirteen": "13", "fourteen": "14", "fifteen": "15", "sixteen": "16",
           "seventeen": "17", "eighteen": "18", "nineteen": "19", "twenty": "20", "thirty": "30",
           "forty": "40", "fifty": "50", "hundred": "100", "thousand": "1000"},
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
our your their we you they he she there here from by see""".split())
# Una palabra común escrita en mayúsculas («NO», «DE») no es una sigla.
NO_SIGLAS = PALABRAS_DE_INICIO | {w for ws in NEGACIONES.values() for w in ws} | {
    w for ws in CONDICIONES.values() for w in ws if " " not in w} | {
    "es", "son", "ha", "han", "is", "are", "was", "be", "y", "e", "u", "ni", "nor", "yes", "sí"}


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


CODIGO_FUERTE = re.compile(r"\w\(|\)\s*:?\s*$|[={}\[\]]|->|^\$\s|(?:^|\s)--?\w|\.\w+\(|"
                           r"^(?:import|from|def|class|return|await|async|git|python|pip|cd|ls|npm)\b")


def parece_codigo(s):
    """Si una línea sangrada es código y no un párrafo sangrado (una licencia, un manual)."""
    if CODIGO_FUERTE.search(s):
        return True
    palabras = re.findall(r"[^\W\d_]+", s.lower())
    funcionales = sum(p in NO_SIGLAS for p in palabras)
    if re.search(r"\d", s):
        return funcionales <= 1  # una salida de programa («started at 17:13:52»)
    return funcionales == 0 and len(palabras) <= 4 and not s.endswith(".")


def lineas_de_codigo(texto):
    """Las líneas de un bloque de código, sin sangría y sin comentarios.

    Cuenta como bloque lo que va entre tres acentos graves, las líneas de una sesión
    interactiva (>>> y ...) y las líneas con cuatro espacios o un tabulador al comienzo
    que parecen código. Un párrafo sangrado no cuenta. Los comentarios son prosa para
    el lector y se pueden traducir, así que no entran en la comparación.
    """
    lineas, dentro = [], False
    for linea in texto.splitlines():
        s = linea.strip()
        if s.startswith("```"):
            dentro = not dentro
            continue
        es_codigo = dentro or (
            re.match(r"(?: {4,}|\t)", linea) and not re.match(r"[-*•]\s|\d{1,2}[.)]\s|[a-z][.)]\s", s)
            and parece_codigo(s)
        ) or re.match(r"(?:>>>|\.\.\.)(?:\s|$)", s)
        if not es_codigo:
            continue
        s = re.sub(r"^(?:>>>|\.\.\.)\s?", "", s)
        if s.startswith("#") or s.startswith("//"):
            continue
        s = re.sub(r"\s+#\s.*$", "", s).strip()
        if s:
            lineas.append(s)
    return lineas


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
    # Se guardan, porque otra versión puede nombrar ese ítem («el apartado 3»).
    marca_item = r"(?m)^[ \t]*(?:[-*•#>]+[ \t]*)?(?:\d{1,2}|[a-zA-Z])[.)][ \t]"
    d["_numerales"] = {re.sub(r"\D", "", m) for m in re.findall(marca_item, sin) if re.search(r"\d", m)}
    sin = re.sub(marca_item, " ", sin)
    sin = sin.replace("sólo", "solo").replace("Sólo", "Solo")
    citas = re.findall(r"«([^»]{3,})»|“([^”]{3,})”|\"([^\"\n]{3,})\"", sin)
    citas = [" ".join(next(g for g in c if g).split()) for c in citas]
    nums = re.findall(r"(?<![\w.,])[-−+]?\d[\d., ]*\d\s?%|(?<![\w.,])[-−+]?\d\s?%|(?<![\w.,])[-−+]?\d[\d.,]*\d|(?<![\w.,])[-−+]?\d", sin)
    d["cifras"] = Counter(normaliza_numero(n) for n in nums)
    d["citas textuales"] = Counter(citas)
    d["direcciones y código"] = Counter([u.rstrip(".,;:") for u in urls] + [c.rstrip(".,;:") for c in correos]
                                        + codigo + lineas_de_codigo(texto))
    d["_palabras_valor"] = {v for w, v in VALOR_PALABRA[idi].items()
                            if re.search(r"(?<![\wáéíóúñü])" + w + r"(?![\wáéíóúñü])", sin.lower())}
    # Lo que se informa como aviso.
    # Tres o más palabras seguidas en mayúsculas son un título o una fórmula, no siglas.
    sin_frases = re.sub(r"\b[A-ZÁÉÍÓÚÑ-]+(?:[ \t]+[A-ZÁÉÍÓÚÑ-]+){2,}\b", " ", sin)
    d["siglas"] = Counter(s for s in re.findall(r"\b[A-ZÁÉÍÓÚÑ]{2,}[0-9]*\b", sin_frases)
                          if s.lower() not in NO_SIGLAS)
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
    sin_ob = re.sub(MES_MAY, " ", sin) if idi == "en" else sin
    for p in NO_ES_OBLIGACION[idi]:
        sin_ob = re.sub(p, " ", sin_ob, flags=re.IGNORECASE)
    d["obligación y permiso"] = cuenta_patrones(sin_ob, OBLIGACION[idi])
    d["cuantificadores"] = cuenta_frases(sin, CUANTIFICADORES[idi])
    return d


def sin_tildes(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def compara(a, b):
    falta = {k: n - b.get(k, 0) for k, n in a.items() if n > b.get(k, 0)}
    sobra = {k: n - a.get(k, 0) for k, n in b.items() if n > a.get(k, 0)}
    return falta, sobra


ESTRICTOS = ("cifras", "citas textuales", "direcciones y código")


def _valor(k):
    try:
        return float(k.rstrip("%"))
    except ValueError:
        return None


def calculo(k, cifras_origen):
    """Si la cifra k sale de operar con dos cifras del origen, devuelve la cuenta. Si no, None.

    Sirve para que una cifra bien calculada desde la fuente (un total con descuento, lo que
    queda de un pedido) se informe como cuenta para verificar y no como cifra inventada.
    Con muchas cifras en el origen casi cualquier número chico sale de alguna cuenta, así que
    no se buscan cuentas para enteros menores que 20 ni para años. Entre las cuentas posibles
    se da la de operandos más grandes, que es la menos casual. Puede seguir siendo casualidad,
    y por eso se avisa para verificar.
    """
    x = _valor(k)
    if x is None or k.endswith("%") or (x.is_integer() and (abs(x) < 20 or 1900 <= x <= 2100)):
        return None
    valores = sorted({v for c in cifras_origen if not c.endswith("%") and (v := _valor(c)) is not None})
    pcts = sorted({v for c in cifras_origen if c.endswith("%") and (v := _valor(c)) is not None})

    def cerca(r):
        return r is not None and abs(r - x) <= max(0.005, 1e-6 * abs(x))

    def f(v):
        return f"{v:g}"
    # Cada candidata lleva su prioridad. Primero un descuento o un recargo, después una suma o
    # una resta, después un producto o un cociente, y al final un porcentaje suelto. Dentro de
    # cada tipo, la de operandos más grandes.
    candidatas = []
    for a in valores:
        for b in valores:
            if a == b:
                continue
            for op, r, tipo in (("+", a + b, 1), ("-", a - b, 1), ("×", a * b, 2), ("/", a / b if b else None, 2)):
                if op in "+×" and a > b:
                    continue  # la suma y el producto se dan una sola vez
                if cerca(r):
                    candidatas.append((tipo, -min(abs(a), abs(b)), f"{f(a)} {op} {f(b)}"))
        for p in pcts:
            for texto, r, tipo in (("menos el", a * (1 - p / 100), 0), ("más el", a * (1 + p / 100), 0), ("de", a * p / 100, 3)):
                if cerca(r):
                    candidatas.append((tipo, -abs(a), f"{f(p)} % de {f(a)}" if texto == "de" else f"{f(a)} {texto} {f(p)} %"))
    if not candidatas:
        return None
    candidatas = sorted(set(candidatas))
    return candidatas[0][2] + (f" (o {candidatas[1][2]})" if len(candidatas) > 1 else "")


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
    avisos_cifras = {}
    for g in eo:
        if g.startswith("_"):
            continue
        if traduccion and g not in ESTRICTOS and g != "siglas":
            continue  # las listas de palabras no se comparan entre idiomas
        falta, sobra = compara(eo[g], er[g])
        if g == "cifras":
            # Cuenta la presencia y no las veces. Repetir una cifra en un resumen no es un error.
            # «Seis» y «6» son la misma cifra.
            falta = {k: 1 for k in eo[g] if k not in er[g] and k not in er["_palabras_valor"]}
            sobra = {k: 1 for k in er[g] if k not in eo[g] and k not in eo["_palabras_valor"]}
            # Lo que sobra puede nombrar un ítem numerado («el apartado 3», «la opción 1») o ser
            # una cuenta hecha con cifras del original. Las dos cosas se avisan y no hacen fallar.
            # Lo que falta no se excusa nunca, porque una remisión perdida es un cambio.
            items = {k: 1 for k in sobra if k in eo["_numerales"] | er["_numerales"]}
            cuentas = {}
            for k in sobra:
                if k not in items and (c := calculo(k, eo[g])):
                    cuentas[f"{k} = {c}"] = 1
            sobra = {k: v for k, v in sobra.items() if k not in items and not any(c.startswith(k + " = ") for c in cuentas)}
            if items:
                avisos_cifras["cifras que nombran un ítem numerado"] = {"falta": {}, "sobra": items}
            if cuentas:
                avisos_cifras["cifras que pueden ser cuentas (verificar la cuenta)"] = {"falta": {}, "sobra": cuentas}
        if g == "números en palabras" and not traduccion:
            valores = VALOR_PALABRA[idi_o]
            falta = {k: v for k, v in falta.items() if valores.get(k) not in er["cifras"]}
            sobra = {k: v for k, v in sobra.items() if valores.get(k) not in eo["cifras"]}
        if g in ("citas textuales", "direcciones y código"):
            # Vale como presente si el contenido está tal cual en el otro texto, con o sin comillas.
            # Una barra que escapa un signo («A\...B» en AsciiDoc) no cuenta.
            def plano(t):
                return " ".join(re.sub(r"\\([^\w\s])", r"\1", t.replace("`", "")).split())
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
        if g == "cifras":
            informe["grupos"].update(avisos_cifras)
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
