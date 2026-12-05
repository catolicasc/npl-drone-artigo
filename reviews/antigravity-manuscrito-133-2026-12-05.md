# Parecer de Revisão Crítica — MissionAgent (Rodada #133, 8 páginas, ICUAS)

- **Alvo:** ICUAS (IEEE, duas colunas, `ieeeconf`, limite de 8 páginas, revisão single-blind).
- **Manuscrito auditado:** `npl-drone-artigo` na `main`, commit **`1d27ef7`** (gitlink do repositório pai em `3c0ea0a`), contra `npl-drone-tracking` em **`e1f8f3f`** (86 manifests em `runs/c02_deslizamento/`: 48 válidos pré-emenda + 12 válidos `varredura_fixa[emenda2]` + 26 inválidos por infraestrutura), `protocolo.md` (erratas 1–7 e Emendas 1–2), código-fonte (`ros_tools.py`, `postura_caixa.py`), `results/c02_deslizamento/*.csv`, `results/c01_deslizamento/*.csv`, `driver_*.out`, e as três figuras atuais do manuscrito (`fig1_arquitetura.png`, `fig_cenario_c02.png`, `fig_confirmacao_c02.png`).
- **Comparação de linha de base:** parecer anterior desta mesma revisão independente em `npl-drone-artigo/reviews/antigravity-manuscrito-128-2026-12-04.md` (commit `dce38ed`, média **5,2/10**, "revisão maior").
- **Data do parecer:** 2026-12-05.
- **Papel:** Revisor independente (nenhum arquivo do manuscrito, código ou dados foi editado; entrega restrita a este parecer na branch `review/antigravity-manuscrito-133`).

---

## 1. Veredito e Rubrica IEEE

### Veredito: **Ajustes menores (bloqueantes antes da submissão — NÃO submeter o commit `1d27ef7` como está)**

O manuscrito avançou de forma substancial desde a rodada #128 (`5,2/10`): a **Emenda 2** foi coletada e reportada com transparência exemplar (`H3e2`, família própria pré-registrada $k=1$, $p=1{,}0000$), o título removeu `"Closed-Loop"`, a tese mudou para um terreno muito mais defensável (*empate em recall, ganho em precisão e redução de 4× em chamadas de visão*), CloudTrack (ICRA 2025), Shrinking POMCP (ICAA 2024) e HERIDAL (IJCV 2019) entraram no `ref.bib`, o artefato `y/10` do `vlm_only` e a separabilidade `w/h` foram declarados, e duas figuras informativas (`fig_cenario_c02` e `fig_confirmacao_c02`) substituíram o gráfico redundante de barras.

**Contudo, o commit `1d27ef7` NÃO está pronto para submissão**, por **dois blocos de defeitos objetivos que não exigem nenhum voo novo para corrigir**:

1. **Duas afirmações factualmente falsas no coração da tese nova + três perdas de porte da branch `exec/sonnet-reenquadramento-133` (`9212b0f`) que NÃO chegaram à `main` (`1d27ef7`):**
   - `methodology.tex:89–90` afirma que a varredura emendada *"traverses the whole grid and records every confirmation, **as the agent conditions do**"*, e `results.tex:97–99` afirma *"The gap is the stopping rule, not the altitude: **a false confirmation ends the sweep but not an agent mission**"*. **Ambas são falsas** (verificado em `ros_tools.py:1239–1308`, nos 48 manifests e contraditas pela própria linha `results.tex:108–109`: *"No mission had both a true and a false confirmation"*). Além disso, *"not the altitude"* é refutado pelos próprios dados da Emenda 2: a 3\,m apenas **4/12** seeds tiveram alguma confirmação verdadeira nos 8 yaws (0/12 na primeira detecção; 6 TPs vs. 43 FPs), enquanto **8/12** seeds só acharam a primeira vítima a **6\,m (6 seeds)** ou **9\,m (2 seeds)**, e `YOLO-only` (mesmo detector, mesma política `"any person"` e **mesma parada na 1ª confirmação**) fez **4/12 a 5\,m** contra **0/12 a 3\,m**.
   - **Perdas de porte ausentes da `main` (`1d27ef7`), embora assumidas como presentes no pedido de revisão:** (i) **`4,67 ± 3,03`** FPs antes da primeira confirmação verdadeira **não aparece em nenhum `.tex` de `1d27ef7`** (estava em `9212b0f` e ficou de fora do porte), deixando o `0 vs. 11` completamente exposto à objeção de que a varredura percorre 24 pontos enquanto o Hybrid para na 1ª confirmação; (ii) os detalhes que provam o artefato `y/10` do `vlm_only` (**10/10** em quadros com vítima real, **0/10** sobre pedestre / `IoU = 0,000`, `x` casando até **6,2\,px** de 960, fator **5,4×** na 7ª falha, e **5/12** aplicando `y/10` uniformemente) também ficaram de fora de `1d27ef7`; (iii) o fato de a regra de parada nunca ter constado do protocolo congelado também não entrou em `1d27ef7`.
2. **Erros factuais facilmente verificáveis em Related Work, Table I, Fig. 1, Limitation (iii) e Appendix:**
   - **Table I (`related_work.tex:124`)** rotula a avaliação do **CloudTrack** (ICRA 2025) como **`qualitative`** — **falso** (há avaliação quantitativa em tabelas no SARD — mAP/recall — e no Referring VOT22 — mIoU/FPS em Jetson Orin NX e Raspberry Pi 4 — além de voos reais).
   - **Positioning (`related_work.tex:84–85`)** mantém *"none is reported to combine four elements in one system **evaluated in closed loop**"*, contradizendo a própria Table I (`CL: $\circ^{e}$`) 43 linhas abaixo.
   - **`related_work.tex:55–57`** mantém a impossibilidade conceitual em `adaptive2025detector` (*"a VLM verifier over the detector's candidates raises mean recall by 19.1 percentage points"* sem mencionar o limiar adaptativo do detector).
   - **`appendix.tex:23–24, 94–100`** está **obsoleto após a Emenda 2**: aponta o dado final para o commit **`db2b912`** (pré-Emenda 2, sem nenhuma das 12 missões novas; o commit real é **`e1f8f3f`**) e declara **`74 manifests read, 48 valid`** (hoje são **86 manifests, 60 válidos** = 48 + 12 A2).
   - **Fig. 1 (`fig1_arquitetura.pdf`/`d2`)** segue inalterada da rodada #128 (`YOLO` dentro de `Isaac Sim`; `"Serial guards"` contradizendo a legenda).
   - **Achado novo nos dados brutos (`run_074_12` e cadeia causal da Limitação iii):** `discussion.tex:35–38` diz que o timeout de desarme nas seeds 5 e 6 ocorreu *"with no VLM involved in the wait"*, omitindo que **ambos os únicos timeouts de desarme da campanha** seguiram imediatamente a quedas de VLM `HTTP 429` em voo (`run_017_5` e `run_022_6`, esta última encerrada no ar em $z = 1{,}61$\,m sem `land`/`safe_abort`, antes da Errata 6). Além disso, em `run_074_12` (`yolo_only`, seed 12, válida), o drone **começou e voou toda a missão a 5,0\,m da origem** (`x = 4,992 m, y = 0,022 m, z = 0,170 m`) por herança do `goto_relative` de `run_073_12` (`vlm_only`) no mesmo boot — contradizendo `methodology.tex:58` (*"spawns at the origin"*) sem declaração.
   - **Ausência de URL pública** (`introduction.tex:26–27`: *"available from the authors on request"*) em venue single-blind cujo diferencial declarado é pré-registro e reprodutibilidade auditável.

> **Calibração realista (informação para decisão do pesquisador):**
> - **Nota de `1d27ef7` hoje:** **6,2/10** (ajustes menores bloqueantes — risco alto de rejeição se submetido com as contradições factuais acima).
> - **Teto após aplicar MF-1 a MF-7 (custo = 0 voo novo, só texto/Fig. 1/apêndice + URL Zenodo/OSF/GitHub congelada):** **~7,0–7,3/10** — candidato legítimo e honesto ao ICUAS.
> - **Teto estrutural que texto NÃO remove:** sem um braço `yolo_only + filtro w/h` ou YOLO de 2 classes, toda a vantagem de precisão medida (`H2`: 0 vs. 0,67; `A2`: 0 vs. 11,00 / 4,67) continua sendo contra baselines cegos à postura quando `w/h > 1,4` separa **225/225 (100%)** das caixas casadas por `IoU ≥ 0,5` das duas amostras combinadas (`0,06–1,35` vs. `1,48–6,40`). Isso é risco residual legítimo de ~35–45% de rejeição que cabe ao pesquisador aceitar (submeter após MF-1–MF-7) ou fechar com meia jornada de simulação antes do prazo.

### Rubrica IEEE (1–10) — Commit `1d27ef7` vs. Rodada #128 (`dce38ed`)

| Critério | #128 | **`1d27ef7`** | Pós MF-1..7 (0 voo) | Justificativa objetiva para `1d27ef7` |
| --- | :---: | :---: | :---: | --- |
| **Originalidade** | 4,0 | **5,5** | ~6,0 | A tese nova (precisão + 4× menos chamadas de visão em recall empatado sob protocolo pré-registrado + diagnóstico do piloto) é bem mais sólida e honesta que `12/12 vs. 0/12`. Segue limitada por voo estacionário (sem busca espacial), guardas não exercitadas (0/48 clamps) e ausência de baseline geométrico (`w/h`) ou detector de 2 classes. |
| **Relevância** | 7,0 | **7,5** | ~7,5 | Enquadramento alinhado ao ICUAS (título honesto sem "Closed-Loop", foco em verificação detector→VLM em SAR aéreo). Perde pontos porque a tarefa executada é varredura em hover de 360° sem navegação horizontal, obstáculos ou voo real. |
| **Rigor metodológico** | 4,0 | **5,5** | ~6,5–7,0 | Governança excelente (Emenda 2 com família própria $k=1$ pré-declarada, transparência em `y/10`, `w/h` e desarme). Rebaixado em `1d27ef7` pelas **duas falsidades sobre regra de parada e altitude** (`methodology.tex:89–90`, `results.tex:97–99`), assimetria não declarada da métrica SR (Precision@1 vs. Recall@24), distorção causal na Limitação (iii), deslocamento de 5,0\,m não declarado em `run_074_12`, e confundimento estrutural da política `"any person"`. |
| **Resultados** | 4,0 | **6,0** | ~7,0–7,5 | 100% de fidelidade aritmética nas Tabelas II e III contra os CSVs; reportar `H3e2` ($p=1{,}0000$) é mérito raro; `H1b` segue intocável. Penalizado em `1d27ef7` pela perda de porte de **`4,67 ± 3,03`** (deixando `0 vs. 11` desprotegido), perda de porte das provas de `vlm_only` (`10/10`, `0/10` pedestres, `x ≤ 6,2 px`, `5/12`), e omissão da decomposição 3/6/9\,m da Emenda 2. |
| **Reprodutibilidade** | 6,0 | **6,0** | ~7,5–8,0 | Apêndice detalhado acima da média, **mas regrediu em exatidão após a Emenda 2**: commit errado (`db2b912` em vez de `e1f8f3f`), contagem errada (`74 manifests / 48 valid` em vez de `86 / 60`), ausência de `reescoragem_y.csv`, omissão do aviso da #127 e do idioma português dos prompts, descrição imprecisa dos boots, e **nenhuma URL pública/DOI** em venue single-blind. |
| **Apresentação** | 6,0 | **6,5** | ~7,5 | Prosa enxuta em 8 páginas limpas e excelente acréscimo das Figs. 2 e 3 (`fig_cenario_c02`, `fig_confirmacao_c02`). Penalizado por Fig. 1 ainda errada (`YOLO` em `Isaac Sim`, `"Serial guards"`), CloudTrack como `"qualitative"` na Table I, contradição `"evaluated in closed loop"` em Positioning, frase impossível em `adaptive2025detector`, e contradição interna entre `results.tex:98` e `108–109`. |
| **Média** | **5,2** | **6,2** | **~7,0–7,3** | **Ajustes menores bloqueantes antes de submeter.** |

---

## 2. Respostas Diretas aos 5 Eixos Solicitados

### Eixo 1 — A tese nova se sustenta no texto?

- **(a) O texto leva a conclusão até o fim ou carrega resíduo da tese antiga?**
  - Na maior parte do Abstract, Conclusion e Discussion, a tese nova (*empate em recall, separação em precisão e custo de visão*) está bem assumida. **Porém restam dois defeitos graves e dois resíduos:**
    1. **Erro factual direto em `methodology.tex:89–90` e `results.tex:97–99` (MF-1):** o texto afirma que os braços com agente *"traverse the whole grid and record every confirmation"* e que *"a false confirmation ends the sweep but not an agent mission"*, além de *"The gap is the stopping rule, not the altitude"*. Verificado no código (`ros_tools.py:1239–1308`) e nos 48 manifests: **todos os três braços com agente param na 1ª confirmação** (`n_conf = 1` em 12/12 `yolo_only` e 10/10 `vlm_only` confirmantes; `results.tex:108–109` confirma: *"No mission had both a true and a false confirmation"*). Quando `YOLO-only` ou `VLM-only` emite uma confirmação falsa, `search_for_target` retorna `found=True` com `hint: "agora pode chamar land()"` e a missão **termina imediatamente**. O que não encerra o `Hybrid` é uma **rejeição ou abstenção do VLM antes de confirmar** (que não é confirmação). Quanto à altitude: na Emenda 2 (`run_075_1`–`run_086_12`), a **3\,m** só houve **6 TPs contra 43 FPs** (apenas **4/12** seeds tiveram alguma vítima confirmada no anel inteiro de 3\,m, e **0/12** na primeira confirmação), enquanto **8/12** seeds só acharam a primeira vítima ao subir para **6\,m (6 seeds)** ou **9\,m (2 seeds: seeds 8 e 12)**, e **56/62 (90,3%)** dos TPs ocorreram a 6\,m (19) e 9\,m (37). E comparando `YOLO-only` (5\,m, 4/12) contra `Fixed sweep` pré-emenda (3\,m, 0/12) — que têm **exatamente** o mesmo detector, a mesma política `"any person"` e a mesma parada na 1ª detecção — a diferença é justamente a altitude (e ordem de yaw). O 0/12 resultou da **interação** entre parar na 1ª detecção **e** começar a 3\,m sob `"any person"`.
    2. **Resíduo da tese antiga em `results.tex:92–93`:** *"and it succeeds where the fixed sweep never does (H3)"* ainda soa como afirmação substantiva imediatamente antes do parágrafo seguinte desconstruí-la; convém já qualificar ali como *"the first-hit fixed sweep (H3; evaluated against the full-grid sweep below)"*.
    3. **Resíduo de "closed-loop" em `introduction.tex:20–23, 29–30` e `related_work.tex:84–85`:** a pergunta central ainda promete *"selecting robotic capabilities from new observations"* e o Positioning ainda diz *"evaluated in closed loop"* logo acima da Table I com `$\circ^{e}$`.
- **(b) H3 e H3e2 estão claros quanto ao comparador?**
  - Em grande parte sim nas legendas das Tabelas II e III e na Tabela IV, mas faltam **três ajustes** para blindar contra um revisor cético:
    1. Na Table III (`results.tex:65`), rotular H3 como `SR vs.\ fixed sweep (first hit) (pp)` (hoje está só `fixed sweep`, menos explícito que na branch `9212b0f`).
    2. **Explicitar a assimetria operacional de SR entre os braços:** nos 4 braços que param na 1ª confirmação (`n_conf ≤ 1`), **SR é precisão@1 × taxa de confirmação** (1 único FP mata a missão e zera SR). No `Fixed sweep [A2]` (`n_conf` = 13 a 18 por missão, média 16,17), **SR é recall@24 pontos** (basta 1 acerto entre ~16 alarmes para pontuar SR = 100%, mesmo com 14 FPs!). Sem declarar essa distinção em uma frase, o revisor cético perguntará *"como uma varredura com 14 alarmes falsos na mesma missão ganha 100% de Success Rate?"*.
    3. Em `methodology.tex:161`, explicitar *"gives $p=0.28$ in non-inferiority"* para não colidir visualmente com $p=1{,}0000$ de H3e2 (McNemar unilateral) na página seguinte.
- **(c) A comparação de FP é defensável — e `4,67 ± 3,03` é suficiente?**
  - **Alerta crítico de porte:** **`4,67 ± 3,03` NÃO ESTÁ NO MANUSCRITO `1d27ef7`!** Verifiquei por busca textual em `root.tex` e em todos os `sections/*.tex`: 0 ocorrências. Ele existia na branch `exec/sonnet-reenquadramento-133` (`9212b0f`) e foi perdido no porte para `main`.
  - **Verificação independente dos dados da Emenda 2:** confirmei nos 12 manifests (`run_075_1`–`run_086_12`) que os FPs antes da 1ª confirmação verdadeira são `[3, 3, 4, 3, 1, 5, 4, 11, 2, 4, 6, 10]` → total **56** (contra **76** FPs emitidos *após* a 1ª confirmação verdadeira!), média **`4,67 ± 3,03`** (mín. 1, máx. 11; **12/12 seeds tiveram ≥ 1 FP antes do 1º TP**; 1ª confirmação falsa em 12/12 missões).
  - **Julgamento substantivo:** só `0 vs. 11,00` **NÃO é defensável** (76/132 FPs ocorrem depois de a vítima já ter sido encontrada!). Restaurar **`4,67 ± 3,03`** é **obrigatório**, mas um revisor muito atento ainda apontará que **40/56 (71,4%)** desses FPs pré-TP ocorreram a **3\,m** (altitude inicial abaixo dos 5\,m dos agentes). Para fechar **ambas** as objeções em ~2 linhas (custo zero de voo), reporte a tríade completa: (i) `11,00 ± 2,63` FPs/missão na grade inteira (`62/194 = 32,0%` de precisão por confirmação vs. `12/12 = 100%` no Hybrid), (ii) **`4,67 ± 3,03`** FPs antes da 1ª confirmação verdadeira (`1` a `11`, 12/12 seeds ≥ 1), e (iii) mesmo descartando 3\,m, a **6\,m e 9\,m** a varredura ainda acumulou **89 FPs contra 56 TPs (`38,6%` de precisão)** — além dos `8/12` FPs de `YOLO-only` a 5\,m sob a mesma parada no 1º acerto.

### Eixo 2 — Os três achados anteriores, agora declarados — ficaram honestos?

1. **Coordenada do `vlm_only` (`results.tex:114–121`, `discussion.tex:15–19`):**
   - **Parcialmente honesto, enfraquecido por perda de porte.** O parágrafo em `discussion.tex:15–19` está excelente e honesto (explica a inversão de direção contra `vlm_only` e por que `Hybrid` é imune). Mas `results.tex:114–121` perdeu, no porte da `9212b0f` para `1d27ef7`, **quatro fatos verificados essenciais**: (a) **10/10** confirmações ocorreram em quadros com vítima real e **0/10** sobrepuseram pedestre (**IoU = 0,000** contra pedestres); (b) a coordenada horizontal `x` casou com a vítima dentro de **6,2\,px de 960** (verificado: `dx1 ≤ 4,6 px`, `dx2 ≤ 6,2 px`, centro `≤ 2,4 px` em 10/10 — é isso que *prova* que o VLM achou a vítima e errou a escala de `y`); (c) o fator na 7ª falha (`run_013_4`) foi **5,4×** em `y1`; e (d) aplicar `y/10` uniformemente a todas as 10 confirmações dá **5/12** (porque as 3 que passaram como vieram deixam de passar). Além disso, Abstract (`root.tex:109`) e Introduction (`introduction.tex:57`) citam `3/12` sem uma cláusula mínima de ressalva (MF-5).
2. **Regra de parada da varredura e o fato de nunca ter constado do protocolo congelado:**
   - **NÃO ficou honesto/completo em `1d27ef7`.** Primeiro, a declaração de que a regra de parada nunca constou do `protocolo.md` congelado (existindo apenas em `baseline_varredura.py`) **não aparece em nenhum `.tex` de `1d27ef7`** (outra perda de porte!). Segundo, `methodology.tex:89–90` e `results.tex:97–99` atribuem falsamente a diferença a *"a false confirmation ends the sweep but not an agent mission"* e negam o papel da altitude (MF-1).
3. **Separabilidade geométrica (`w/h`: 36 vs. 189 caixas, e deixar `IoU > 0` / 193 fora):**
   - **Todos os números conferem 100% com os manifests:**
     - Amostra 1 (36 caixas confirmadas pré-emenda: 12 Hybrid, 12 YOLO-only, 12 sweep 1º acerto): 20 pedestres em **`0,059–1,353`**, 16 vítimas em **`2,993–4,884`**, folga **`1,640`**.
     - Amostra 2 (189 de 194 confirmações da Emenda 2 casadas por **`IoU ≥ 0,5`**): 127 pedestres em **`0,212–1,265`**, 62 vítimas em **`1,476–6,400`**, folga **`0,212 ≈ 0,22`**. As duas amostras são de fato disjuntas, e `discussion.tex:55–56` declara isso claramente.
     - Smoke test (`validacao_postura_c02.md`): 651 caixas (275 `lying`, 376 `standing`), recall `lying` 55,3%, `unknown` em 123/275 = **44,7% (≈ 45%)** das vítimas, 1 troca em 651 (1 pedestre→vítima, 0 vítima→pedestre). Conferido 100%.
   - **Concordo em deixar `IoU > 0` (193 caixas, pedestre até `1,84`) fora do texto?** **SIM, concordo** — e verifiquei exatamente por quê nos dados brutos: a caixa que sobe o máximo de pedestre de `1,265` para `1,838` é `run_079_5`, `idx=0`, `yolo_box = [57.0, 0.0, 70.6, 7.4]`, `gt_box = [24.0, 0.0, 69.0, 4.0]`, **`IoU = 0,206`**, ou seja, uma lasca de **7,4 pixels de altura cortada na borda superior `y = 0`** (o topo da cabeça de `pedestrians_0`, de 4 px de altura no GT!). Misturar casamentos com `IoU = 0,20` violaria o critério pré-registrado (`IoU ≥ 0,5`) **e**, ironicamente, favoreceria os autores (fazendo `w/h` parecer sobreposto); deixá-la fora é tanto fiel ao protocolo quanto **conservador contra os autores**.
   - **Dois pequenos ajustes recomendados (Should-fix 1):** (a) escrever *"189 of 194 Amendment 2 confirmations matched at IoU $\ge 0.5$"* para fechar a aritmética com `62 TP + 132 FP = 194` (explicando que 5 confirmações ficaram abaixo de 0,5); (b) remover o exemplo *"a threshold of 2 would label victims between 1.48 and 2.00 as pedestrians"* (`discussion.tex:57`) — o código (`postura_caixa.py:56`) usa `RAZAO_DEITADA_MIN = 1.2`, não `2.0`, e um limiar de **`1,4`** separa **225/225 (100%)** das duas amostras combinadas (`≤ 1,35` vs. `≥ 1,48`). Citar `"2"` soa como espantalho desnecessário; basta dizer que a folga cai de `1,64` para `0,22` (`1,26` vs. `1,48`), estreitando a margem sob variação de altitude e ponto de vista, sem descartar o filtro `w/h`.

### Eixo 3 — Limitação do desarme (`run_023_6`) e a fusão da Limitação (iii)

- **A declaração de `run_023_6` é suficiente ou deveria invalidar a run?**
  - **NÃO invalidar `run_023_6` retroativamente.** Três razões objetivas verificadas:
    1. O protocolo congelado (`protocolo.md` §4) não definia timeout de desarme como critério de exclusão (essa regra só entrou na Emenda 2, em 2026-12-05). Invalidar após ver o desfecho violaria o pré-registro.
    2. Nos arquivos de `run_023_6` (`manifest.json`, `pose.csv`), a aeronave iniciou no solo (`z = -0,022 m`), subiu normalmente até `z_max = 4,955 m`, completou os 5 passos com `0` setpoints recusados/clampados e confirmou `/World/Victims/victim_2` em `16,61 s` com `IoU = 0,821`.
    3. **Manter `run_023_6` é conservador a favor da baseline (`YOLO-only`), não do `Hybrid`:** como `run_023_6` é uma das 4 vitórias de `YOLO-only` (`FP = 0, SR = 1`, empatada com `Hybrid` na seed 6), excluir a seed 6 deixaria **H2 idêntico** (ainda 8 diferenças negativas e 0 positivas → Wilcoxon exato $p = 0{,}003906$) e **S1 idêntico** (8/0 discordantes → McNemar $p = 0{,}007812$), enquanto derrubaria o SR de `YOLO-only` de `4/12 (33,3%)` para `3/11 (27,3%)` e subiria seu TTD médio entre sucessos de `19,6 s` para `20,6 s`.
- **Contudo, a fusão da Limitação (iii) (`discussion.tex:34–44`) tem um erro causal e uma omissão grave (MF-7):**
  1. **Causalidade invertida em `"with no VLM involved in the wait"` (`discussion.tex:38`):** conferi todos os `driver*.out` e manifests: em > 70 transições de toda a campanha, **os únicos dois timeouts de desarme** ocorreram **imediatamente após quedas de VLM `HTTP 429` em voo** (`run_017_5` `hibrido` antes de `run_018_5`, e `run_022_6` `vlm_only` antes de `run_023_6`, sendo que `run_022_6` terminou em erro **no ar a `z = 1,61 m`** sem `land`/`safe_abort`, pois antecedia a Errata 6!). É correto dizer que falhas de infraestrutura não são restritas ao VLM em princípio (PX4/MAVROS/Isaac podem falhar e o flag `armed` travado é estado do autopiloto), **mas** afirmar *"with no VLM involved in the wait"* esconde o gatilho real (a interrupção por `HTTP 429` sem pouso!).
  2. **Omissão do deslocamento inicial em boots compartilhados (`run_023_6`, `run_019_5` e sobretudo `run_074_12`!):**
     - `run_023_6` (`yolo_only`, seed 6, válida) iniciou a **`0,63 m`** da origem (`(-0,210; 0,592; -0,022)`) após a queda de `run_022_6`;
     - `run_019_5` (`varredura_fixa`, seed 5, válida) iniciou a **`0,88 m`** da origem (`(0,464; 0,751; -0,024)`) após `run_017_5`;
     - **Achado novo crítico:** **`run_074_12` (`yolo_only`, seed 12, válida)** iniciou e voou toda a missão a **`4,99 m` da origem** (`pos0 = (4,992; 0,022; 0,170)`), porque `run_073_12` (`vlm_only`, seed 12) executou `goto_relative` (+5\,m em X) e pousou ali no mesmo boot (`c5d50afa`) sem reposicionar o drone! Isso contradiz literalmente `methodology.tex:58` (*"spawns at the origin"*) e precisa ser declarado em uma frase.

### Eixo 4 — O que ainda incomoda

1. **Sem URL pública (`introduction.tex:26–27`: *"available from the authors on request"*):**
   - **Peso para o ICUAS: ALTO (crítico para *este* artigo).** Em conferências IEEE single-blind, muitos artigos de robótica não liberam código — **mas este artigo ancora sua reivindicação central no título (*"A Pre-Registered Comparison"*), no Related Work (*"Our contribution is not the cascade but the pre-registered measurement"*) e num Apêndice de 1 página repleto de hashes de commit (`e7515c6`, `db2b912`), `sha256` de pesos, nomes de repositórios internos e comandos CLI**. Imprimir caminhos privados e commits congelados enquanto o rodapé diz *"on request"* convida desconfiança imediata do revisor. **Recomendação prática:** se os repositórios completos de simulação não puderem ficar públicos já, publicar antes da submissão ao menos um **pacote congelado (Zenodo / OSF / GitHub público somente leitura)** contendo `protocolo.md` (com log git provando as datas do congelamento e das emendas), os CSVs agregados, os 86 manifests e `agregar_runs.py`, e colocar o DOI/URL no rodapé 1 e no Apêndice (MF-4).
2. **FlySearch e QuadAgent ainda ausentes do `ref.bib`:**
   - **QuadAgent (preprint arXiv 2026):** **NÃO enfraquece** nenhum argumento central. É preprint não arbitrado; seria apenas um bônus para comentar a granularidade síncrona de `search_for_target`. Não vale sacrificar nada para encaixá-lo em 8 páginas.
   - **FlySearch (Pardyl et al., NeurIPS 2025 Datasets & Benchmarks):** **enfraquecimento MODERADO (desejável, mas não bloqueante).** Como trabalho arbitrado em conferência flagship sobre busca aérea ativa com VLMs em 3D (UE5), citá-lo em 1 frase fortaleceria tanto a justificativa de construir cenário próprio (PX4/ROS 2/deslizamento com pedestres) quanto o enquadramento de focar na confirmação em hover (já que VLMs falham em exploração ativa no FlySearch). Ainda assim, com 40 referências fortes já presentes (CloudTrack, OnFly, ViSA, See Point Fly, WareFly-VLA, Shrinking POMCP), sua ausência não derruba o artigo — **muito menos do que o erro factual de chamar CloudTrack de `"qualitative"` na Table I (MF-3)!**
3. **`"none is reported to combine four elements in one system evaluated in closed loop"` (`related_work.tex:84–85`):**
   - **DEVE SAIR (MF-3).** Além de ser o clássico tropo frágil de interseção de 4 características (facilmente atacável via CloudTrack + OnFly), **essa frase tem um erro factual interno**: ela diz *"evaluated in closed loop"* logo acima da Table I que classifica o próprio `MissionAgent` como **`$\circ^{e}$`** (replanejamento não exercitado)! Trocá-la por uma frase descritiva direta (sem afirmar lacuna nem `"evaluated in closed loop"`) ainda economiza ~1 linha.

### Eixo 5 — Visão Adversarial: o que um revisor cético do ICUAS ataca primeiro

Em ordem de impacto letal nesta versão (`1d27ef7`):

1. **Contradição factual interna sobre a regra de parada e altitude (`methodology.tex:89–90`, `results.tex:97–99` vs. `results.tex:108–109`):** *"Vocês dizem que uma confirmação falsa não encerra missão de agente e que o problema não foi a altitude — mas 10 linhas abaixo dizem que nenhuma missão teve confirmação verdadeira e falsa juntas (ou seja, os 8 FPs do `YOLO-only` e 7 FPs do `VLM-only` ENCERRARAM as missões!), e o `YOLO-only` a 5\,m fez 4/12 sob a mesma regra que deu 0/12 a 3\,m!"*
2. **Comparação `0 vs. 11` FPs sem controle por parada (por causa da perda de porte de `4,67 ± 3,03`) + SR = 100% com 14 FPs:** *"É claro que a varredura emendada tem 11 FPs: vocês a obrigaram a voar 24 pontos sem parar, enquanto o Hybrid para na 1ª confirmação! E como 14 alarmes falsos numa missão ainda contam como 100% de sucesso?"*
3. **O ataque estrutural de `w/h` e YOLO 2-classes (continua sendo o maior risco científico real):** *"Na própria Fig. 3 e na Limitação (v), TODAS as 225 caixas casadas por `IoU ≥ 0,5` das duas amostras combinadas (`0,06–1,35` vs. `1,48–6,40`) são 100% linearmente separáveis por `w/h > 1,4` a 0\,ms e sem 26 falhas HTTP 429 — e vocês já tinham rótulos de 2 classes do anotador para treinar o YOLOv8s! Por que usar um VLM em nuvem de 4\,s por chamada só para separar pessoa em pé de pessoa deitada?"*
4. **Erros factuais de credibilidade verificáveis em 2 minutos:** CloudTrack listado como `"qualitative"` na Table I; `"evaluated in closed loop"` contradizendo `$\circ^{e}$` na mesma página; `adaptive2025detector` afirmando que verificador sobre candidatos fixos sobe recall em +19,1 pp; Fig. 1 com `YOLO` dentro do `Isaac Sim` e `"Serial guards"` contra a própria legenda; Apêndice apontando commit `db2b912` e `74 manifests` quando o artigo reporta 60 missões válidas da Emenda 2; e *"available on request"* para um estudo cuja principal marca é o pré-registro.
5. **Voo estacionário (`≤ 0,14 m`) + carryover de posição de 5,0\,m em `run_074_12` + guardas nunca testadas (0 clamps):** *"O drone decolou, girou no lugar e pousou em 59/60 missões; na única vez que se moveu 5\,m (`vlm_only` seed 12), contaminou o ponto de partida da missão seguinte (`yolo_only` seed 12, que voou a 5\,m da origem!); e as guardas de segurança nunca foram acionadas uma única vez."*

---

## 3. Must-Fix (em ordem de gravidade)

> **Orçamento de espaço:** o manuscrito está exatamente no teto de 8 páginas (folga ≈ 0 linhas). Os ajustes abaixo foram redigidos de forma compacta; o espaço líquido de MF-1/MF-2/MF-5 (~4–6 linhas) pode ser recuperado sem perda de conteúdo comprimindo 2–3 linhas repetitivas da Conclusion (`conclusion.tex:9–13` repete números já dados em Abstract, Intro e Results), removendo a redundância de Positioning (MF-3, −1 linha), e substituindo a lista extensa de 23 IDs de `appendix.tex:109–113` por contagem por condição + referência ao `runs.csv` (se necessário, libera ~4 linhas).

### MF-1 [CRÍTICO / BLOQUEANTE] — Corrigir duas falsidades factuais sobre regra de parada dos agentes e altitude, declarar a ausência da regra no protocolo congelado e explicar a assimetria operacional da métrica SR

- **Arquivo e linha:** `sections/methodology.tex:88–90`; `sections/results.tex:92–103`.
- **O que está escrito (verbatim):**
  - `sections/methodology.tex:88–90`:
    `Amendment~2 (Appendix), declared before any mission ran under it, drops that stopping rule: the amended sweep traverses the whole grid and records every confirmation, as the agent conditions do. We report both arms.`
  - `sections/results.tex:92–103`:
    `positives than YOLO-only (H2); and it succeeds where the fixed sweep never does (H3).`
    `\textbf{What the sweep's 0/12 measured.} All 12 sweep missions stopped at the first altitude, 3\,m, each on a pedestrian, 11 of them with no victim in the frame; none reached 6 or 9\,m. The gap is the stopping rule, not the altitude: a false confirmation ends the sweep but not an agent mission, and the full grid passes 3, 6, and 9\,m, bracketing the agents' 5\,m. Under Amendment~2 the sweep covers all 24 points and finds a victim in 12/12, with a TTD 6\,s above Hybrid's (31.8\,s against 25.9\,s) and 11.00 $\pm$ 2.63 false positives per mission against 0.00. H3e2 is thus not demonstrated ($p=1.0000$): against a sweep that does not stop, Hybrid wins on precision, not on success.`
- **Por que está errado (verificado no código e nos dados):**
  1. Em `ros_tools.py:1239–1308`, `search_for_target` retorna imediatamente na **1ª confirmação** em **todos os três braços com agente** (`Hybrid`, `VLM-only`, `YOLO-only`), e o agente pousa e chama `complete_task`. Nos 48 manifests, `n_conf ≤ 1` em 36/36 missões de agente; todos os 8 FPs do `YOLO-only` e 7 FPs do `VLM-only` **encerraram a missão** (`results.tex:108–109` diz *"No mission had both a true and a false confirmation"*). Portanto *"as the agent conditions do"* e *"a false confirmation ends the sweep but not an agent mission"* são **factualmente falsas**.
  2. *"not the altitude"* é refutado pelos dados: `YOLO-only` (5\,m, mesma parada na 1ª detecção, mesma política `"any person"`) fez **4/12** vs. **0/12** do sweep a 3\,m; e nas 12 missões da Emenda 2 (`run_075_1`–`run_086_12`), a **3\,m** apenas **4/12** seeds tiveram alguma vítima confirmada (6 TPs vs. 43 FPs; 0/12 no 1º acerto), **8/12** seeds só acharam a 1ª vítima a **6\,m (6)** ou **9\,m (2)**, e **56/62 (90,3%)** dos TPs ocorreram a 6\,m (19) e 9\,m (37).
  3. O texto perdeu a informação essencial de que a parada na 1ª detecção existia apenas no script (`baseline_varredura.py`), nunca no `protocolo.md` congelado (§2).
  4. Sem explicitar que nos braços com parada SR exige acerto na única confirmação (Precision@1) enquanto no `[A2]` SR exige ao menos um acerto entre 13–18 confirmações (Recall@24), `12/12` com `11,00 FP` parece contradição métrica.
- **ANTES / DEPOIS:**
  - *ANTES (`sections/methodology.tex:88–90`):*
    ```latex
    Amendment~2 (Appendix), declared before any mission ran under it, drops that
    stopping rule: the amended sweep traverses the whole grid and records every
    confirmation, as the agent conditions do. We report both arms.
    ```
  - *DEPOIS (`sections/methodology.tex:88–90`):*
    ```latex
    Stopping at the first detection lived in the sweep script, not in the frozen
    protocol text. Amendment~2 (Appendix), declared before any mission ran under
    it, drops that rule so the sweep traverses all 24 points and logs every
    confirmation, whereas the three agent arms still stop at their first
    confirmation. We report both sweep arms.
    ```
  - *ANTES (`sections/results.tex:92–103`):*
    ```latex
    positives than YOLO-only (H2); and it succeeds where the fixed sweep never does
    (H3).

    \textbf{What the sweep's 0/12 measured.} All 12 sweep missions stopped at the
    first altitude, 3\,m, each on a pedestrian, 11 of them with no victim in the
    frame; none reached 6 or 9\,m. The gap is the stopping rule, not the altitude:
    a false confirmation ends the sweep but not an agent mission, and the full grid
    passes 3, 6, and 9\,m, bracketing the agents' 5\,m. Under Amendment~2 the sweep
    covers all 24 points and finds a victim in 12/12, with a TTD 6\,s above
    Hybrid's (31.8\,s against 25.9\,s) and 11.00 $\pm$ 2.63 false positives per
    mission against 0.00. H3e2 is thus not demonstrated ($p=1.0000$): against a
    sweep that does not stop, Hybrid wins on precision, not on success.
    ```
  - *DEPOIS (`sections/results.tex:92–103`, integrando também o MF-2):*
    ```latex
    positives than YOLO-only (H2); and it outperforms the first-hit fixed sweep in
    SR (H3; revisited under Amendment~2 below).

    \textbf{What the sweep's 0/12 measured.} All 12 first-hit sweep missions stopped
    at 3\,m on a pedestrian, 11 with no victim in the frame, never reaching 6 or
    9\,m. A false confirmation ends an agent mission too (YOLO-only and VLM-only
    never emitted both a true and a false confirmation); what trapped the sweep at
    0/12 was stopping on the first ``any person'' hit while starting at 3\,m (versus
    YOLO-only's 4/12 at 5\,m), whereas Hybrid rejects or abstains on pedestrians
    before confirming. Under Amendment~2 the sweep traverses all 24 points (3, 6,
    and 9\,m) and hits a victim in 12/12 missions (first victim at 3\,m in 4/12,
    6\,m in 6/12, 9\,m in 2/12; 56 of 62 true hits at 6--9\,m), with TTD 31.8\,s
    against Hybrid's 25.9\,s. Here SR measures recall over 13--18 logged
    confirmations per mission rather than first-confirmation accuracy, so H3e2 is
    not demonstrated ($p=1.0000$). Hybrid separates on precision: 0.00 against
    11.00 $\pm$ 2.63 false positives per mission overall (62/194 = 32.0\%
    confirmation precision; 56/145 = 38.6\% at 6--9\,m alone), and 4.67 $\pm$ 3.03
    (range 1--11; $\ge 1$ in 12/12 missions) even counting only false positives
    before the sweep's first true confirmation.
    ```

---

### MF-2 [CRÍTICO / BLOQUEANTE] — Restaurar `4,67 ± 3,03` FPs antes da 1ª confirmação verdadeira (perda de porte na `main` `1d27ef7`) e refletir no Abstract/Conclusion

- **Arquivo e linha:** `root.tex:113–115`; `sections/results.tex:99–103` (coberto no DEPOIS do MF-1 acima); `sections/conclusion.tex:11–13`.
- **O que está escrito (verbatim):**
  - `root.tex:113–115`: `Against the amended sweep Hybrid tied in success ($p=1.0000$) and separated on precision, 0 against 11 false positives per mission.`
  - `sections/conclusion.tex:11–13`: `Against a sweep amended to traverse its whole grid, Hybrid tied on success and kept its precision: 0 against 11 false positives per mission.`
- **Por que está frágil:** `4,67 ± 3,03` (verificado: `[3, 3, 4, 3, 1, 5, 4, 11, 2, 4, 6, 10]`, 56 FPs pré-TP vs. 76 FPs pós-TP, 12/12 seeds ≥ 1) **desapareceu no porte de `9212b0f` para `1d27ef7`**. Reportar apenas `0 vs. 11` deixa o artigo vulnerável à objeção trivial de que a varredura percorre 24 pontos sem parar enquanto o Hybrid para na 1ª confirmação.
- **ANTES / DEPOIS:**
  - *ANTES (`root.tex:113–115`):*
    `Against the amended sweep Hybrid tied in success ($p=1.0000$) and separated on precision, 0 against 11 false positives per mission.`
  - *DEPOIS (`root.tex:113–115`):*
    `Against the amended sweep Hybrid tied in success ($p=1.0000$) and separated on precision: 0 against 11.0 false positives per mission (4.67 before the sweep's first true confirmation).`
  - *ANTES (`sections/conclusion.tex:11–13`):*
    `Against a sweep amended to traverse its whole grid, Hybrid tied on success and kept its precision: 0 against 11 false positives per mission.`
  - *DEPOIS (`sections/conclusion.tex:11–13`):*
    `Against the full-grid sweep, Hybrid tied on success and kept its precision: 0 against 11.0 false positives per mission (4.67 before the first true hit).`

---

### MF-3 [ALTO / BLOQUEANTE] — Corrigir 3 erros factuais em `related_work.tex` e Table I (CloudTrack `"qualitative"`, `"evaluated in closed loop"` em Positioning, `adaptive2025detector`)

- **Arquivo e linha:** `sections/related_work.tex:54–57`, `83–88`, `107–108`, `124`, `128`.
- **O que está escrito (verbatim):**
  - `related_work.tex:54–57`: `Cascading a fast detector with a VLM verifier is documented outside robotics: in endoscopy a VLM verifier over the detector's candidates raises mean recall by 19.1 percentage points over ten model--dataset pairs, with a 78\,ms pipeline~\cite{adaptive2025detector}`
  - `related_work.tex:83–88`: `\textbf{Positioning.} Table~\ref{tab:comparativa} summarizes the closest systems; none is reported to combine four elements in one system evaluated in closed loop: a tool-calling agent over PX4 and ROS~2; a cascade of a YOLO detector followed by a frame-level VLM verdict against the operator's description; deterministic action-level guards; and a victim-search task among moving pedestrians.`
  - `related_work.tex:124` (Table I): `CloudTrack~\cite{blei2025cloudtrack} & UAV SAR, real & \checkmark & $\circ$ & -- & -- & \checkmark & -- & det$\rightarrow$VLM & qualitative \\`
  - `related_work.tex:107–108` e `128`: `$^{f}$48 pilot plus 48 pre-registered missions.` / `48 + 48 sim.$^{f}$`
- **Por que está errado:**
  1. **CloudTrack (ICRA 2025)** tem avaliação **quantitativa** em **SARD** (mAP até 49,39%, recall ~73–77% por VLM) e **Referring VOT22** (mIoU 0,346–0,378 e até 66 FPS em Jetson Orin NX / 29,5 FPS em Raspberry Pi 4), além de demonstrações reais em UAV. Escrever `qualitative` é erro factual grave sobre um artigo de conferência IEEE flagship.
  2. **`"none is reported to combine four elements in one system evaluated in closed loop"`** contradiz diretamente a própria linha de `MissionAgent` na Table I (`CL: $\circ^{e}$`, replanejamento não exercitado) e mantém uma afirmação frágil de lacuna por conjunção de 4 itens.
  3. **Um verificador sobre candidatos fixos de um detector não pode aumentar recall em +19,1 pp:** em `adaptive2025detector` (arXiv:2512.12492), o recall sobe porque o detector **adapta o limiar de confiança** sob guia do VLM antes do verificador GRPO filtrar falsos positivos (apontado em MF-8 da #128 e confirmado pelo bibliotecário em 2026-12-05).
  4. A nota `$^{f}$` da Table I omite as 12 missões da Emenda 2 (`48 + 48 + 12 [A2]`).
- **ANTES / DEPOIS:**
  - *ANTES (`related_work.tex:55–57`):*
    `in endoscopy a VLM verifier over the detector's candidates raises mean recall by 19.1 percentage points over ten model--dataset pairs, with a 78\,ms pipeline~\cite{adaptive2025detector},`
  - *DEPOIS (`related_work.tex:55–57`):*
    `in endoscopy, VLM-guided adaptive detector thresholding paired with a VLM verifier raises mean recall by 19.1 percentage points over ten model--dataset pairs at 78\,ms per frame~\cite{adaptive2025detector},`
  - *ANTES (`related_work.tex:83–88`):*
    `\textbf{Positioning.} Table~\ref{tab:comparativa} summarizes the closest systems; none is reported to combine four elements in one system evaluated in closed loop: a tool-calling agent over PX4 and ROS~2; a cascade of a YOLO detector followed by a frame-level VLM verdict against the operator's description; deterministic action-level guards; and a victim-search task among moving pedestrians.`
  - *DEPOIS (`related_work.tex:83–88`):*
    `\textbf{Positioning.} Table~\ref{tab:comparativa} compares the closest systems across platform, loop structure, perception cascade, and guards. MissionAgent pairs a ROS~2/PX4 tool-calling interface and per-tool envelope limits with a YOLO-to-VLM confirmation cascade on a victim-search task with moving pedestrians.`
  - *ANTES (`related_work.tex:124`):*
    `CloudTrack~\cite{blei2025cloudtrack} & UAV SAR, real & \checkmark & $\circ$ & -- & -- & \checkmark & -- & det$\rightarrow$VLM & qualitative \\`
  - *DEPOIS (`related_work.tex:124`):*
    `CloudTrack~\cite{blei2025cloudtrack} & UAV SAR, real & \checkmark & $\circ$ & -- & -- & \checkmark & -- & det$\rightarrow$VLM & SARD, VOT22, real \\`
  - *ANTES (`related_work.tex:107–108` e `128`):*
    `$^{f}$48 pilot plus 48 pre-registered missions.` / `48 + 48 sim.$^{f}$`
  - *DEPOIS (`related_work.tex:107–108` e `128`):*
    `$^{f}$48 pilot, 48 pre-registered, plus 12 Amendment~2 missions.` / `48+48+12 sim.$^{f}$`

---

### MF-4 [ALTO / BLOQUEANTE] — Atualizar `appendix.tex` após a Emenda 2 (`e1f8f3f` e 86/60 manifests em vez de `db2b912` e 74/48) e fornecer URL/DOI pública de reprodutibilidade

- **Arquivo e linha:** `sections/appendix.tex:17–28`, `94–100`; `sections/introduction.tex:25–27`; `sections/results.tex:14–15`.
- **O que está escrito (verbatim):**
  - `appendix.tex:17–26`: `one simulator boot serves the four conditions of a seed, with a new boot for any re-execution. ... The protocol (\texttt{runs/c02\_deslizamento/protocolo.md}) was frozen at tracking commit \texttt{e7515c6}; the final campaign data are at commit \texttt{db2b912}. The aggregated results (\texttt{resumo.csv}, \texttt{runs.csv}, \texttt{vlm.csv}, \texttt{plano\_c02.csv}, \texttt{tabela.tex}, and the figures) come from the pre-registered analysis plan over that commit`
  - `appendix.tex:94–100`: `The 48 valid manifests predate E7 and carry no \texttt{model\_corpo} or \texttt{corpo\_sha256} field; ... \texttt{backend\_trocado} is false in all 48, and the validator output is identical byte for byte before and after E7 (74 manifests read, 48 valid, 26 invalid by infrastructure, no validation problem reported).`
  - `introduction.tex:25–27`: `\footnote{The reference implementation is the ROS~2 node \texttt{v2\_vlm\_agent}; code, protocol, and aggregated data are available from the authors on request.}`
- **Por que está errado/frágil:**
  1. Verificado em `git -C npl-drone-tracking log`: o commit `db2b912` **não contém a Emenda 2** (`run_075_1`–`run_086_12`); o commit final da campanha é **`e1f8f3f`** (gitlink `10f2cf3`).
  2. Verificado rodando `agregar_runs.py --validar --protocolo c02`: hoje o validador lê **86 manifests** (**60 válidos**: 48 pré-emenda + 12 Emenda 2; **26 inválidos**, 0 problemas). Além disso, `reescoragem_y.csv` falta na lista de arquivos agregados.
  3. Nos manifests (`config.ground_truth.session_id`), apenas **3/12 seeds** (seeds 1–3) compartilharam 1 único boot nos 4 braços originais (seeds 4–9, 11–12 usaram 2 boots; seed 10 usou 3 boots; e a Emenda 2 usou um boot próprio nas 12 seeds). Além disso, 13 das 48 runs pré-emenda não têm mais o log de boot original para repontuação por projeção (`protocolo.md` item xvi.2), e os 12 manifests pré-emenda de `varredura_fixa` contêm prosa legada incorreta em `resumo_agente` (#127, não usada em SR/FP/TTD).
  4. Em conferência single-blind (ICUAS), publicar um Apêndice de Reprodutibilidade com commits, `sha256` e comandos de um repositório privado (*"on request"*) enfraquece diretamente o argumento de pré-registro. Depositar ao menos `protocolo.md` (com histórico de datas), os 86 manifests, os CSVs e `agregar_runs.py` num DOI público (Zenodo/OSF) ou release GitHub antes da submissão resolve o problema.
- **ANTES / DEPOIS:**
  - *ANTES (`appendix.tex:17–28`):*
    ```latex
    \texttt{random.Random(seed).shuffle} in the campaign driver; one simulator boot
    serves the four conditions of a seed, with a new boot for any re-execution.
    On every boot the victim and pedestrian seeds equal the campaign
    seed and the scenario profile is \texttt{c02} (five victims 18--35\,m from
    takeoff, 40\,m flight radius). The
    protocol (\texttt{runs/c02\_deslizamento/protocolo.md}) was frozen at tracking
    commit \texttt{e7515c6}; the final campaign data are at commit
    \texttt{db2b912}. The aggregated results (\texttt{resumo.csv}, \texttt{runs.csv},
    \texttt{vlm.csv}, \texttt{plano\_c02.csv}, \texttt{tabela.tex}, and the figures)
    come from the pre-registered analysis plan over that commit and are in
    \texttt{results/c02\_deslizamento/}; the pilot data are in
    \texttt{results/c01\_deslizamento/}.
    ```
  - *DEPOIS (`appendix.tex:17–28`):*
    ```latex
    \texttt{random.Random(seed).shuffle} in the campaign driver; nominally one boot
    serves a seed, but re-executions split seeds 4--12 across 2--3 boots (only
    seeds 1--3 shared one boot across the four original arms), and Amendment~2 ran
    on fresh boots for all 12 seeds. On every boot the victim and pedestrian seeds
    equal the campaign seed under profile \texttt{c02} (five victims 18--35\,m from
    takeoff, 40\,m radius). The protocol (\texttt{protocolo.md}) was frozen at
    tracking commit \texttt{e7515c6}; pre-amendment data end at \texttt{db2b912}
    and final data (with Amendment~2) at \texttt{e1f8f3f}. Aggregated outputs
    (\texttt{resumo.csv}, \texttt{runs.csv}, \texttt{vlm.csv},
    \texttt{plano\_c02.csv}, \texttt{reescoragem\_y.csv}, \texttt{tabela.tex}) are
    in \texttt{results/c02\_deslizamento/} (pilot in \texttt{c01\_deslizamento/}).
    ```
  - *ANTES (`appendix.tex:94–100`):*
    ```latex
    The 48 valid manifests predate E7 and carry no \texttt{model\_corpo} or
    \texttt{corpo\_sha256} field; that no extra JSON body changed the model rests on
    inspection of the environment, not on the manifest.
    \texttt{vlm.modelos\_usados} is \texttt{gemini-2.5-flash} in all 36 agent
    missions, \texttt{backend\_trocado} is false in all 48, and the validator output
    is identical byte for byte before and after E7 (74 manifests read, 48 valid, 26
    invalid by infrastructure, no validation problem reported).
    ```
  - *DEPOIS (`appendix.tex:94–100`):*
    ```latex
    The 48 pre-A2 valid manifests predate E7 (no \texttt{model\_corpo} or
    \texttt{corpo\_sha256}); unchanged request bodies rest on environment
    inspection. \texttt{vlm.modelos\_usados} is \texttt{gemini-2.5-flash} in all
    36 agent missions, \texttt{backend\_trocado} is false in all 60 valid missions,
    and strict validation passes with 0 problems (86 manifests read: 48 pre-A2
    valid, 12 A2 valid, 26 invalid by infrastructure; pre-A2 validator output was
    byte-identical before and after E7 on 74 manifests). Legacy free-text
    \texttt{resumo\_agente} in the 12 pre-A2 sweep manifests mentions aspect-ratio
    posture; SR, FP, and TTD use only per-instance IoU $\ge 0.5$ (and 13 pre-A2
    runs lack matchable boot logs for secondary projection re-scoring only).
    ```
  - *ANTES (`introduction.tex:25–27`):*
    `\footnote{The reference implementation is the ROS~2 node \texttt{v2\_vlm\_agent}; code, protocol, and aggregated data are available from the authors on request.}`
  - *DEPOIS (`introduction.tex:25–27`):*
    Inserir URL/DOI pública permanente (ex.: Zenodo/GitHub da #95) com ao menos protocolo congelado, manifests, CSVs e `agregar_runs.py` (*"Protocol, manifests, aggregated CSVs, and analysis scripts are archived at `<URL/DOI>`; the full ROS~2/Isaac Sim code (`v2_vlm_agent`) is available at `<URL>` [ou upon acceptance]."*).
  - *Em `results.tex:14`:* alterar `"It has 48 valid missions"` para `"The frozen design has 48 valid missions (plus 12 under Amendment~2)"`.

---

### MF-5 [ALTO] — Restaurar as evidências completas do artefato `y/10` do `vlm_only` (perda de porte) e sinalizá-lo no Abstract/Intro

- **Arquivo e linha:** `sections/results.tex:114–121`; `root.tex:109`; `sections/introduction.tex:57`.
- **O que está escrito (verbatim):**
  - `results.tex:114–121`: `\textbf{A caveat on VLM-only.} In a secondary analysis outside both families, declared after the freeze, 6 of the 7 confirmations that missed a victim have a vertical coordinate about ten times the victim's (factor 9.0--10.4), against 0.95--0.99 for the 3 that passed. Dividing that coordinate by 10 passes 5 of those 7, and taking the better of the two readings per confirmation, which needs ground truth, bounds VLM-only above at 8/12. The pre-registered score stays 3/12 and H1a holds at that bound, but VLM-only partly measures how the model serializes a box, not only whether it finds the victim.`
  - `root.tex:109`: `YOLO-only in 4/12 and VLM-only in 3/12,`
- **Por que está incompleto:** sem declarar que **10/10** confirmações ocorreram em quadros com vítima real, **0/10** sobrepuseram pedestre (`IoU = 0,000`), e que **`x` casou até 6,2\,px de 960**, o leitor não tem prova de que o VLM achou a vítima certa (parece coincidência numérica em `y`). Também faltam o fator **5,4×** da 7ª falha (`run_013_4`) e o placar explícito **5/12** sob `y/10` uniforme em todas as 10 confirmações (verificado em `reescoragem_y.csv` e diretamente em `gt_frames.jsonl`).
- **ANTES / DEPOIS:**
  - *ANTES (`results.tex:114–121`):* (texto acima)
  - *DEPOIS (`results.tex:114–121`):*
    ```latex
    \textbf{A caveat on VLM-only.} All 10 VLM-only confirmations occurred on frames
    containing a real victim, with zero overlap on any pedestrian (IoU 0.000) and
    horizontal bounds matching the victim within 6.2\,px of 960. In a post-freeze
    secondary check (\texttt{reescoragem\_y.csv}), the box's top edge was 9.0--10.4
    times the victim's in 6 of the 7 scored false (and 5.4 times in the seventh),
    against 0.95--0.99 in the 3 scored true. Applying $y/10$ uniformly to all 10
    confirmations yields 5/12 (the 3 raw passes fail), and taking the better
    reading per confirmation (requiring ground truth) bounds VLM-only above at
    8/12. The pre-registered score stays 3/12 and H1a still holds at 8/12
    ($p=0.0095$, $p_{\mathrm{Holm}}=0.0380$), but VLM-only partly reflects
    coordinate serialization rather than recognition alone.
    ```
  - *Em `root.tex:109` (Abstract):* `YOLO-only in 4/12, and VLM-only in 3/12 (affected by a box-coordinate artifact),`

---

### MF-6 [ALTO] — Corrigir Fig. 1 (`fig1_arquitetura.pdf`/`d2`), que continua contradizendo a arquitetura real e a própria legenda

- **Arquivo e linha:** `figures/src/fig1_arquitetura.d2:22, 28, 35`; `sections/introduction.tex:33–42`.
- **O que está desenhado:** caixa inferior esquerda `"Isaac Sim / camera, YOLO"` com seta tracejada direta para `"MissionAgent / VLM + memory"`; caixa inferior direita `"Serial guards / 1 altitude, radius / 2 MAVROS link / 3 OFFBOARD, armed"`.
- **Por que está errado (MF-6 pendente da rodada #128):** (1) YOLO não roda no Isaac Sim (roda em CPU no WSL dentro da camada de tools, que desenha as caixas numeradas e consulta o verificador VLM); (2) rotular `"Serial guards"` contradiz a própria legenda logo abaixo (`introduction.tex:38–40`: *"Guards are per-tool preconditions on position setpoints, not a check of every setpoint"*). Como o artigo agora é excelente visualmente nas Figs. 2 e 3, deixar a Fig. 1 (a primeira figura que o revisor vê na p. 1!) contradizendo sua própria legenda e o texto custa credibilidade desproporcional.
- **ANTES / DEPOIS (`figures/src/fig1_arquitetura.d2`):**
  - *ANTES:* `sense: "Isaac Sim\ncamera, YOLO"`, `guards: "Serial guards\n1 altitude, radius\n2 MAVROS link\n3 OFFBOARD, armed"`, `sense -> vlm`.
  - *DEPOIS:* `sense: "Isaac Sim\nworld, RGB camera"` com seta `sense -> tools` (pois o fluxo de percepção entra nas tools determinísticas: YOLO em CPU + verificador VLM com caixas numeradas, cujo resultado estruturado retorna por `tools <-> vlm`); renomear `tools` para `"Deterministic tools\n(motion + YOLO/VLM)"` e `guards` para `"Per-tool guards\n1 altitude, radius (takeoff, goto_*)\n2 MAVROS link (takeoff)\n3 OFFBOARD, armed (goto_*)"` (custo líquido no PDF: **0 linha**).

---

### MF-7 [MÉDIO-ALTO] — Corrigir causalidade da Limitação (iii) (`discussion.tex:34–44`) e declarar o deslocamento de partida de 5,0\,m em `run_074_12` (`yolo_only`, seed 12)

- **Arquivo e linha:** `sections/discussion.tex:34–44`; `sections/methodology.tex:58`.
- **O que está escrito (verbatim):**
  - `discussion.tex:34–44`: `(iii) The 26 missions excluded for infrastructure were re-executed on the same seed and condition, later and possibly under a different service state, and such failures are not confined to the VLM service: the 5\,min wait for disarm (\mbox{\texttt{armed: false}}) expired before the YOLO-only missions of seeds 5 and 6, with no VLM involved in the wait; since Amendment~2 the campaign driver also aborts instead of flying on (\texttt{protocolo.md}, Section~8). Seed 5 (\texttt{run\_018\_5}) is invalid and was re-executed. Seed 6 (\texttt{run\_023\_6}) is one of the 48 valid missions and one of the four YOLO-only successes: the aircraft was on the ground at the first sample ($z=-0.022$\,m, no setpoint refused or clamped), so what did not clear was the armed flag, not the aircraft.`
  - `methodology.tex:58`: `A single Iris quadrotor spawns at the origin`
- **Por que está errado/incompleto (verificado nos logs do driver e `pose.csv`):**
  1. Os **únicos dois** timeouts de desarme da campanha inteira ocorreram imediatamente após quedas de VLM `HTTP 429` em voo (`run_017_5` `hibrido` e `run_022_6` `vlm_only`, esta encerrada em erro no ar a `z = 1,61 m` sem `land`/`safe_abort`, antes da Errata 6). Dizer *"with no VLM involved in the wait"* oculta o gatilho real.
  2. Manter `run_023_6` como válida é defensável e conservador (excluir a seed 6 mantém H2 $p=0{,}0039$ e S1 $p=0{,}0078$ idênticos e reduz SR de `YOLO-only` para `3/11`), mas deve-se declarar que ela começou deslocada `0,63 m` (`(-0,21, 0,59)`) — e declarar o achado ainda maior de que **`run_074_12` (`yolo_only`, seed 12, válida)** começou a **`4,99 m` da origem** (`(4,992; 0,022; 0,170)`) após `run_073_12` (`vlm_only`) mover-se 5\,m via `goto_relative` no mesmo boot sem reset de pose (além de `run_019_5` a `0,88 m`).
- **ANTES / DEPOIS (`discussion.tex:34–44`):**
  - *DEPOIS:*
    ```latex
    (iii) The 26 excluded missions were re-executed on the same seed and condition
    under a later service state. Non-VLM state faults also occurred, albeit
    triggered by prior VLM aborts: before Errata~6 added safety landing on HTTP~429,
    mid-flight quota aborts (\texttt{run\_017\_5}, \texttt{run\_022\_6} at
    $z=1.61$\,m) were followed by 5\,min disarm-wait timeouts
    (\mbox{\texttt{armed: false}}) before YOLO-only on seeds 5 and 6; since
    Amendment~2 the driver aborts on timeout (\texttt{protocolo.md}, Section~8).
    Seed 5 (\texttt{run\_018\_5}) failed on HTTP~429 and was re-executed; seed 6
    (\texttt{run\_023\_6}, a YOLO-only win) stayed valid per the frozen protocol
    (on ground at start, $z=-0.022$\,m, 0.63\,m off origin, 0 clamps; excluding
    seed 6 leaves H2 unchanged at $p=0.0039$). On shared boots without pose reset,
    \texttt{run\_074\_12} (YOLO-only, seed 12) also started 5.0\,m from origin
    after \texttt{run\_073\_12} (VLM-only) executed \texttt{goto\_relative}.
    ```

---

## 4. Should-Fix (melhorias de alto retorno, se couberem nas 8 páginas)

1. **`discussion.tex:52–57` (Limitação v — `w/h`):** escrever *"The 189 of 194 confirmations matched at IoU $\ge 0.5$ from the Amendment~2 sweep"* (fechando a contagem `62 TP + 132 FP = 194`) e remover *"and a threshold of 2 would label victims between 1.48 and 2.00 as pedestrians"* (o código em `postura_caixa.py:56` usa `1.2`, e `1.4` separa 225/225 = 100% das duas amostras combinadas!). Substituir por: *"in the larger one the gap falls to 0.22 (1.26 vs.\ 1.48), tightening the margin across viewpoints, yet these data do not rule out a width/height filter or a two-class detector..."*
2. **`results.tex:65` (Table III) e `methodology.tex:161`:** na Table III, mudar H3 para `SR vs.\ first-hit sweep (pp)`; em `methodology.tex:161`, mudar `gives $p=0.28$` para `gives $p=0.28$ in non-inferiority` (para não colidir visualmente com $p=1{,}0000$ de H3e2 na página seguinte).
3. **Quantificar o hover estacionário (`discussion.tex:46–48`):** acrescentar 1 cláusula: *"59 of 60 valid missions stayed within 0.14\,m horizontally of takeoff (only VLM-only on seed 12 moved 5.38\,m)"* — reforça a honestidade sem custar mais de 1 linha.
4. **Idioma dos prompts e traje escuro (`methodology.tex:75–77`):** declarar em meia linha que a instrução e todos os prompts ao VLM rodaram em português (traduzidos no texto), e que um dos cinco modelos de vítima veste roupa escura (o VLM confirmou pela postura).
5. **Retries HTTP 503 (`results.tex:123–125`):** acrescentar uma nota breve explicando os decimais `5.25` e `5.08` para missões de 5 passos (13 retentativas transitórias HTTP 503 dentro das 48 válidas: 3 `hibrido`, 1 `yolo_only`, 9 `vlm_only`).
6. **Tensão interna sobre contagem de vetos (`results.tex:110–112` vs. `discussion.tex:13–15`):** `results.tex` já mostra que em 11/12 quadros de confirmação multi-caixa o VLM escolheu uma caixa de vítima, enquanto `discussion.tex:13–15` diz que o veto é *"inferred from precision, not counted"*. Clarificar em `discussion.tex:14–15` que são as *rejeições de quadros anteriores* que não entram nos CSVs agregados (ou extraí-las no agregador: 35 chamadas de visão do Hybrid = 12 confirmações + 19 abstenções + 4 rejeições explícitas).
7. **`introduction.tex:20–23, 29–30`:** alinhar a pergunta central ao que foi de fato medido (percepção sob demanda via tools, evitando sugerir replanejamento adaptativo em malha fechada que o próprio parágrafo final da Introdução nega).
8. **`fig_confirmacao_c02.png` (cosmético):** o rótulo `2` está levemente tangenciando a borda superior do recorte e os rótulos `4` e `5` se aglomeram sobre as duas caixas azuis minúsculas no topo; os três insets inferiores compensam bem, então é opcional.
9. **FlySearch (NeurIPS 2025 D&B):** adicionar 1 frase no Related Work se houver folga após compactação (útil para posicionar confirmação vs. exploração ativa); `QuadAgent` é opcional.

---

## 5. Separação entre "Potencial" e "Demonstrado" por Contribuição

| Contribuição declarada (`introduction.tex:52–59`) | **Demonstrado pelos dados (com evidência verificável)** | **Apenas potencial / arquitetural / não demonstrado** |
| --- | --- | --- |
| **(i) MissionAgent: arquitetura que executa missões UAV em LN via tools determinísticas sob limites de segurança no nível da ação** | • Pilha funcional integrada executando 48 missões válidas na `c01` + 48 na `c02` (+ 12 Emenda 2 na varredura) em Isaac Sim 6.2 / Pegasus / PX4 v1.14.4 / MAVROS / ROS 2 / Gemini 2.5 Flash / YOLOv8s.<br>• 12/12 `hibrido` e 12/12 `yolo_only` concluíram o fluxo linear de 5 chamadas (`get_drone_status → takeoff → search_for_target → land → complete_task`).<br>• Em `vlm_only`: 2 `safe_abort` (`run_003_1`, `run_062_9`) e 1 `goto_relative` + 2ª busca (`run_073_12`). | • **Replanejamento adaptativo em malha fechada no Hybrid:** 0/12 missões replanejaram.<br>• **Busca espacial sobre 160×120\,m / raio 40\,m:** 59/60 missões válidas (`c02` + `A2`) não se deslocaram > 0,14\,m horizontalmente do ponto de decolagem.<br>• **Eficácia das guardas:** 0/48 setpoints clampados, 0/48 recusados, 0 testes adversariais, 0 medições de colisão ou distância a obstáculos.<br>• **Voo real, carga de GPU e memória de longo prazo:** fora do estudo. |
| **(ii) Medição pré-registrada de 3 condições de percepção contra varredura fixa, após piloto saturado (Hybrid 12/12 vs. 4/12, 3/12; varredura 0/12 mede parada, emendada 12/12 com 11 FP/missão)** | • **Diagnóstico do piloto `c01`:** 48/48 saturou sob distância do drone; reprojeção pontuou 24/48 e apenas 1/24 caixa ficou a ≤ 3\,m de vítima (cobrindo pedestre).<br>• **Na `c02` + Emenda 2:** Hybrid 12/12 (0 FP, 100% de precisão; escolha de vítima em 11/11 quadros multi-detecção); `H1b` limpo (2,92 vs. 11,83 chamadas de visão, $p_{\text{Holm}}=0{,}0039$); `H3e2` pré-registrada ($k=1$) empatou em recall (`12/12 vs. 12/12`, $p=1{,}0000$) enquanto a varredura acumulou `11,00 ± 2,63` FP/missão (`62/194 = 32,0%` precisão; `4,67 ± 3,03` FP antes do 1º TP; `56/145 = 38,6%` a 6–9\,m).<br>• **Ancoragem espacial do detector contra `vlm_only`:** Hybrid é imune ao artefato decimal `y/10` que afetou 6/7 falhas do `vlm_only`. | • **Necessidade do VLM frente a baseline geométrico ou detector de 2 classes:** `YOLO-only` e ambas as varreduras rodaram sob `"any person"` (cegos à postura) em detector de 1 classe, enquanto `w/h > 1,4` separa 225/225 (100%) das caixas casadas por `IoU ≥ 0,5` das duas amostras (`0,06–1,35` vs. `1,48–6,40`).<br>• **Superioridade real de SR sobre um `vlm_only` com escala `[0, 1000]`:** 10/10 confirmações do `vlm_only` foram em quadros com vítima real (`0/10` pedestres, `x ≤ 6,2 px`), e o teto descritivo com correção `y/10` sobe a `8/12` (embora `H1a` ainda passe em `8/12`, $p_{\text{Holm}}=0{,}0380$).<br>• **Isolamento da causa do salto `c01 → c02`:** 3 fatores mudaram juntos sem ablação.<br>• **Generalização:** 1 cenário, 12 seeds, 1 VLM hospedado, detector sim→sim. |
| **(iii) Custo da cascata (~4× menos chamadas de visão que VLM-only; mais lenta que YOLO-only quando este acerta)** | • **Redução de 4× em chamadas de visão (`H1b`):** 2,92 vs. 11,83 ($p_{\text{Holm}}=0{,}0039$) — o achado confirmatório mais limpo e imune a todos os confundimentos.<br>• **TTD condicional entre sucessos:** `25,9 ± 9,4 s` (Hybrid, 12/12) vs. `19,6 ± 2,8 s` (`YOLO-only`, 4/12), `31,2 ± 16,3 s` (`VLM-only`, 3/12) e `31,8 ± 7,4 s` (`Sweep [A2]`, 12/12); tempo de missão `36,4 s` vs. `24,0 s` (`YOLO-only`) e `52,9 s` (`Sweep [A2]`). | • **Trade-off de latência sem viés de seleção:** comparar TTD médio das 4 seeds em que `YOLO-only` acertou contra as 12 do `Hybrid` (e 3 do `VLM-only`) mistura latência com seleção de seeds (devidamente ressalvado em Limitation i).<br>• **Custo real em hardware embarcado:** YOLO rodou em CPU no WSL, VLM em nuvem (26/74 falhas 429/rede + 13 retries 503); latência/consumo embarcado não foram medidos. |

---

## 6. O que Foi Verificado (e Como) vs. Julgamento por Leitura

### A. Verificado por comando, script, leitura de código ou consulta externa

| Item verificado | Como foi verificado (comando / arquivo / fonte) | Resultado objetivo |
| --- | --- | --- |
| Validação estrita do protocolo `c02` atual (com Emenda 2) | `python -I -X utf8 .zcode/skills/analise-resultados/scripts/agregar_runs.py npl-drone-tracking/runs/c02_deslizamento --validar --protocolo c02` | **`86 execucoes validas [lidas], 0 problemas`**, 26 inválidas (23 `http_429`, 3 `url_error`), 60 válidas (48 pré-A2 + 12 A2), `validacao: OK`. Comprova obsolescência de `appendix.tex:24,99` (`db2b912`, `74 manifests`). |
| Fidelidade aritmética das Tabelas II, III e exclusões do Apêndice | Script `audit_133_part7.py` cruzando `results/c02_deslizamento/{resumo,vlm,plano_c02}.csv` e os 86 `manifest.json` contra `sections/results.tex` e `sections/appendix.tex` | **100% de concordância** em todos os números das Tabelas II e III e na lista das 26 exclusões (23 `429` + 3 `url_error`). |
| Ausência de `4,67 ± 3,03` e das demais perdas de porte na `main` (`1d27ef7`) | `Select-String` em `root.tex` + `sections/*.tex`; `git -C npl-drone-artigo log --all -G "4\.67"` e `git show 9212b0f:sections/results.tex` | `4.67` / `3.03`, `6.2 px`, `IoU 0.000`, `5.4x`, `5/12` e "stopping rule not in frozen protocol" existem em `9212b0f` (`exec/sonnet-reenquadramento-133`) e têm **0 ocorrências** na `main` (`1d27ef7`). |
| Regra de parada real dos braços com agente | Leitura direta de `npl-drone-tracking/ros2_ws/src/v2_vlm_drone/v2_vlm_drone/ros_tools.py:1178–1311` + contagem de `deteccao.confirmacoes` nos 60 manifests válidos (`audit_133_part1.py`) | `ros_tools.py:1239–1246` encerra `search_for_target` na 1ª confirmação em todas as condições de agente (`hint: "agora pode chamar land()"`). `n_conf = 1` em 12/12 `hibrido`, 12/12 `yolo_only`, 10/10 `vlm_only` confirmantes (2 `land_seguranca`). Refuta `methodology.tex:89–90` e `results.tex:98`. |
| Decomposição por altitude e FPs pré-TP da Emenda 2 (`run_075_1`–`run_086_12`) | Script `audit_133_part3.py` casando `confirmacoes[].t_s` com `pose.csv['t_s']` (ambos parede decorrida; validado contra `t_primeira_verdadeira_s` e `frame_t_sim`) | 194 confirmações = 62 TP + 132 FP (precisão 32,0%). FPs antes do 1º TP: `[3, 3, 4, 3, 1, 5, 4, 11, 2, 4, 6, 10]` → soma 56, média **`4,67 ± 3,03`** (40 a 3\,m, 15 a 6\,m, 1 a 9\,m). 1º TP por altitude: **3\,m = 4/12, 6\,m = 6/12, 9\,m = 2/12**. Seeds com algum TP a 3\,m: **4/12** (6 TP vs. 43 FP); a 6\,m: **10/12** (19 TP vs. 51 FP); a 9\,m: **12/12** (37 TP vs. 38 FP). Precisão a 6–9\,m: `56/145 = 38,6%`. Refuta *"not the altitude"* (`results.tex:97`). |
| Separabilidade geométrica (`w/h`): 36 pré-emenda, 189 (`IoU ≥ 0,5`) e 193 (`IoU > 0`) | Scripts `audit_133_part2.py` e `audit_133_part3.py` sobre `manifest.json` + `gt_frames.jsonl`; leitura de `postura_caixa.py:55–57` e `validacao_postura_c02.md` | 36 pré-emenda: 20 ped `0,059–1,353`, 16 víc `2,993–4,884`, folga `1,640`. Emenda 2 `IoU ≥ 0,5` (189/194): 127 ped `0,212–1,265`, 62 víc `1,476–6,400`, folga `0,212`. Emenda 2 `IoU > 0` (193/194): a caixa que gera `w/h = 1,838` em pedestre é `run_079_5 idx=0` (`[57,0; 0,0; 70,6; 7,4]`, `IoU = 0,206`, borda superior). `postura_caixa.py` usa `RAZAO_DEITADA_MIN = 1.2` (não `2.0`). Smoke test: 651 caixas, 55,3% recall `lying`, 123/275 (44,7%) `unknown`, 1 troca em 651. |
| Artefato `y/10` do `vlm_only` e sensibilidade exata de H1a | `results/c02_deslizamento/reescoragem_y.csv`, `audit_133_part3.py` (`gt_frames.jsonl`), `audit_133_part6.py` chamando `agregar_runs.nao_inferioridade_pareada_exata(..., margem=0.10)` | 10/10 em quadros com vítima, `max_ped_iou = 0,0000`, `dx1 ≤ 4,6 px`, `dx2 ≤ 6,2 px`, `dxc ≤ 2,4 px`; `fy1 ∈ [9,00; 10,40]` em 6/7 e `5,40` em `run_013_4`; `3/12` bruto, `5/12` `y/10` uniforme, `8/12` teto com GT. H1a a `5/12`: $p=0{,}0013$ ($p_{\text{Holm}}=0{,}0053$); a `8/12`: $p=0{,}0095$ ($p_{\text{Holm}}=0{,}0380 < 0{,}05$). |
| Desarme nas seeds 5–6 (`run_018_5`, `run_023_6`) e deslocamento horizontal / carryover de pose | `driver_seeds_2_3_4_5_6_7_8_9_10_11_12.out`, `driver*.out`, `manifest.json` e `pose.csv` de todas as 60 runs válidas (`audit_133_part4.py`, `audit_133_part5.py`) | Ambos os timeouts de desarme seguiram a quedas `HTTP 429` (`run_017_5`, `run_022_6` em $z = 1{,}61$\,m). `run_023_6`: `pos0 = (-0,210; 0,592; -0,022)` (`r0 = 0,628 m`), `z_max = 4,955 m`, `0` clamps, `IoU = 0,821`; excluí-la mantém H2 $p=0{,}0039$ e S1 $p=0{,}0078$ idênticos. **`run_074_12` (`yolo_only`, seed 12, válida): `pos0 = (4,992; 0,022; 0,170)`** herdado de `run_073_12` no mesmo boot! Deslocamento relativo ao ponto inicial ≤ 0,140\,m em 59/60 válidas (`5,377 m` apenas em `run_073_12`). |
| Boots por seed (`gt_session_id`), retries HTTP 503 e Fig. 3 (`run_008_2`) | `audit_133_part3.py`, `audit_133_part5.py`, `audit_133_part6.py` + inspeção visual de `fig1_arquitetura.png`, `fig_cenario_c02.png`, `fig_confirmacao_c02.png` e `fig_confirmacao_c02.py` | 1 boot nos 4 braços originais só nas seeds 1–3 (3/12); 2 boots nas seeds 4–9, 11–12; 3 boots na seed 10; +1 boot em todas as 12 seeds para Emenda 2. 13 retries HTTP 503 nas 48 válidas (3 H, 1 Y, 9 V). Fig. 3 (`run_008_2`) validada contra `gt_frames.jsonl` (5 instâncias, `w/h` confere). Fig. 1 confirmada visualmente como inalterada e errada. |
| Avaliação quantitativa do CloudTrack (ICRA 2025) | Busca web direcionada em arXiv:2409.16111 / ICRA 2025 (Blei et al.) | Confirmado: CloudTrack reporta métricas quantitativas em **SARD** (mAP até 49,39%, recall ~73–77%) e **Referring VOT22** (Tabela III: mIoU 0,346–0,378, até 66 FPS em Jetson Orin NX e 29,5 FPS em Raspberry Pi 4), além de testes reais — refutando `"qualitative"` na Table I (`related_work.tex:124`). |

### B. Julgamento por leitura e o que NÃO foi verificado com evidência primária

- **PDF compilado (`root.pdf`) e paginação visual:** não recompilado nem inspecionado página a página (conforme instrução do pedido: *"eu verifiquei, não gaste esforço refazendo isso"*). Assim, 8 páginas, 0 `Overfull`, 40 citações = 40 referências e 244 palavras do abstract foram assumidos como verificados pelo solicitante; a inspeção visual restringiu-se aos arquivos `.png` das três figuras (`fig1_arquitetura.png`, `fig_cenario_c02.png`, `fig_confirmacao_c02.png`).
- **Artigos fechados ou não lidos integralmente no Related Work (`look2026then`, `evidence2026fusion` / "OT-SAR", e PDF integral de `CloudTrack`):** para `CloudTrack`, os resultados quantitativos em SARD e Referring VOT22 foram confirmados por indexação direta do arXiv:2409.16111 (Tabela III e texto), não lendo o PDF IEEE final página a página; `look2026then` e `evidence2026fusion` seguem fechados e **não verificados** contra o PDF integral (persiste o alerta A-6 do bibliotecário sobre o acrônimo `"OT-SAR"` em `related_work.tex:51` não constar do título/metadados Crossref de `evidence2026fusion` — não pude confirmar nem refutar).
- **Comportamento contrafactual de braços não executados (`yolo_only + w/h`, YOLO 2-classes, `vlm_only [0, 1000]`):** todas as conclusões sobre separabilidade `w/h` (225/225) e reescoragem `y/10` (5/12 uniforme, 8/12 teto) valem sobre os **quadros já gravados**, não sobre trajetórias em malha fechada (rejeitar uma caixa no passo $k$ altera o passo seguinte e o movimento dos pedestres).
- **Causa interna do bug `y/10` no Gemini 2.5 Flash:** o padrão `x ≤ 6,2 px` e `y ~ 9,0–10,4×` para vítimas no topo do quadro está provado nos dados, mas o mecanismo interno do modelo hospedado não é observável diretamente; o texto deve continuar descrevendo o fenômeno empiricamente como artefato de serialização de coordenadas, sem alegar causa interna não verificável.
- **Avaliação do detector `c02_yolov8s_person.pt` (`91,5%`, `1,2%`, `0,019 FP/quadro`):** conferida contra `protocolo.md`, sem re-executar inferência sobre as imagens de `runs/c02_detector/`.
