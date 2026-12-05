#!/usr/bin/env python3
"""Faixa de largura dupla: o cenario de deslizamento da c02 (issue #132).

Uso (a partir da raiz do repo do artigo):
  python figures/src/fig_cenario_c02.py

Escreve figures/fig_cenario_c02.pdf (vetor, imagens embutidas) e .png.

Paineis:
  (a) terreno inteiro, 160 m x 120 m (render do Blender do mesmo USD)
  (b) a cicatriz do deslizamento vista de 10 m (Isaac Sim)
  (c) vista da camera embarcada a 6 m, com entulho e um pedestre

Todas as fontes sao arquivos versionados do repo npl-drone-tracking; nenhuma
imagem e ilustrativa. O quadro confirmado tem figura propria
(figures/src/fig_confirmacao_c02.py).
"""
import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

TRACKING = Path("C:/projs/msc/npl-drone-mestrado/npl-drone-tracking")

PAINEIS = [
    (TRACKING / "docs/img/cenario_deslizamento_vista_geral.jpg",
     "(a) terrain, 160 m $\\times$ 120 m"),
    (TRACKING / "docs/img/cenario_deslizamento_drone_10m.jpg",
     "(b) landslide scar, 10 m"),
    (TRACKING / "docs/img/cenario_deslizamento_isaac_voo_6m.jpg",
     "(c) onboard camera, 6 m"),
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
