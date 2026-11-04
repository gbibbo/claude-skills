"""Recalcula desde metricas.csv (tasas por umbral y por grupo) las cifras que cita el artículo.

Uso: python -I verificar_cifras.py <tools/salida/metricas.csv>

Para cada detector toma la tasa de respuestas «speech» en cada grupo y en cada uno de los 21 umbrales,
y de ahí saca el AUROC trapezoidal entre grupos, la BA con voz en vivo como positiva en 0,5 y en el
umbral oráculo, la BA con la TV positiva en su oráculo, la parte de falsas alarmas que cae en
fragmentos de TV y el F1 del clasificador que responde siempre «speech». No usa el bootstrap.
"""
import sys

import pandas as pd

N = {"viva": 1314, "tv": 525, "nada": 107}


def auroc(tpr, fpr):
    pts = sorted(set(zip(fpr, tpr)) | {(0.0, 0.0), (1.0, 1.0)})
    area = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        area += (x1 - x0) * (y0 + y1) / 2
    return area


def main():
    m = pd.read_csv(sys.argv[1])
    g = m[m.etiqueta.str.startswith("grupo_")].copy()
    g["grupo"] = g.etiqueta.map({"grupo_voz_viva": "viva", "grupo_solo_tv": "tv", "grupo_sin_voz": "nada"})
    t = g.pivot_table(index=["modelo", "umbral"], columns="grupo", values="pos_rate").reset_index()
    filas = []
    for mod, d in t.groupby("modelo"):
        d = d.sort_values("umbral")
        tpr = d.viva.values
        fpr_cmf = (d.tv * N["tv"] + d.nada * N["nada"]) / (N["tv"] + N["nada"])
        tpr_cmfv = (d.viva * N["viva"] + d.tv * N["tv"]) / (N["viva"] + N["tv"])
        ba = (tpr + 1 - fpr_cmf.values) / 2
        bav = (tpr_cmfv.values + 1 - d.nada.values) / 2
        i = int(ba.argmax())
        en05 = int((d.umbral.round(2) == 0.5).values.argmax())
        fa_tv = d.tv.values[i] * N["tv"]
        fa_nada = d.nada.values[i] * N["nada"]
        filas.append({
            "modelo": mod,
            "auroc_LB": auroc(tpr, d.nada.values),
            "auroc_LTV": auroc(tpr, d.tv.values),
            "auroc_TVB": auroc(d.tv.values, d.nada.values),
            "ba05": ba[en05] * 100, "ba_or": ba[i] * 100, "u_or": d.umbral.values[i],
            "ba_or_tvpos": bav.max() * 100,
            "tpr_or": tpr[i] * 100, "fa_B_or": d.nada.values[i] * 100, "fa_TV_or": d.tv.values[i] * 100,
            "frac_fa_tv": fa_tv / (fa_tv + fa_nada) if fa_tv + fa_nada else float("nan"),
        })
    print(pd.DataFrame(filas).round(3).to_string(index=False))
    for p, nombre in ((1314 / 1946, "voz en vivo positiva"), (1839 / 1946, "TV positiva")):
        print(f"F1 de responder siempre 'speech', {nombre}: {2 * p / (1 + p):.3f} (prevalencia {p:.3f})")


if __name__ == "__main__":
    main()
