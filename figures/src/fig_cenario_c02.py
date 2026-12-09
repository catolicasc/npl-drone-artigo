#!/usr/bin/env python3
"""Faixa de largura dupla: o cenario de deslizamento da c02 (issue #132).

Uso (a partir da raiz do repo do artigo):
  python figures/src/fig_cenario_c02.py

Escreve figures/fig_cenario_c02.pdf (vetor, imagens embutidas) e .png.

Paineis:
  (a) terreno inteiro, 160 m x 120 m (render do Blender do mesmo USD)
  (b) drone Iris com a camera RealSense D455
  (c) quadro da camera com a confirmacao da missao hibrida

As vistas do terreno e do drone vem do tracking. O quadro anotado tambem tem uma figura propria
(figures/src/fig_confirmacao_c02.py).
"""
import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

ARTIGO = Path(__file__).resolve().parents[2]
TRACKING = ARTIGO.parent / "npl-drone-tracking"

PAINEIS = [
    (TRACKING / "docs/img/cenario_deslizamento_vista_geral.jpg",
     "(a) terrain, 160 m $\\times$ 120 m"),
    (TRACKING / "docs/img/drone_iris_d455_34.jpg",
     "(b) Iris with RealSense D455"),
    (ARTIGO / "figures/fig_confirmacao_c02.png",
     "(c) confirmed frame, hybrid"),
]

FONTE_PT = 8
LARGURA_IN = 6.6


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path("figures"))
    a = ap.parse_args()

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": FONTE_PT, "pdf.fonttype": 42})

    n = len(PAINEIS)
    larg_painel = LARGURA_IN / n
    alt_painel = larg_painel * 9 / 16
    alt_rotulo = 0.17
    fig = plt.figure(figsize=(LARGURA_IN, alt_painel + alt_rotulo))

    for i, (caminho, rotulo) in enumerate(PAINEIS):
        x0 = i / n
        ax = fig.add_axes([x0, alt_rotulo / (alt_painel + alt_rotulo), 1 / n,
                           alt_painel / (alt_painel + alt_rotulo)])
        img = Image.open(caminho).convert("RGB")
        if caminho.name == "fig_confirmacao_c02.png":
            img = img.crop((0, 0, img.width, 355))
        ax.imshow(img, interpolation="lanczos")
        ax.set_xticks([])
        ax.set_yticks([])
        for lado in ax.spines.values():
            lado.set_linewidth(0.6)
            lado.set_edgecolor("#444444")

        fig.text(x0 + 0.5 / n, 0.012, rotulo, ha="center", va="bottom", fontsize=FONTE_PT)

    a.out.mkdir(parents=True, exist_ok=True)
    fig.savefig(a.out / "fig_cenario_c02.pdf")
    fig.savefig(a.out / "fig_cenario_c02.png", dpi=300)
    print("ok ->", a.out / "fig_cenario_c02.pdf")


if __name__ == "__main__":
    main()
