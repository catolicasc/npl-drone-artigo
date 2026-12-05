#!/usr/bin/env python3
"""Numeros do artigo que NENHUM arquivo agregado de results/ guarda (issue #133).

Somente LEITURA: le runs.csv (para saber quais runs sao validas) e, no repo do
tracking, os manifests e os gt_frames.jsonl da c02. Nao roda o agregador, nao
escreve nada, nao altera runs/ nem results/.

Uso (a partir da raiz do repo do artigo):
  python scripts/numeros_manifests.py \
      --tracking C:/projs/msc/npl-drone-mestrado/npl-drone-tracking

Imprime, em blocos rotulados pela secao do artigo onde o numero entra:
  A. confirmacoes por condicao e por classe da instancia; origem da caixa;
     criterio_classe
  B. assinatura de chamadas de ferramenta por condicao
  C. razao largura/altura das caixas do YOLO por condicao e classe
  D. varredura de grade inteira: confirmacoes, FP antes da 1a verdadeira,
     classe da 1a confirmacao, duracao da missao, boots
  E. varredura primeira-deteccao: altitude maxima, vitima no quadro, IoU
  F. vlm_only: geometria das 10 confirmacoes contra o GT do mesmo quadro
  G. n. de sessoes de GT (boots) por seed nas 48 missoes do desenho
"""
import argparse
import collections
import csv
import json
import statistics as st
from pathlib import Path

SWEEP2 = "varredura_fixa[emenda2]"


def iou(a, b):
    ix = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    i = ix * iy
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i
    return i / u if u else 0.0


def carregar(tracking: Path, runs_csv: Path):
    base = tracking / "runs" / "c02_deslizamento"
    validas = [r for r in csv.DictReader(runs_csv.open(encoding="utf-8")) if r["valida"] == "True"]
    saida = []
    for r in validas:
        m = json.loads((base / r["run"] / "manifest.json").read_text(encoding="utf-8"))
        saida.append((r, m, base / r["run"]))
    return saida


def quadro_gt(pasta: Path, t_sim: float):
    chave = round(t_sim * 1e9)
    for linha in (pasta / "gt_frames.jsonl").read_text(encoding="utf-8").splitlines():
        d = json.loads(linha)
        if abs(d["chave_ns"] - chave) < 2e6:
            return d
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tracking", type=Path, required=True)
    ap.add_argument("--runs", type=Path, default=Path("results/c02_deslizamento/runs.csv"))
    a = ap.parse_args()
    dados = carregar(a.tracking, a.runs)

    print("== A. confirmacoes por condicao (box_origem, classe_instancia) e criterio_classe")
    conf = collections.defaultdict(collections.Counter)
    crit = collections.Counter()
    for r, m, _ in dados:
        for c in m["deteccao"]["confirmacoes"]:
            conf[r["condicao"]][(c.get("box_origem"), c.get("classe_instancia"))] += 1
            crit[(r["condicao"], c.get("criterio_classe"))] += 1
    for k, v in conf.items():
        print(" ", k, dict(v), "total", sum(v.values()))
    print("  criterio_classe:", dict(crit))

    print("== B. assinatura de chamadas de ferramenta por condicao")
    sig = collections.defaultdict(collections.Counter)
    for r, m, _ in dados:
        sig[r["condicao"]][json.dumps(m["tools"]["contagem"], sort_keys=True)] += 1
    for k, v in sig.items():
        print(" ", k)
        for s, n in v.items():
            print("    ", n, s)

    print("== C. razao largura/altura das caixas do YOLO (min, max, n)")
    rz = collections.defaultdict(list)
    for r, m, _ in dados:
        for c in m["deteccao"]["confirmacoes"]:
            if c.get("box_origem") == "yolo":
                b = c["box"]
                rz[(r["condicao"], c["classe_instancia"])].append((b[2] - b[0]) / (b[3] - b[1]))
    for k in sorted(rz, key=str):
        v = rz[k]
        print(" ", k, "n=%d" % len(v), "%.2f-%.2f" % (min(v), max(v)))
    tres = ("hibrido", "yolo_only", "varredura_fixa")
    for cls in ("pedestre", "vitima"):
        v = [x for (cd, k), vs in rz.items() if cd in tres and k == cls for x in vs]
        print("  36 caixas (3 bracos pre-emenda):", cls, "n=%d" % len(v), "%.2f-%.2f" % (min(v), max(v)))
    for cls in ("pedestre", "vitima", "nenhuma"):
        v = rz.get((SWEEP2, cls), [])
        print("  grade inteira:", cls, "n=%d" % len(v), "%.2f-%.2f" % (min(v), max(v)))

    print("== D. varredura de grade inteira")
    tm, fpb, nconf, tp, fp, prim, sess = [], [], [], [], [], collections.Counter(), set()
    for r, m, _ in dados:
        if r["condicao"] != SWEEP2:
            continue
        cs = sorted(m["deteccao"]["confirmacoes"], key=lambda c: c["t_s"])
        tm.append(m["resultado"]["t_missao_s"])
        nconf.append(len(cs))
        tp.append(sum(c["classe_instancia"] == "vitima" for c in cs))
        fp.append(sum(c["classe_instancia"] != "vitima" for c in cs))
        prim[cs[0]["classe_instancia"]] += 1
        idx = next(i for i, c in enumerate(cs) if c["classe_instancia"] == "vitima")
        fpb.append(sum(c["classe_instancia"] != "vitima" for c in cs[:idx]))
        sess.add(r["gt_session_id"])
    print("  missoes", len(tm), "boots distintos", len(sess))
    print("  confirmacoes total", sum(nconf), "verdadeiras", sum(tp), "falsas", sum(fp))
    print("  FP/missao media %.2f dp %.2f min %d max %d" % (st.mean(fp), st.stdev(fp), min(fp), max(fp)))
    print("  FP antes da 1a verdadeira: media %.2f dp %.2f min %d max %d" % (st.mean(fpb), st.stdev(fpb), min(fpb), max(fpb)))
    print("  classe da 1a confirmacao:", dict(prim))
    print("  t_missao_s: max %.2f media %.2f dp %.2f" % (max(tm), st.mean(tm), st.stdev(tm)))

    print("== E. varredura primeira-deteccao")
    n_sem, ious = 0, []
    for r, m, pasta in dados:
        if r["condicao"] != "varredura_fixa":
            continue
        c = m["deteccao"]["confirmacoes"][0]
        fr = quadro_gt(pasta, c["frame_t_sim"])
        n_sem += not any(i["classe"] == "vitima" for i in fr["instancias"])
        ious.append(c["iou_instancia"])
        zs = [float(x["z"]) for x in csv.DictReader((pasta / "pose.csv").open(encoding="utf-8"))]
        print("  ", r["run"], c["classe_instancia"], "iou %.2f" % c["iou_instancia"], "zmax %.2f" % max(zs))
    print("  sem vitima no quadro da confirmacao:", n_sem, "de 12; IoU %.2f-%.2f" % (min(ious), max(ious)))

    print("== F. vlm_only: caixa do modelo contra o GT do mesmo quadro")
    for r, m, pasta in dados:
        if r["condicao"] != "vlm_only":
            continue
        for c in m["deteccao"]["confirmacoes"]:
            fr = quadro_gt(pasta, c["frame_t_sim"])
            box = c["box"]
            peds = [i for i in fr["instancias"] if i["classe"] == "pedestre"]
            vits = [i for i in fr["instancias"] if i["classe"] == "vitima"]
            ip = max((iou(box, p["bbox"]) for p in peds), default=0.0)
            if not vits:
                print("  ", r["run"], "SEM vitima no quadro")
                continue
            xc = (box[0] + box[2]) / 2
            v = min(vits, key=lambda i: abs((i["bbox"][0] + i["bbox"][2]) / 2 - xc))["bbox"]
            print("  ", r["run"], c["classe_instancia"], "iou_ped %.3f" % ip,
                  "dx1 %.1f dx2 %.1f px" % (abs(box[0] - v[0]), abs(box[2] - v[2])),
                  "y1_modelo/y1_vitima %.2f" % (box[1] / v[1]))

    print("== G. sessoes de GT (boots) por seed, 48 missoes do desenho")
    d = collections.defaultdict(set)
    for r, _, _ in dados:
        if r["condicao"] != SWEEP2:
            d[int(r["seed"])].add(r["gt_session_id"])
    print(" ", {k: len(v) for k, v in sorted(d.items())})


if __name__ == "__main__":
    main()
