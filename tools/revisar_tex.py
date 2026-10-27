"""Controles mínimos de un .tex sin compilar. Llaves, entornos, referencias y \\todo pendientes.

Uso: python -I revisar_tex.py <articulo.tex>
"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
t = re.sub(r"(?<!\\)%.*", "", open(sys.argv[1], encoding="utf-8").read())
print("llaves abiertas y cerradas:", t.count("{"), t.count("}"))
b = re.findall(r"\\begin\{(\w+\*?)\}", t)
e = re.findall(r"\\end\{(\w+\*?)\}", t)
print("entornos balanceados:", sorted(b) == sorted(e), b)
refs = set(re.findall(r"\\ref\{([^}]*)\}", t))
labels = set(re.findall(r"\\label\{([^}]*)\}", t))
print("referencias sin etiqueta:", refs - labels or "ninguna")
print("todo pendientes:", re.findall(r"\\todo\{([^}]*)\}", t) or "ninguno")
print("caracteres de control:", sorted({hex(ord(c)) for c in t if ord(c) < 32 and c not in "\n\t"}) or "ninguno")
