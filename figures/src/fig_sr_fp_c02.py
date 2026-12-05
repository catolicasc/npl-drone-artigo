#!/usr/bin/env python3
"""Figura de resultado principal da c02 (issue #133): SR empata, FP separa.

Uso (a partir da raiz do repo do artigo):
  python figures/src/fig_sr_fp_c02.py

Le results/c02_deslizamento/resumo.csv (saida do agregador pre-registrado; este
script so le, nunca recalcula nem escreve em results/) e escreve
figures/fig_sr_fp_c02.pdf (vetor) e .png.

Painel esquerdo: taxa de sucesso com IC 95 % de Wilson (colunas sr_ic_lo/hi).
Painel direito: falsos positivos por missao, media e desvio-padrao amostral.
Os rotulos do agregador (`varredura_fixa[emenda2]`) nao servem para publicacao e
sao traduzidos aqui.
"""
import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ordem de cima para baixo; (chave no resumo.csv, rotulo no artigo)
CONDICOES = [
    ("hibrido", "Hybrid"),
    ("varredura_fixa[emenda2]", "Sweep (full grid)"),
    ("yolo_only", "YOLO-only"),
    ("vlm_only", "VLM-only"),
    ("varredura_fixa", "Sweep (first hit)"),
]


def ler(resumo: Path) -> dict:
    linhas = {}
    with resumo.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["metrica"] == "falsos_positivos":
                linhas[r["condicao"]] = r
    return linhas


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--resumo", type=Path, default=Path("results/c02_deslizamento/resumo.csv"))
    ap.add_argument("--out", type=Path, default=Path("figures"))
    a = ap.parse_args()

    d = ler(a.resumo)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "pdf.fonttype": 42})
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(3.45, 1.75), sharey=True,
                                   gridspec_kw={"width_ratios": [1, 1], "wspace": 0.16})
    ys = list(range(len(CONDICOES)))[::-1]
    for y, (chave, rot) in zip(ys, CONDICOES):
        r = d[chave]
        cor = "#1f4e8c" if chave == "hibrido" else "#8c8c8c"
        sr = 100 * float(r["sr"])
        lo, hi = 100 * float(r["sr_ic_lo"]), 100 * float(r["sr_ic_hi"])
        ax1.barh(y, sr, color=cor, height=0.62)
        ax1.errorbar(sr, y, xerr=[[sr - lo], [hi - sr]], color="black", capsize=1.8, lw=0.7)
        fp, dp = float(r["media"]), float(r["dp"])
        ax2.barh(y, fp, color=cor, height=0.62)
        ax2.errorbar(fp, y, xerr=[[min(dp, fp)], [dp]], color="black", capsize=1.8, lw=0.7)
        ax2.text(fp + dp + 0.4, y, f"{fp:.2f}", va="center", ha="left", fontsize=6.5)
    ax1.set_yticks(ys)
    ax1.set_yticklabels([rot for _, rot in CONDICOES])
    ax1.set_xlim(0, 100)
    ax1.set_xticks([0, 50, 100])
    ax1.set_xlabel("Success rate (%), 95% CI")
    ax2.set_xlim(0, 17)
    ax2.set_xticks([0, 5, 10, 15])
    ax2.set_xlabel("False positives per mission")
    for ax in (ax1, ax2):
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(length=2, width=0.5)
    ax2.tick_params(left=False)
    a.out.mkdir(parents=True, exist_ok=True)
    fig.savefig(a.out / "fig_sr_fp_c02.pdf", bbox_inches="tight", pad_inches=0.02)
    fig.savefig(a.out / "fig_sr_fp_c02.png", dpi=300, bbox_inches="tight", pad_inches=0.02)
    print("ok", a.out / "fig_sr_fp_c02.pdf")


if __name__ == "__main__":
    main()
