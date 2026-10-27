"""Análisis por partes (orden, umbral y definición) del benchmark de VAD, con bootstrap por segmento.

Uso: python -I analisis_partes.py <ruta a vad_benchmark> <carpeta de salida> [--reps 2000]

Lee solo CSV de vad_benchmark (etiquetas y máscaras por umbral). No importa su código.

Grupos de fragmentos, según las dos etiquetas del benchmark.
  viva   habla en vivo de un niño o de un adulto (positivo en cmf y en cmfv)
  tv     televisión o videojuego sin habla en vivo (negativo en cmf, positivo en cmfv)
  nada   ninguna de las dos (negativo en ambas)

Para cada detector calcula, sobre la grilla de 21 umbrales del benchmark,
  - el AUROC por trapecios bajo cada etiqueta y para cada par de grupos,
  - la exactitud balanceada (BA) en el umbral 0.5, en el mejor umbral (oráculo, elegido sobre los
    mismos fragmentos) y con el umbral elegido en las otras seis sesiones (dejar una sesión afuera),
  - la proporción de fragmentos a los que responde «voz» en cada grupo.
Los intervalos son percentiles 2.5 y 97.5 de un bootstrap que remuestrea los 58 segmentos de
grabación, porque los fragmentos de un mismo segmento no son independientes. El mejor umbral se
vuelve a elegir en cada réplica.
"""
import argparse
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")

DETECTORES = ["webrtc", "silero", "whisper_tiny", "whisper_small", "epanns", "panns", "ast", "passt"]


def cargar(raiz):
    gt = {}
    for e in ("cmf", "cmfv"):
        d = pd.read_csv(raiz / "ground_truth" / "chime" / f"{e}.csv")
        gt[e] = d.set_index("Chunk")["Condition"].astype(str).str.lower().eq("true").astype(int)
    frag = pd.DataFrame({"cmf": gt["cmf"], "cmfv": gt["cmfv"]})
    frag["grupo"] = np.where(frag.cmf == 1, "viva", np.where(frag.cmfv == 1, "tv", "nada"))
    frag["sesion"] = frag.index.str.extract(r"^(CR_[a-z]+_\d+_\d+)", expand=False)
    frag["segmento"] = frag.index.str.replace(r"_chunk\d+$", "", regex=True)
    res = raiz / "analysis" / "data" / "results_CHiME"
    umbrales = None
    dec = {}
    for m in DETECTORES:
        cols = {}
        for f in sorted((res / f"masks_{m}").glob("mask_*.csv")):
            u = float(re.search(r"mask_([\d.]+)\.csv", f.name).group(1))
            mk = pd.read_csv(f)
            mk["Chunk"] = mk["Filename"].str.replace(r"\.(16|48)kHz\.wav$", "", regex=True)
            cols[u] = mk.set_index("Chunk")["Speech"].astype(int)
        mat = pd.DataFrame(cols).reindex(frag.index)
        assert not mat.isna().any().any(), m
        umbrales = sorted(cols)
        dec[m] = mat[umbrales].to_numpy()
    return frag, np.array(umbrales), dec


def tasas(d, mascara):
    """Proporción de 'voz' por umbral entre los fragmentos de la máscara."""
    return d[mascara].mean(axis=0)


def auc(fpr, tpr):
    pts = pd.DataFrame({"x": np.r_[0.0, fpr, 1.0], "y": np.r_[0.0, tpr, 1.0]})
    pts = pts.groupby("x", as_index=False)["y"].max().sort_values("x")
    return float(np.trapezoid(pts.y, pts.x))


def ba_por_umbral(d, y):
    return (tasas(d, y == 1) + 1 - tasas(d, y == 0)) / 2


def ba_loso(d, y, sesiones, umbrales):
    """BA con el umbral elegido en las otras sesiones, sobre las decisiones juntadas."""
    pred = np.zeros(len(y), dtype=int)
    elegidos = {}
    for s in np.unique(sesiones):
        dentro = sesiones == s
        ba = ba_por_umbral(d[~dentro], y[~dentro])
        k = int(np.argmax(ba))
        elegidos[s] = float(umbrales[k])
        pred[dentro] = d[dentro, k]
    ba = (pred[y == 1].mean() + 1 - pred[y == 0].mean()) / 2
    return float(ba), elegidos


def medidas(frag, umbrales, d, con_loso=True):
    g = frag.grupo.to_numpy()
    out = {}
    r = {k: tasas(d, g == k) for k in ("viva", "tv", "nada")}
    out["auroc_viva_nada"] = auc(r["nada"], r["viva"])
    out["auroc_tv_nada"] = auc(r["nada"], r["tv"])
    out["auroc_viva_tv"] = auc(r["tv"], r["viva"])
    i05 = int(np.argmin(np.abs(umbrales - 0.5)))
    for e in ("cmf", "cmfv"):
        y = frag[e].to_numpy()
        ba = ba_por_umbral(d, y)
        k = int(np.argmax(ba))
        out[f"auroc_{e}"] = auc(tasas(d, y == 0), tasas(d, y == 1))
        out[f"ba05_{e}"] = float(ba[i05])
        out[f"bamax_{e}"] = float(ba[k])
        out[f"umax_{e}"] = float(umbrales[k])
        # F1 por umbral y su máximo
        tp = d[y == 1].sum(axis=0)
        fp = d[y == 0].sum(axis=0)
        fn = (y == 1).sum() - tp
        f1 = np.where(2 * tp + fp + fn > 0, 2 * tp / np.maximum(2 * tp + fp + fn, 1), 0)
        kf = int(np.argmax(f1))
        out[f"f1max_{e}"] = float(f1[kf])
        out[f"uf1_{e}"] = float(umbrales[kf])
        out[f"ba_en_f1max_{e}"] = float(ba[kf])
        for gr in ("viva", "tv", "nada"):
            out[f"tasa_{gr}_en_umax_{e}"] = float(r[gr][k])
            out[f"tasa_{gr}_en_05"] = float(r[gr][i05])
        if con_loso:
            out[f"baloso_{e}"], umb = ba_loso(d, y, frag.sesion.to_numpy(), umbrales)
            out[f"gan_loso_{e}"] = out[f"baloso_{e}"] - out[f"ba05_{e}"]
            if con_loso == "con_umbrales":
                out[f"uloso_{e}"] = umb
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("raiz", type=Path)
    ap.add_argument("salida", type=Path)
    ap.add_argument("--reps", type=int, default=2000)
    a = ap.parse_args()
    a.salida.mkdir(parents=True, exist_ok=True)
    frag, umbrales, dec = cargar(a.raiz)

    print("Fragmentos por grupo:", frag.grupo.value_counts().to_dict())
    print("Sesiones:", frag.sesion.nunique(), " segmentos:", frag.segmento.nunique())
    print(pd.crosstab(frag.sesion, frag.grupo).to_string())

    puntual = {m: medidas(frag, umbrales, dec[m], con_loso="con_umbrales") for m in DETECTORES}

    rng = np.random.default_rng(0)
    segs = frag.segmento.unique()
    idx_por_seg = {s: np.flatnonzero(frag.segmento.to_numpy() == s) for s in segs}
    boot = {m: [] for m in DETECTORES}
    for _ in range(a.reps):
        elegidos = rng.choice(segs, size=len(segs), replace=True)
        idx = np.concatenate([idx_por_seg[s] for s in elegidos])
        f = frag.iloc[idx].reset_index(drop=True)
        if (f.grupo == "nada").sum() == 0:
            continue
        for m in DETECTORES:
            boot[m].append(medidas(f, umbrales, dec[m][idx], con_loso=True))

    filas = []
    for m in DETECTORES:
        b = pd.DataFrame(boot[m])
        for k, v in puntual[m].items():
            if isinstance(v, dict):
                continue
            fila = dict(detector=m, medida=k, valor=v)
            if k in b:
                fila["ic_bajo"], fila["ic_alto"] = np.percentile(b[k], [2.5, 97.5])
            filas.append(fila)
    tabla = pd.DataFrame(filas)
    tabla.to_csv(a.salida / "partes.csv", index=False)
    json.dump({m: {k: v for k, v in puntual[m].items() if isinstance(v, dict)} for m in DETECTORES},
              open(a.salida / "umbrales_loso.json", "w"), indent=1)

    ancho = tabla.pivot(index="medida", columns="detector", values="valor")[DETECTORES]
    pd.set_option("display.width", 250)
    pd.set_option("display.max_rows", 200)
    print(ancho.round(3).to_string())
    print("\nIntervalos (bootstrap por segmento):")
    for med in ("auroc_viva_nada", "auroc_tv_nada", "auroc_viva_tv", "auroc_cmf", "auroc_cmfv",
                "bamax_cmf", "bamax_cmfv", "ba05_cmf", "ba05_cmfv", "baloso_cmf", "baloso_cmfv",
                "gan_loso_cmf", "gan_loso_cmfv",
                "tasa_viva_en_umax_cmf", "tasa_tv_en_umax_cmf", "tasa_nada_en_umax_cmf"):
        t = tabla[tabla.medida == med].set_index("detector").loc[DETECTORES]
        print(f"{med:24s} " + "  ".join(
            f"{d}={r.valor:.3f}[{r.ic_bajo:.3f},{r.ic_alto:.3f}]" for d, r in t.iterrows()))


if __name__ == "__main__":
    main()
