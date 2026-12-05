# Figuras do artigo: como regenerar

Fontes em `figures/src/`; saidas (PDF vetorial + PNG de pre-visualizacao) em `figures/`.

| Figura | Fonte | Comando (raiz do repo do artigo) | Largura |
| --- | --- | --- | --- |
| Fig. 1 arquitetura (`fig1_arquitetura.pdf`) | `src/fig1_arquitetura.d2` (D2, grade 5x3) | `python <repo-pai>/.zcode/skills/figuras-artigo/scripts/render.py figures/src/fig1_arquitetura.d2` | dupla (`figure*`, `\textwidth`), fonte ~8,7 pt |
| Fig. 3 confirmacao c01 (`fig3_confirmacao_c01.pdf`) | `src/fig3_confirmacao_c01.py` (matplotlib) | `python figures/src/fig3_confirmacao_c01.py [--evidencia <.../person_found>]` | coluna (`\columnwidth`, 3,5 in), fonte 8 pt |
| Cenario da c02 (`fig_cenario_c02.pdf`) | `src/fig_cenario_c02.py` (matplotlib) | `python figures/src/fig_cenario_c02.py` | dupla (`figure*`, `0,93\textwidth`), fonte 8 pt |
| Confirmacao da c02 (`fig_confirmacao_c02.pdf`) | `src/fig_confirmacao_c02.py` (matplotlib) | `python figures/src/fig_confirmacao_c02.py` | coluna (`0,96\columnwidth`, 3,3 in), fonte 8 pt |

Notas:

- D2 (`winget install Terrastruct.D2`). A Fig. 1 usa `grid-columns`/`grid-rows`: as celulas sao preenchidas
  coluna a coluna na ordem de declaracao (blocos `b1..b4` invisiveis ocupam celulas vazias). Aumentar o texto dos
  rotulos exige aumentar `horizontal-gap`, senao as pontas de seta somem.
- Cenario da c02: tres JPG de `npl-drone-tracking/docs/img/` (`cenario_deslizamento_vista_geral`,
  `cenario_deslizamento_drone_10m`, `cenario_deslizamento_isaac_voo_6m`). Nenhuma imagem e ilustrativa:
  todas saem da mesma cena USD das campanhas. NAO usar `drone_sar_quad_*.jpg` para representar o veiculo —
  a campanha voou o Iris original (`config/sim.yaml`: `visual_usd: ""`).
- Confirmacao da c02: `runs/search_evidence/search_20261204_034127/target_step_009.{png,json}`
  (run_008_2, hibrido, seed 2, passo 9, z = 5,00 m). As cinco caixas vem do JSON de evidencia e as
  classes do ground truth por quadro (`runs/c02_deslizamento/run_008_2/gt_frames.jsonl`,
  `chave_ns` 229032000000), casadas por IoU dentro do script. Nada e posicionado a mao.
- Fig. 3: usa `runs/search_evidence/search_20261203_095023/person_found.{png,json}` do repo tracking
  (run_015_4 da c01, varredura fixa). A distancia 1,58 m vem de `runs/c01_deslizamento/repontuacao_projecao.csv`
  (`dist_vitima_m`); o marcador da vitima deitada e posicionado a mao (`VITIMA_PX`). Para outra run, ajuste
  `--evidencia`, `CROP`, `VITIMA_PX` e `DIST_VITIMA_M` no script.
