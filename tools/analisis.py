"""Recalcula las métricas del benchmark de VAD desde las máscaras por umbral y las etiquetas.

Uso: python -I analisis.py <ruta a vad_benchmark> <carpeta de salida>

No importa nada de vad_benchmark. Lee solo CSV. Para cada detector y cada umbral cruza la
decisión por fragmento (masks_<modelo>/mask_<umbral>.csv) con las dos etiquetas (cmf.csv y
cmfv.csv) y calcula la matriz de confusión, la exactitud balanceada (BA), el F1, la tasa de
positivos y el AUROC por trapecios sobre los puntos de operación. Escribe metricas.csv,
resumen.csv y un informe en texto con lo que el artículo cita.
"""
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

PAT_S = re.compile(r"\.s\d+")


def norm(nombre):
    """Nombre del fragmento sin carpeta ni sufijo de frecuencia, igual que run_evaluation.py.

    No se quita el segmento .s<N>, porque calculate_effectiveness.py lo quita y así colapsa
    1946 fragmentos en 518 claves.
    """
    n = nombre.replace("\\", "/").split("/")[-1]
    for suf in (".48kHz.wav", ".16kHz.wav", ".48kHz", ".16kHz", ".wav"):
        n = n.replace(suf, "")
    return n


def cargar_gt(ruta):
    gt = pd.read_csv(ruta)
    gt["clave"] = gt["Chunk"].map(norm)
    gt["y"] = gt["Condition"].astype(str).str.lower().eq("true").astype(int)
    return gt[["Chunk", "clave", "y"]]


def metricas(y, p):
    tp = int(((y == 1) & (p == 1)).sum())
    fp = int(((y == 0) & (p == 1)).sum())
    tn = int(((y == 0) & (p == 0)).sum())
    fn = int(((y == 1) & (p == 0)).sum())
    tpr = tp / (tp + fn) if tp + fn else 0.0
    tnr = tn / (tn + fp) if tn + fp else 0.0
    prec = tp / (tp + fp) if tp + fp else 0.0
    f1 = 2 * prec * tpr / (prec + tpr) if prec + tpr else 0.0
    return dict(tp=tp, fp=fp, tn=tn, fn=fn, tpr=tpr, fpr=1 - tnr, prec=prec, f1=f1,
                acc=(tp + tn) / len(y), ba=(tpr + tnr) / 2, pos_rate=float(p.mean()))


def auroc(puntos):
    """Área bajo la ROC por trapecios sobre los puntos de operación más (0,0) y (1,1)."""
    pts = sorted(set([(0.0, 0.0), (1.0, 1.0)] + [(round(a, 6), round(b, 6)) for a, b in puntos]))
    x = np.array([a for a, _ in pts])
    yy = np.array([b for _, b in pts])
    # Si hay varios TPR para el mismo FPR, la envolvente toma el mayor
    df = pd.DataFrame({"x": x, "y": yy}).groupby("x", as_index=False)["y"].max()
    return float(np.trapezoid(df["y"], df["x"]))


def main():
    raiz = Path(sys.argv[1])
    salida = Path(sys.argv[2])
    salida.mkdir(parents=True, exist_ok=True)
    res = raiz / "analysis" / "data" / "results_CHiME"
    gts = {e: cargar_gt(raiz / "ground_truth" / "chime" / f"{e}.csv") for e in ("cmf", "cmfv")}
    lineas = []

    def out(s=""):
        print(s)
        lineas.append(s)

    # Etiquetas
    g = gts["cmf"].merge(gts["cmfv"], on=["Chunk", "clave"], suffixes=("_cmf", "_cmfv"))
    out(f"Fragmentos: {len(g)} (claves únicas {g['clave'].nunique()})")
    for e in ("cmf", "cmfv"):
        out(f"Prevalencia {e}: {g['y_' + e].mean():.4f} ({g['y_' + e].sum()} de {len(g)})")
    tabla = pd.crosstab(g["y_cmf"], g["y_cmfv"])
    out("Cruce de etiquetas (filas cmf, columnas cmfv):")
    out(tabla.to_string())
    g["grupo"] = np.select(
        [(g.y_cmf == 1), (g.y_cmf == 0) & (g.y_cmfv == 1)], ["voz_viva", "solo_tv"], "sin_voz")
    out(g["grupo"].value_counts().to_string())
    for e in ("cmf", "cmfv"):
        p = g["y_" + e].mean()
        out(f"F1 de decir siempre voz ({e}): {2 * p / (1 + p):.4f}, BA 0.5")
    sesion = g["Chunk"].str.extract(r"^(CR_[a-z]+_\d+_\d+)")[0]
    segmento = g["Chunk"].str.extract(r"^(.*)_chunk\d+$")[0]
    out(f"Sesiones distintas: {sesion.nunique()}, segmentos distintos: {segmento.nunique()}")
    out(f"Claves colapsadas si se quita .s<N>: {g['Chunk'].map(lambda c: PAT_S.sub('', c)).nunique()}")

    modelos = sorted(d.name.replace("masks_", "") for d in res.glob("masks_*") if d.is_dir())
    filas = []
    decisiones = {}
    for m in modelos:
        for f in sorted((res / f"masks_{m}").glob("mask_*.csv")):
            thr = float(re.search(r"mask_([\d.]+)\.csv", f.name).group(1))
            mk = pd.read_csv(f)
            mk["clave"] = mk["Filename"].map(norm)
            mk = mk.drop_duplicates("clave")
            uni = g.merge(mk[["clave", "Speech"]], on="clave", how="inner")
            pred = uni["Speech"].astype(int).to_numpy()
            decisiones[(m, thr)] = uni[["clave", "grupo", "Speech"]].copy()
            for e in ("cmf", "cmfv"):
                d = metricas(uni["y_" + e].to_numpy(), pred)
                d.update(modelo=m, umbral=thr, etiqueta=e, n=len(uni))
                filas.append(d)
            # tasa de 'voz' por grupo
            for gr, sub in uni.groupby("grupo"):
                filas.append(dict(modelo=m, umbral=thr, etiqueta="grupo_" + gr, n=len(sub),
                                  pos_rate=float(sub["Speech"].mean())))
    met = pd.DataFrame(filas)
    met.to_csv(salida / "metricas.csv", index=False)

    out("\nCruce de máscaras con etiquetas (n por modelo):")
    out(met[met.etiqueta == "cmf"].groupby("modelo")["n"].agg(["min", "max"]).to_string())

    out("\nMáscaras constantes en todos los umbrales (decisión que no depende del umbral):")
    for m in modelos:
        tasas = met[(met.modelo == m) & (met.etiqueta == "cmf")].sort_values("umbral")["pos_rate"]
        out(f"  {m:14s} tasa de 'voz' por umbral: " + " ".join(f"{t:.2f}" for t in tasas))

    res_filas = []
    for m in modelos:
        for e in ("cmf", "cmfv"):
            s = met[(met.modelo == m) & (met.etiqueta == e)].sort_values("umbral")
            puntos = list(zip(s.fpr, s.tpr))
            n_ops = len(set((round(a, 4), round(b, 4)) for a, b in puntos))
            i_f1 = s.f1.idxmax()
            i_ba = s.ba.idxmax()
            fila = dict(modelo=m, etiqueta=e, puntos_distintos=n_ops,
                        auroc_trap=auroc(puntos) if n_ops > 2 else np.nan,
                        f1_max=s.loc[i_f1, "f1"], umbral_f1=s.loc[i_f1, "umbral"],
                        tpr_en_f1=s.loc[i_f1, "tpr"], fpr_en_f1=s.loc[i_f1, "fpr"],
                        ba_en_f1=s.loc[i_f1, "ba"],
                        ba_max=s.loc[i_ba, "ba"], umbral_ba=s.loc[i_ba, "umbral"],
                        tpr_en_ba=s.loc[i_ba, "tpr"], fpr_en_ba=s.loc[i_ba, "fpr"])
            s05 = s[np.isclose(s.umbral, 0.5)]
            if len(s05):
                fila.update(ba_050=float(s05.ba.iloc[0]), f1_050=float(s05.f1.iloc[0]),
                            tpr_050=float(s05.tpr.iloc[0]), fpr_050=float(s05.fpr.iloc[0]))
            res_filas.append(fila)
    resumen = pd.DataFrame(res_filas)
    resumen.to_csv(salida / "resumen.csv", index=False)
    pd.set_option("display.width", 250)
    for e in ("cmf", "cmfv"):
        out(f"\nResumen {e}:")
        out(resumen[resumen.etiqueta == e].drop(columns="etiqueta").round(3).to_string(index=False))

    # Tasa de 'voz' por grupo en el umbral de mejor BA bajo cmf
    out("\nTasa de 'voz' por grupo en el umbral de mejor BA bajo cmf y en 0.5:")
    for m in modelos:
        r = resumen[(resumen.modelo == m) & (resumen.etiqueta == "cmf")].iloc[0]
        for thr in (r.umbral_ba, 0.5):
            s = met[(met.modelo == m) & np.isclose(met.umbral, thr) & met.etiqueta.str.startswith("grupo_")]
            txt = " ".join(f"{row.etiqueta[6:]}={row.pos_rate:.3f}(n={row.n})" for row in s.itertuples())
            out(f"  {m:14s} umbral {thr:.2f}: {txt}")

    # Falsos positivos bajo cmf: cuántos son fragmentos con TV
    out("\nComposición de los falsos positivos bajo cmf en el umbral de mejor BA:")
    for m in modelos:
        r = resumen[(resumen.modelo == m) & (resumen.etiqueta == "cmf")].iloc[0]
        d = decisiones[(m, r.umbral_ba)]
        fp = d[(d.grupo != "voz_viva") & (d.Speech == 1)]
        if len(fp):
            out(f"  {m:14s} FP={len(fp)}, de ellos con TV {int((fp.grupo == 'solo_tv').sum())} "
                f"({(fp.grupo == 'solo_tv').mean():.2f})")

    (salida / "informe_analisis.txt").write_text("\n".join(lineas), encoding="utf-8")


if __name__ == "__main__":
    main()
