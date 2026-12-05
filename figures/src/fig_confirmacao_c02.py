#!/usr/bin/env python3
"""Fig. de coluna: a escolha do VLM entre cinco candidatos, c02 run_008_2 (issue #132).

Uso (a partir da raiz do repo do artigo):
  python figures/src/fig_confirmacao_c02.py

Escreve figures/fig_confirmacao_c02.pdf (vetor, imagem embutida) e .png.

Quadro: runs/search_evidence/search_20261204_034127/target_step_009.{png,json}
  run_008_2, condicao hibrido, seed 2, passo 9, z = 5,00 m, 960x540.
  YOLO (c02_yolov8s_person.pt) detectou 5 pessoas; o VLM escolheu box_id = 3.

As cinco caixas vem do JSON de evidencia e as classes do ground truth por quadro
(runs/c02_deslizamento/run_008_2/gt_frames.jsonl, chave_ns 229032000000, estado
"casado"), que casa com as caixas do YOLO dentro de 1 a 2 px nas cinco.
Nada neste script e posicionado a mao.
"""
import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image

TRACKING = Path("C:/projs/msc/npl-drone-mestrado/npl-drone-tracking")
EVIDENCIA = TRACKING / "runs/search_evidence/search_20261204_034127/target_step_009"
GT = TRACKING / "runs/c02_deslizamento/run_008_2/gt_frames.jsonl"
CHAVE_NS = 229032000000

BOX_ESCOLHIDA = 3
# recortes ampliados exibidos embaixo, na ordem em que aparecem
INSETS = [3, 2, 1]
# o terco inferior do quadro e so cascalho vazio; a figura mostra o recorte superior
CORTE_Y = 345

COR_VITIMA = "#E8481C"
COR_PEDESTRE = "#2B7BBA"
FONTE_PT = 8
LARGURA_IN = 3.3


def classes_do_gt() -> dict:
    """Mapeia box_id -> classe do ground truth, casando por IoU com as caixas do YOLO."""
    alvo = None
    for linha in GT.read_text(encoding="utf-8").splitlines():
        if not linha.strip():
            continue
        d = json.loads(linha)
        if d.get("chave_ns") == CHAVE_NS:
            alvo = d
            break
    if alvo is None:
        raise SystemExit(f"quadro {CHAVE_NS} nao encontrado em {GT}")
    return alvo["instancias"]


def iou(a, b) -> float:
    x1, y1 = max(a[0], b[0]), max(a[1], b[1])
    x2, y2 = min(a[2], b[2]), min(a[3], b[3])
    inter = max(0.0, x2 - x1) * max(0.0, y2 - y1)
    ua = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter
    return inter / ua if ua > 0 else 0.0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--evidencia", type=Path, default=EVIDENCIA)
    ap.add_argument("--out", type=Path, default=Path("figures"))
    a = ap.parse_args()

    meta = json.loads(a.evidencia.with_suffix(".json").read_text(encoding="utf-8"))
    img_cheio = Image.open(a.evidencia.with_suffix(".png")).convert("RGB")
    img = img_cheio.crop((0, 0, img_cheio.size[0], CORTE_Y))
    w_img, h_img = img.size
    deteccoes = meta["yolo"]["detections"]
    instancias = classes_do_gt()

    caixas = {}
    for j, det in enumerate(deteccoes, 1):
        bb = det["bbox_xyxy"]
        melhor = max(instancias, key=lambda i: iou(bb, i["bbox"]))
        caixas[j] = {
            "bbox": bb,
            "conf": det["confidence"],
            "classe": melhor["classe"] if iou(bb, melhor["bbox"]) > 0.3 else "?",
            "wh": (bb[2] - bb[0]) / max(bb[3] - bb[1], 1e-6),
        }

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": FONTE_PT, "pdf.fonttype": 42})

    alt_quadro = LARGURA_IN * h_img / w_img
    alt_inset = 0.60
    alt_rotulo = 0.26
    alt_total = alt_quadro + alt_inset + alt_rotulo
    fig = plt.figure(figsize=(LARGURA_IN, alt_total))

    # ---- quadro inteiro, com as cinco caixas ----
    ax = fig.add_axes([0, (alt_inset + alt_rotulo) / alt_total, 1, alt_quadro / alt_total])
    ax.imshow(img, interpolation="lanczos")
    ax.set_xticks([])
    ax.set_yticks([])
    for lado in ax.spines.values():
        lado.set_linewidth(0.6)
        lado.set_edgecolor("#444444")

    for j, c in caixas.items():
        x1, y1, x2, y2 = c["bbox"]
        vitima = c["classe"] == "vitima"
        cor = COR_VITIMA if vitima else COR_PEDESTRE
        escolhida = j == BOX_ESCOLHIDA
        ax.add_patch(Rectangle((x1, y1), x2 - x1, y2 - y1, fill=False, ec=cor,
                               lw=1.7 if escolhida else 0.9,
                               ls="-" if vitima else (0, (2.5, 1.5))))
        # caixas 2, 4 e 5 ficam coladas no topo e os rotulos se amontoam:
        # a mais a esquerda do grupo recebe o rotulo do lado esquerdo
        if y1 < 18 and j == 5:
            ax.text(x1 - 5, y2 + 2, str(j), color=cor, fontsize=FONTE_PT - 0.5,
                    ha="right", va="top",
                    bbox=dict(fc="white", ec="none", alpha=0.8, pad=0.8))
        elif y1 < 18:
            ax.text(x2 + 5, y2 + 2, str(j), color=cor, fontsize=FONTE_PT - 0.5,
                    ha="left", va="top",
                    bbox=dict(fc="white", ec="none", alpha=0.8, pad=0.8))
        else:
            ax.text(x2 + 5, y1 - 2, str(j), color=cor, fontsize=FONTE_PT - 0.5,
                    ha="left", va="bottom",
                    bbox=dict(fc="white", ec="none", alpha=0.8, pad=0.8))
    ax.set_xlim(0, w_img)
    ax.set_ylim(h_img, 0)

    # ---- recortes ampliados ----
    for k, j in enumerate(INSETS):
        c = caixas[j]
        x1, y1, x2, y2 = c["bbox"]
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        lado_px = max(x2 - x1, y2 - y1) * 2.6
        cw = lado_px
        ch = lado_px * 0.72
        rx0 = max(0, min(w_img - cw, cx - cw / 2))
        ry0 = max(0, min(h_img - ch, cy - ch / 2))
        recorte = img_cheio.crop((int(rx0), int(ry0), int(rx0 + cw), int(ry0 + ch)))

        larg_ax = 1 / len(INSETS)
        axi = fig.add_axes([k * larg_ax + 0.006, (alt_rotulo + 0.03) / alt_total,
                            larg_ax - 0.012, (alt_inset - 0.03) / alt_total])
        axi.imshow(recorte, extent=(rx0, rx0 + cw, ry0 + ch, ry0), interpolation="lanczos")
        axi.set_xlim(rx0, rx0 + cw)
        axi.set_ylim(ry0 + ch, ry0)
        axi.set_xticks([])
        axi.set_yticks([])
        vitima = c["classe"] == "vitima"
        cor = COR_VITIMA if vitima else COR_PEDESTRE
        for lado in axi.spines.values():
            lado.set_linewidth(1.6 if j == BOX_ESCOLHIDA else 0.8)
            lado.set_edgecolor(cor)
        axi.add_patch(Rectangle((x1, y1), x2 - x1, y2 - y1, fill=False, ec=cor,
                                lw=1.2, ls="-" if vitima else (0, (2.5, 1.5))))

        rotulo = "lying" if vitima else "standing"
        marca = " (VLM)" if j == BOX_ESCOLHIDA else ""
        fig.text(k * larg_ax + larg_ax / 2, (alt_rotulo - 0.085) / alt_total,
                 f"box {j}{marca}", ha="center", va="bottom", fontsize=FONTE_PT - 0.5, color=cor)
        fig.text(k * larg_ax + larg_ax / 2, 0.015,
                 f"{rotulo}, w/h {c['wh']:.2f}", ha="center", va="bottom",
                 fontsize=FONTE_PT - 1.0, color="#333333")

    a.out.mkdir(parents=True, exist_ok=True)
    fig.savefig(a.out / "fig_confirmacao_c02.pdf")
    fig.savefig(a.out / "fig_confirmacao_c02.png", dpi=300)
    print("ok ->", a.out / "fig_confirmacao_c02.pdf")
    for j, c in caixas.items():
        print(f"  box {j}: classe={c['classe']} conf={c['conf']:.3f} w/h={c['wh']:.2f}")


if __name__ == "__main__":
    main()
