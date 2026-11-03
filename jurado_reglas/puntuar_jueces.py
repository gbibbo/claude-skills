"""Aplica la regla de docs/PRUEBA_skill_20261103.md a los veredictos de los tres jueces.

veredicto_<k>.json es el JSON de cada juez y clave.json dice qué brazo es X y cuál Y. La cuenta
primaria incluye los casos marcados como dudosos y la secundaria los excluye."""
import json
import sys
from pathlib import Path

D = Path(sys.argv[1])
clave = json.loads((D / "clave.json").read_text(encoding="utf-8"))
MEDIDAS = ("repeticiones", "no_autocontenidos")
cuentas = {}
pref = {}
for k in (1, 2, 3):
    v = json.loads((D / f"veredicto_{k}.json").read_text(encoding="utf-8"))
    c = clave[f"juez_{k}"]
    for xy in ("X", "Y"):
        arm = c[xy]
        for m in MEDIDAS:
            casos = v[xy][m]
            cuentas[(k, arm, m, "todos")] = len(casos)
            cuentas[(k, arm, m, "sin_dudosos")] = sum(1 for x in casos if not x.get("dudoso"))
    p = v["preferido"]
    pref[k] = c[p] if p in ("X", "Y") else "empate"

res = {}
for modo in ("todos", "sin_dudosos"):
    r = {}
    for m in MEDIDAS:
        a = [cuentas[(k, "A", m, modo)] for k in (1, 2, 3)]
        b = [cuentas[(k, "B", m, modo)] for k in (1, 2, 3)]
        menos_b = sum(1 for x, y in zip(a, b) if y < x)
        r[m] = {"A": a, "B": b, "media_A": sum(a) / 3, "media_B": sum(b) / 3,
                "jueces_con_menos_en_B": menos_b,
                "B_mejora": bool(sum(b) < sum(a) and menos_b >= 2)}
    mejoras = sum(r[m]["B_mejora"] for m in MEDIDAS)
    peor = sum(1 for p in pref.values() if p == "A")
    r["preferencia"] = pref
    r["veredicto"] = ("B mejora" if mejoras == 2 and peor < 2 else
                      "mejora parcial" if mejoras == 1 else "no muestra mejora" if mejoras == 0 else
                      "B mejora en las dos medidas pero los jueces prefieren A")
    res[modo] = r
(D / "resultado.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
print(json.dumps(res, indent=1, ensure_ascii=False))
