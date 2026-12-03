# Figuras do artigo: como regenerar

Fontes em `figures/src/`; saidas (PDF vetorial + PNG de pre-visualizacao) em `figures/`.

| Figura | Fonte | Comando (raiz do repo do artigo) | Largura |
| --- | --- | --- | --- |
| Fig. 1 arquitetura (`fig1_arquitetura.pdf`) | `src/fig1_arquitetura.d2` (D2, grade 5x3) | `python <repo-pai>/.zcode/skills/figuras-artigo/scripts/render.py figures/src/fig1_arquitetura.d2` | dupla (`figure*`, `\textwidth`), fonte ~8,7 pt |
| Fig. 3 confirmacao c01 (`fig3_confirmacao_c01.pdf`) | `src/fig3_confirmacao_c01.py` (matplotlib) | `python figures/src/fig3_confirmacao_c01.py [--evidencia <.../person_found>]` | coluna (`\columnwidth`, 3,5 in), fonte 8 pt |

Notas:

- D2 (`winget install Terrastruct.D2`). A Fig. 1 usa `grid-columns`/`grid-rows`: as celulas sao preenchidas
  coluna a coluna na ordem de declaracao (blocos `b1..b4` invisiveis ocupam celulas vazias). Aumentar o texto dos
  rotulos exige aumentar `horizontal-gap`, senao as pontas de seta somem.
- Fig. 3: usa `runs/search_evidence/search_20261203_095023/person_found.{png,json}` do repo tracking
  (run_015_4 da c01, varredura fixa). A distancia 1,58 m vem de `runs/c01_deslizamento/repontuacao_projecao.csv`
  (`dist_vitima_m`); o marcador da vitima deitada e posicionado a mao (`VITIMA_PX`). Para outra run, ajuste
  `--evidencia`, `CROP`, `VITIMA_PX` e `DIST_VITIMA_M` no script.
