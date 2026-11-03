"""Figura 1 del artículo. Proporción de clips a los que cada detector responde «speech», por grupo.

Uso: python -I figura_grupos.py <tools/salida/partes.csv> <carpeta de figuras>

Lee la salida de analisis_partes.py. Para cada detector toma su mejor umbral bajo la etiqueta de
voz en vivo (tasa_<grupo>_en_umax_cmf). Escribe grupos.pdf y grupos.png. Los términos son los del
glosario de docs/ESQUEMA.md (live-speech, TV y background clips, positive rate, oracle threshold).
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

NOMBRES = [("webrtc", "WebRTC VAD"), ("silero", "Silero VAD"), ("whisper_tiny", "Whisper tiny"),
           ("whisper_small", "Whisper small"), ("epanns", "E-PANNs"), ("panns", "PANNs"),
           ("ast", "AST"), ("passt", "PaSST")]
# Paleta categórica validada con el script de la skill dataviz (orden fijo). La forma del
# marcador repite la identidad para la impresión en gris.
GRUPOS = [("background", "Background clips", "#2a78d6", "o"),
          ("tv", "TV clips", "#eb6834", "s"),
          ("viva", "Live-speech clips", "#1baf7a", "^")]


def main():
    partes = pd.read_csv(sys.argv[1])
    salida = Path(sys.argv[2])
    salida.mkdir(parents=True, exist_ok=True)
    v = partes.set_index(["detector", "medida"])["valor"]
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
                         "font.size": 8, "axes.linewidth": 0.6})
    fig, ax = plt.subplots(figsize=(3.35, 1.75))
    filas = list(range(len(NOMBRES)))[::-1]
    for y, (clave, _) in zip(filas, NOMBRES):
        tasas = [v[(clave, f"tasa_{'nada' if g == 'background' else g}_en_umax_cmf")] * 100
                 for g, *_ in GRUPOS]
        ax.plot([min(tasas), max(tasas)], [y, y], color="#c3c2b7", lw=1.0, zorder=1)
        for (g, etiqueta, color, marca), t in zip(GRUPOS, tasas):
            ax.scatter(t, y, s=26, marker=marca, color=color, edgecolor="white", linewidth=0.6,
                       zorder=3, label=etiqueta if clave == "webrtc" else None)
    ax.set_yticks(filas)
    ax.set_yticklabels([n for _, n in NOMBRES])
    for y in (5.5, 3.5):  # separa VAD, recognisers y taggers
        ax.axhline(y, color="#e4e3dd", lw=0.6, zorder=0)
    ax.set_xlim(-2, 102)
    ax.set_xlabel("Positive rate at the oracle threshold (%)")
    ax.grid(axis="x", color="#ecebe6", lw=0.5)
    ax.set_axisbelow(True)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    ax.legend(loc="lower center", bbox_to_anchor=(0.42, 1.0), ncol=3, frameon=False,
              handletextpad=0.2, columnspacing=0.8, fontsize=7)
    fig.tight_layout(pad=0.3)
    fig.savefig(salida / "grupos.pdf")
    fig.savefig(salida / "grupos.png", dpi=300)


if __name__ == "__main__":
    main()
