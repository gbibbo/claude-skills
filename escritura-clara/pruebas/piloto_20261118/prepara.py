"""Arma los cuatro casos de la vuelta extra del 17 de noviembre de 2026 (piloto 4).

Escribe textos/<id>.txt y casos.json. Dos revisiones de textos reales y dos redacciones desde notas.
"""
import html
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
AQUI = pathlib.Path(__file__).resolve().parent
CR = AQUI / "fuentes_crudas"
OUT = AQUI / "textos"
OUT.mkdir(exist_ok=True)
GITDOC = pathlib.Path("C:/Program Files/Git/mingw64/share/doc/git-doc")


def guarda(nombre, texto):
    texto = re.sub(r"\n{3,}", "\n\n", texto).strip() + "\n"
    (OUT / f"{nombre}.txt").write_text(texto, encoding="utf-8")
    print(nombre, len(texto.split()), "palabras")


def html_a_texto(fragmento):
    f = re.sub(r"<blockquote.*?</blockquote>", "", fragmento, flags=re.S)
    f = re.sub(r"<p class=\"(?:bloque|linkSubir|nota_pie)[^\"]*\".*?</p>", "", f, flags=re.S)
    f = re.sub(r"</(?:p|h[1-6]|li|div)>", "\n\n", f)
    f = re.sub(r"<br\s*/?>", "\n", f)
    f = html.unescape(re.sub(r"<[^>]+>", "", f))
    return "\n".join(re.sub(r"[ \t\u00a0]+", " ", l).strip() for l in f.splitlines())


# es_ley. Estatuto de los Trabajadores (España), artículo 48, apartados 4 y 5.
b = (CR / "boe_et_2015.html").read_text(encoding="utf-8")
t = html_a_texto(re.search(r'<div class="bloque" id="a48">(.*?)<div class="bloque"', b, re.S).group(1))
t = re.sub(r"\n{3,}", "\n\n", t)
ini, fin = t.index("4. El nacimiento"), t.index("6. En el supuesto")
guarda("es_ley", "Artículo 48. Suspensión con reserva de puesto de trabajo.\n\n[...]\n\n" + t[ini:fin].strip() + "\n\n[...]")

# en_technical. git-stash, DESCRIPTION, COMMANDS y las opciones -a, -u e --index.
g = (GITDOC / "git-stash.adoc").read_text(encoding="utf-8")
desc = g[g.index("DESCRIPTION\n"):g.index("OPTIONS\n")]
opc = g[g.index("OPTIONS\n"):g.index("`-k`::")]
guarda("en_technical", "git-stash - Stash the changes in a dirty working directory away\n\n" + desc.strip() + "\n\n" + opc.strip() + "\n\n[...]")

# es_correo. Notas de la maestra.
guarda("es_correo", """Notas para un correo de la maestra a las familias de 4.º A
- salida al Planetario Municipal de Montevideo, viernes 4 de diciembre
- salimos de la escuela a las 9:00 en un ómnibus contratado y volvemos a las 12:30, más o menos
- el ómnibus cuesta $ 8.400 y se divide entre los 28 alumnos de la clase, son $ 300 cada uno. la entrada al planetario es gratis para escuelas públicas
- hay que mandar en el cuaderno la autorización firmada (la hoja que va pegada) y los $ 300 en un sobre con el nombre del alumno, hasta el martes 1 de diciembre
- si alguna familia no puede pagar, que hable con la directora. nadie se queda sin ir
- que vengan con túnica, merienda y una botella de agua
- si llueve la salida se hace igual, el planetario es un lugar cerrado
- necesitamos dos madres, padres o abuelos que acompañen. el que pueda, que avise en el cuaderno
- firma: Carolina Méndez, maestra de 4.º A, Escuela N.º 123""")

# en_notice. Notes for a notice to residents.
guarda("en_notice", """Notes for a notice to all residents of Harbour Court about the lift
- the lift will be replaced. it will be out of service from Monday 11 January to Friday 29 January 2027
- the current lift is 31 years old and its spare parts are no longer made. it broke down 7 times this year
- the stairs stay open the whole time
- residents who cannot use the stairs must register with the building manager, Priya Shah, by Friday 18 December, so that help can be arranged
- help available while the lift is out: a porter carries shopping and parcels up to the flat, every day from 8am to 8pm. for medical appointments, a stair-climbing chair with two trained staff, booked at least 24 hours ahead with Priya
- parcels will be kept in the ground-floor post room. large deliveries (furniture, washing machines) should be moved to before 11 January or after 29 January
- the work runs on weekdays from 8am to 5pm. there will be noise
- cost £96,000, paid from the reserve fund. residents will not be charged anything extra
- Priya Shah, building manager, office on the ground floor, weekdays 9am to 5pm, phone 020 7946 0381""")

casos = [
    {"id": "es_ley", "idioma": "es", "modo": "revisar", "tipo": "ley",
     "lector": "un trabajador de una empresa de Valencia que va a ser padre a mediados de marzo. La madre del bebé también trabaja. Quiere saber cuántas semanas de permiso le corresponden a él, cuáles tiene que tomar sí o sí después del nacimiento y si puede guardarse algunas para cuando el bebé tenga unos meses. No es abogado.",
     "origen": "Real Decreto Legislativo 2/2015 (España), Estatuto de los Trabajadores, artículo 48, apartados 4 y 5, texto consolidado del BOE (BOE-A-2015-11430)."},
    {"id": "en_technical", "idioma": "en", "modo": "revisar", "tipo": "tecnico",
     "lector": "a developer who has used git for a year but never git stash. They are halfway through a change on a feature branch that edits two files and adds a new file that git does not track yet. They must switch to main now to fix an urgent bug, without committing the unfinished work, and then get it back.",
     "origen": "git-stash manual page, DESCRIPTION, COMMANDS and part of OPTIONS (Git for Windows documentation, AsciiDoc source)."},
    {"id": "es_correo", "idioma": "es", "modo": "redactar", "tipo": "correo",
     "lector": "las familias de los 28 alumnos de 4.º A de una escuela pública de Montevideo, de todas las edades y niveles de estudio."},
    {"id": "en_notice", "idioma": "en", "modo": "redactar", "tipo": "aviso",
     "lector": "all residents of Harbour Court, a block of 40 flats on six floors, some of them elderly, who will find the notice in their letterbox and on the board in the entrance hall."},
]
(AQUI / "casos.json").write_text(json.dumps(casos, ensure_ascii=False, indent=1), encoding="utf-8")
print("casos.json", len(casos))
