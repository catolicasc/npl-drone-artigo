#!/usr/bin/env python3
"""Fig. 3 — recorte de uma confirmacao real da c01 (run_015_4, varredura fixa).

Uso (a partir da raiz do repo do artigo):
  python figures/src/fig3_confirmacao_c01.py [--evidencia <search_evidence/search_.../person_found>]

Le person_found.png + person_found.json (frame, caixa YOLO, confianca) e escreve
figures/fig3_confirmacao_c01.pdf (vetor; imagem embutida) e .png. Largura 3,0 in (centralizada na coluna).
O marcador da vitima deitada e a distancia projetada (1,58 m) vem de
runs/c01_deslizamento/repontuacao_projecao.csv (colunas dist_vitima_m, classe_projetada);
o marcador e posicionado a mao sobre a vitima visivel (pixel aproximado, ver VITIMA_PX).
"""
import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Rectangle
from PIL import Image

PADRAO = Path("C:/projs/msc/npl-drone-mestrado/npl-drone-tracking/runs/search_evidence/search_20261203_095023/person_found")
CROP = (250, 0, 650, 200)  # x0, y0, x1, y1 em pixels do frame 960x540
VITIMA_PX = (385, 104)  # centro aproximado da vitima deitada no frame
DIST_VITIMA_M = 1.58  # repontuacao_projecao.csv, run_015_4
FONTE_PT = 8


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--evidencia", type=Path, default=PADRAO)
    ap.add_argument("--out", type=Path, default=Path("figures"))
    a = ap.parse_args()
    meta = json.loads(a.evidencia.with_suffix(".json").read_text(encoding="utf-8"))
    img = Image.open(a.evidencia.with_suffix(".png")).convert("RGB")
    best = meta["yolo"]["best"]
    x1, y1, x2, y2 = best["bbox_xyxy"]
    conf = best["confidence"]
    cx0, cy0, cx1, cy1 = CROP

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": FONTE_PT, "pdf.fonttype": 42})
    w_in = 3.0
    h_in = w_in * (cy1 - cy0) / (cx1 - cx0)
    fig = plt.figure(figsize=(w_in, h_in))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.imshow(img.crop(CROP), extent=(cx0, cx1, cy1, cy0), interpolation="lanczos")
    ax.set_xlim(cx0, cx1)
    ax.set_ylim(cy1, cy0)
    ax.axis("off")

    # caixa YOLO (vermelho) e marcador da vitima (ciano, tracejado)
    ax.add_patch(Rectangle((x1, y1), x2 - x1, y2 - y1, fill=False, ec="#E02020", lw=1.4))
    ax.text(x2 + 4, y1 + 10, "YOLO box", color="#E02020", fontsize=FONTE_PT, va="top", ha="left",
            bbox=dict(fc="white", ec="none", alpha=0.8, pad=1.0))
    vx, vy = VITIMA_PX
    ax.add_patch(Ellipse((vx, vy), 112, 40, fill=False, ec="#00A5C8", lw=1.4, ls=(0, (3, 2))))
    ax.text(vx, vy - 24, "victim (manual annotation)", color="#006E85", fontsize=FONTE_PT, ha="center", va="bottom",
            bbox=dict(fc="white", ec="none", alpha=0.8, pad=1.0))

    legenda = (f"Fixed sweep (YOLO only), seed 4; upper crop\n"
               f"YOLO conf. {conf:.2f}; box on a pedestrian (manual)\n"
               f"projected distance to victim: {DIST_VITIMA_M:.2f} m")
    ax.text(cx0 + 6, cy1 - 6, legenda, fontsize=FONTE_PT, color="black", ha="left", va="bottom",
            bbox=dict(fc="white", ec="#666666", lw=0.5, alpha=0.9, pad=2.5), linespacing=1.25)

    a.out.mkdir(parents=True, exist_ok=True)
    fig.savefig(a.out / "fig3_confirmacao_c01.pdf")
    fig.savefig(a.out / "fig3_confirmacao_c01.png", dpi=300)
    print("ok ->", a.out / "fig3_confirmacao_c01.pdf")


if __name__ == "__main__":
    main()
