# Parecer de Revisão Crítica — MissionAgent (Rodada #128, 8 páginas, ICUAS)

- **Alvo:** ICUAS (IEEE, duas colunas, `ieeeconf`, 8 páginas, sem anonimização).
- **Manuscrito auditado:** `npl-drone-artigo` na `main` (commit `dce38ed`, árvore idêntica ao `b05af99` — diferença apenas no e-mail de autor após amend), contra `npl-drone-tracking` (`db2b912`), `protocolo.md` congelado em `e7515c6` (erratas 1–7 e Emenda 1), os 74 manifests de `runs/c02_deslizamento/` e os CSVs agregados em `results/c02_deslizamento/`.
- **Data do parecer:** 2026-12-04.
- **Papel:** Revisor independente (nenhum arquivo do manuscrito, código ou dados foi editado).

---

## 1. Veredito e Rubrica IEEE

### Veredito: **Revisão maior antes de submeter (recomendação: NÃO submeter nesta janela no estado atual)**

O manuscrito exibe uma **disciplina de processo rara na literatura de agentes VLM em robótica**: protocolo pré-registrado e congelado, análise confirmatória em duas famílias com Holm fechado ($k=4$), teste exato incondicional de não inferioridade (escore de Tango), registro transparente de 7 erratas + 1 emenda, 100% de fidelidade aritmética entre os CSVs/manifests e as tabelas do texto, e uma melhoria genuína de honestidade na rodada #128.

**Contudo, os dados NÃO pagam o que o artigo afirma — e três achados novos desta auditoria comprometem a validade interna dos três contrastes confirmatórios (H1a, H2, H3) e da narrativa central do artigo:**

1. **Bug de serialização decimal (`y/10`) em 7/7 "falsos positivos" do `vlm_only` (achado novo, bloqueante):** todas as 10 confirmações do `vlm_only` ocorreram em quadros contendo uma vítima real deitada (0/10 pedestres), com as coordenadas horizontais `x` do VLM casando com a vítima do GT dentro de **1–5 px** (em 960 px) e a descrição textual do VLM descrevendo explicitamente a vítima (ex.: seed 12, `"Pessoa deitada no chão na parte superior esquerda da imagem"`). Nos **3/3** casos com vítima em $y_{\text{norm}} \ge 0{,}10$ (seeds 5, 7, 11), `vlm_only` obteve **IoU 0,787–0,890**. Nos **7/7** casos com vítima no topo do quadro ($y_{\text{norm}} < 0{,}10$, ou seja, $y \in [8, 53]$\,px), o Gemini 2.5 Flash — treinado nativamente em inteiros `0..1000` — perdeu o zero à esquerda ao formatar em `[0, 1]` (`0.052 → 0.52`, `0.072 → 0.72`, fator ~10× em 6/7 casos), produzindo **IoU = 0,000 (`classe_instancia = nenhuma`)**. Dividir apenas `y` por 10 transforma 5/7 "FPs" imediatamente em **IoU 0,667–0,819** (SR semântico de `vlm_only` sobe de 3/12 para **≥ 8/12**). Embora H1a/H1b ainda sobrevivessem sob Holm (pelos 2/12 `safe_abort` genuínos e pelas 4× mais chamadas de visão), **a narrativa do artigo de que `vlm_only` "erra ao decidir o que encontrou" e teve 7/10 falsos positivos semânticos é factualmente falsa**.
2. **Baselines espantalho para H2 e H3 (achado novo, bloqueante):**
   - Em **H2** (`yolo_only`), os **8/8 falsos positivos** são pedestres em pé com razão de aspecto $w/h \in [0{,}33;\, 0{,}65]$, enquanto **16/16 vítimas confirmadas** (`hibrido` + `yolo_only`) têm $w/h \in [2{,}99;\, 4{,}88]$ — uma separação linear perfeita com folga de **4,6× sem sobreposição**. Ao treinar o YOLOv8s em classe única (`person`) apesar de o anotador já fornecer 2 classes (`vitima`/`pedestre`), e ao desligar todo filtro de postura (`qualquer_pessoa`) apesar de o próprio classificador geométrico ter tido apenas **1/376 (0,27%)** de erro `standing→lying` e **0/275** de `lying→standing` (e `razao` ter tido 88,7% de recall em `lying`), o protocolo construiu um `yolo_only` trivialmente vencível por 1 linha de código (`w/h > 1.2`) a 0 ms e 0 chamadas de VLM.
   - Em **H3** (`varredura_fixa`), a grade começa a **z = 3\,m** (contra **5\,m** dos braços com agente) e para na primeira detecção (passos 1–7, nunca subindo a 6\,m ou 9\,m). Com a câmera configurada em `sim_seed1.yaml` ($f = 18$\,mm, abertura vertical $11{,}785$\,mm $\Rightarrow \text{VFOV} = 36{,}26^\circ$, pitch $-25^\circ$), o raio superior do quadro aponta **$6{,}87^\circ$ abaixo do horizonte**, limitando o alcance no solo plano a **24,9\,m** em $z=3$\,m (enquanto as vítimas estão a **20,99–34,27\,m**). Nos `gt_frames.jsonl`, **46 de 47 quadros (97,9%)** inspecionados por `varredura_fixa` **não continham nenhuma vítima no campo de visão**, enquanto os 10 pedestres caminham dentro de 12\,m no centro da imagem. O `0/12` da `varredura_fixa` é artefato de altitude + FOV + `qualquer_pessoa`.
3. **Ausência de busca espacial e de malha fechada adaptativa (confirmado e agravado):** em **47 de 48 missões válidas** (12/12 `hibrido`, 12/12 `yolo_only`, 12/12 `varredura_fixa`, 11/12 `vlm_only`), o drone **nunca se deslocou mais de 0,14\,m horizontalmente** do ponto de decolagem (`pose.csv`), o raio de 40\,m e o terreno de 160×120\,m não foram percorridos, 0/48 setpoints foram clampados ou recusados, e 12/12 runs `hibrido` executaram a mesma sequência linear de 5 tools (`get_drone_status → takeoff → search_for_target → land → complete_task`).
4. **Fato falso no Related Work (refutado com prova primária):** `related_work.tex:66` afirma que Patrol Agent é *"the only published cascade we found"* em UAVs. **CloudTrack** (Blei et al., **ICRA 2025**, DOI `10.1109/ICRA55743.2025.11128514`) é publicado em conferência IEEE de topo e implementa exatamente detector `person` → recorte → verificador VLM contra descrição textual de vítima em UAV SAR; **Shrinking POMCP** (Zhang et al., ICAA / arXiv:2411.12967) também usa percepção em dois estágios (detector genérico → VLM) em UAV SAR.

### Rubrica IEEE (1–10)

| Critério | Nota | Justificativa objetiva |
| --- | :---: | --- |
| **Originalidade** | **4/10** | A cascata detector→VLM para UAV SAR já está publicada em ICRA 2025 (CloudTrack) e ICAA (Shrinking POMCP); o próprio texto admite que a cascata não é nova e ancora a contribuição na medição em malha fechada — mas a malha adaptativa não rodou no Hybrid, a busca foi rotação em hover (≤ 0,14\,m) e os contrastes estão severamente confundidos. Mérito real: disciplina de pré-registro e o diagnóstico do critério espacial vs. por instância (`c01→c02`). |
| **Relevância** | **7/10** | Problema (SAR em deslizamento com UAV + VLM + guardas) é altamente pertinente ao ICUAS. Perde 3 pontos porque a tarefa *executada* (panorâmica de 360° em hover sem navegação horizontal, sem obstáculos nem voo real) não valida busca aérea autônoma. |
| **Rigor metodológico** | **4/10** | Excelente governança estatística e de pré-registro (valeria 8–9 em processo), mas a validade interna dos três contrastes confirmatórios falha: bug `y/10` no prompt `[0,1]` do `vlm_only`, baselines espantalho (`qualquer_pessoa` + YOLO 1-classe + 3\,m vs. 5\,m na `varredura_fixa`), busca estacionária, guardas não testadas (0 clamps), e afirmação incorreta de 1 boot por seed (quebrada em 9/12 seeds). |
| **Resultados** | **4/10** | Aritmética 100% consistente com os CSVs e manifests; o sinal genuíno que sobrevive é real (4× menos chamadas de visão no Hybrid vs. `vlm_only`, e escolha correta de `box_id > 1` em 11/11 quadros multi-pessoa do Hybrid com 0 FPs). Porém os números-manchete (`12/12` vs `3/12`/`4/12`/`0/12`) e a atribuição causal de `vlm_only` não resistem à inspeção dos dados brutos. |
| **Reprodutibilidade** | **6/10** | Apêndice no corpo do artigo com hashes sha256, versões, comandos, erratas e tabela integral das 26 exclusões está muito acima da média da área. Penalizado por: ausência de URL pública do repositório (#95), VLM hospedado não determinístico, afirmação falsa de 1 boot/seed, omissão de que a tarefa rodou em português e omissão do aviso sobre a prosa falsa em `resumo_agente` da `varredura_fixa` (#127). |
| **Apresentação** | **6/10** | Prosa clara, 8 páginas limpas, tabelas legíveis e bom esforço de autocontenção nas limitações. Penalizado por: título/abstract/contribuição (i) prometendo o que o experimento não fez; duplo padrão na Table I; Fig. 1 arquiteturalmente errada (`YOLO` dentro de `Isaac Sim` e `"Serial guards"` contradizendo a legenda); apenas 2 figuras em 8 páginas (nenhuma do cenário ou de um quadro confirmado); imprecisões pontuais no Related Work e `ref.bib`. |
| **Média** | **5,2/10** | **Revisão maior antes de submeter.** |

---

## 2. Must-fix (em ordem de gravidade)

### MF-1 [CRÍTICO / BLOQUEANTE] — Diagnóstico falso sobre `vlm_only`: 7/7 "falsos positivos" são erro de formatação decimal (`y/10`) sobre vítimas reais, não erros semânticos

- **Arquivo e linha:** `root.tex:103–105`; `sections/results.tex:88–89`; `sections/discussion.tex:17–20`; `sections/conclusion.tex:12–13`; origem no código: `npl-drone-tracking/.../confirmacao_instancia.py:485–488`.
- **O que está escrito:**
  - `root.tex:103–105`: *"The gain is attributed to the VLM vetoing wrong detector boxes: YOLO-only confirmed 12 times (4 true), VLM-only 10 (3 true), Hybrid 12 (12 true)."*
  - `sections/discussion.tex:17–20`: *"YOLO-only and VLM-only both find candidates and err in deciding what they found. YOLO-only confirmed 12 times and 4 were true; VLM-only confirmed 10 times and 3 were true..."*
- **Por que está errado/frágil:**
  Inspeção direta de todas as 10 confirmações de `vlm_only` cruzando `manifest.json`, `gt_frames.jsonl` e os JSONs de evidência (`runs/search_evidence/search_20261204_*/target_step_*.json`):
  - **0/10** confirmações caíram sobre pedestres; **10/10** ocorreram em quadros com vítima deitada real, com as coordenadas horizontais `[x1, x2]` do VLM coincidindo com o GT da vítima em **1–5 px** (em 960 px) em 10/10 casos, e a descrição textual do VLM identificando a vítima deitada.
  - Nos **3/3** casos com $y_{\text{norm}} \ge 0{,}10$ (`run_051_5`, `run_056_7`, `run_071_11`), `vlm_only` alcançou **IoU = 0,890 / 0,791 / 0,787**.
  - Nos **7/7** casos com $y_{\text{norm}} < 0{,}10$ (`run_006_2`, `run_011_3`, `run_013_4`, `run_052_6`, `run_058_8`, `run_063_10`, `run_073_12`), o Gemini 2.5 Flash (nativamente treinado em `0..1000`) omitiu o zero à esquerda após o ponto decimal ao converter para `[0, 1]` (ex.: seed 12 `run_073_12`: descrição `"Pessoa deitada no chão na parte superior esquerda da imagem"`, GT `y_norm=[0.050, 0.070]`, VLM retornou `y_norm=[0.52, 0.72]`, `x` exato a 1 px!). Em 6/7 casos o fator em $y$ é **7,5×–10,6×**; corrigindo `y/10`, **5 desses 7 "FPs" viram TPs imediatos com IoU = 0,667–0,819** (seed 3: 0,673; seed 6: 0,787; seed 8: 0,691; seed 10: 0,667; seed 12: 0,819), elevando o SR de `vlm_only` de 3/12 (25%) para **≥ 8/12 (67%)**.
  - A afirmação de que `vlm_only` "errou ao decidir o que encontrou" é **falsa**: o que `Hybrid` evitou frente a `vlm_only` foi (a) 2/12 `safe_abort` por abstenção excessiva (`run_003_1`, `run_062_9`), (b) 4× mais chamadas de visão, e (c) **a vulnerabilidade do VLM a emitir coordenadas de bounding box em `[0, 1]`** (o Hybrid delega a geometria da caixa ao YOLO e pede ao VLM apenas `box_id`).
- **Ação recomendada (experimental + textual):**
  - **Ideal (antes de submeter):** corrigir `prompt_vlm_only` para a escala inteira nativa `[0, 1000]` (ou testar escala `[0, 1000]` em uma nova campanha/emenda pré-registrada) para que `vlm_only` seja um baseline justo.
  - **Se mantidos os dados da `c02` (ANTES / DEPOIS mínimo obrigatório para honestidade científica):**
    - *ANTES (`sections/discussion.tex:17–20`):* `YOLO-only and VLM-only both find candidates and err in deciding what they found. YOLO-only confirmed 12 times and 4 were true; VLM-only confirmed 10 times and 3 were true; Hybrid confirmed 12 times and all 12 were true.`
    - *DEPOIS:* `YOLO-only and VLM-only fail for different reasons. YOLO-only confirmed 12 times (4 victims, 8 standing pedestrians) because the "any person" policy does not evaluate posture. VLM-only confirmed 10 times, never on a pedestrian (0/10): all 10 occurred on frames with a lying victim and matched the victim's horizontal span within 1--5 px, but in all 7 cases where the victim lay near the top edge (y_norm < 0.10), Gemini 2.5 Flash dropped the leading zero after the decimal point when formatting normalized [0, 1] coordinates (6/7 shifted by ~10x, yielding IoU = 0.0; dividing y by 10 recovers IoU = 0.67--0.82 on 5 of the 7). The other 2/12 VLM-only runs ended in safe_abort without confirmation despite victims appearing in 13/24 and 8/24 frames. Hybrid avoids both failure modes: YOLO supplies the pixel box (eliminating VLM coordinate-formatting errors) while the VLM selects the lying victim among candidates (picking box_id > 1 in 11/12 confirmation frames and rejecting/abstaining on 23 prior candidate frames).`
    - Atualizar analogamente `root.tex:103–105`, `sections/results.tex:86–90` e `sections/conclusion.tex:12–13`, e declarar explicitamente em `Limitations` que o contraste SR (+75 pp) e S2 contra `vlm_only` estão inflados pelo artefato de serialização `[0, 1]` do VLM.

---

### MF-2 [CRÍTICO / BLOQUEANTE] — Baselines espantalho em H2 (`yolo_only`) e H3 (`varredura_fixa`): `qualquer_pessoa` + separação trivial de 4,6× em `w/h` + altitude 3\,m fora do FOV

- **Arquivo e linha:** `sections/methodology.tex:75–83`, `128–136`; `sections/results.tex:76–90`; `sections/discussion.tex:20–27`; `sections/conclusion.tex:9–13`.
- **O que está escrito:**
  - `sections/methodology.tex:80–83`: *"A geometric posture rule on the box reached only 55.3\% recall on lying people in simulator frames, so the two conditions without VLM confirmation confirm any person (policy ``any person'', fixed before the campaign). Their contrasts with Hybrid compare complete perception strategies and do not isolate the box source."*
  - `sections/results.tex:82–84`: *"It makes fewer vision calls (H1b), fewer false positives than YOLO-only (H2), and succeeds where the fixed sweep never does (H3)."*
- **Por que está errado/frágil:**
  1. **Consequências de `qualquer_pessoa` não levadas até o fim (H2):** nos 36 manifests com caixa YOLO da `c02`, **todos os 8/8 FPs do `yolo_only`** são pedestres com $w/h \in [0{,}33;\, 0{,}65]$, enquanto **16/16 vítimas** (`hibrido` 12 + `yolo_only` 4) têm $w/h \in [2{,}99;\, 4{,}88]$. Além disso, `validacao_postura_c02.md` registra que `geometria_plano` teve apenas **1/376 (0,27%)** de pedestres classificados como `lying` e **0/275** vítimas como `standing` (perdeu só por abstenção `unknown`), que a regra simples `razao` teve **88,7%** de recall em `lying`, e que o YOLOv8s fine-tuned foi treinado com classe única `person` mesmo o anotador rotulando `vitima` e `pedestre` separadamente. Assim, H2 não demonstra necessidade de VLM para rejeitar pedestres; demonstra apenas que *avaliar postura* vence *não avaliar postura* — algo que um filtro geométrico de 1 linha (`w/h > 1.2`) ou um YOLO de 2 classes resolveria a 0 ms e 0 chamadas de VLM.
  2. **Viés geométrico de altitude na `varredura_fixa` (H3):** `varredura_fixa` decola a **3\,m** (vs. **5\,m** nos agentes) e para na 1ª detecção (passos 1–7 em 12/12 runs; `max_z ≤ 3,00 m`, nunca subindo a 6\,m ou 9\,m). Com VFOV = $36{,}26^\circ$ e pitch $-25^\circ$, a 3\,m o topo do quadro corta o solo plano em **24,9\,m**, deixando vítimas (20,99–34,27\,m) fora do quadro em **46/47 quadros (97,9%)** de `varredura_fixa`, enquanto pedestres em ≤ 12\,m ocupam o centro do quadro. Comparar Hybrid a 5\,m com `varredura_fixa` a 3\,m em `qualquer_pessoa` torna H3 (`12/12` vs `0/12`) um artefato de geometria e política.
- **ANTES / DEPOIS sugerido:**
  - *ANTES (`sections/methodology.tex:80–83`):* `A geometric posture rule on the box reached only 55.3\% recall on lying people in simulator frames, so the two conditions without VLM confirmation confirm any person (policy ``any person'', fixed before the campaign). Their contrasts with Hybrid compare complete perception strategies and do not isolate the box source.`
  - *DEPOIS:* `A geometric posture rule on the box reached 55.3\% recall on lying people (80.1\% on standing, with 1/376 standing-as-lying errors and 30.3\% abstentions; a plain width/height ratio reached 88.7\% lying recall), below our pre-set 90\% per-class gate; hence the two non-VLM conditions ran under an ``any person'' policy (no posture filter) over the same single-class detector. Consequently, H2 and H3 compare Hybrid against posture-blind baselines, not against a posture-filtered or two-class detector. Moreover, because the fixed sweep begins at 3\,m altitude (versus 5\,m for the agent arms) with a $25^{\circ}$ downward camera ($36.3^{\circ}$ vertical FOV, top ray $6.9^{\circ}$ below horizon, ~24.9\,m flat-ground range at 3\,m) and stops at the first hit, it never climbed to 6\,m or 9\,m and saw a victim in only 1 of 47 inspected frames.`
  - E na `Discussion` (`sections/discussion.tex:25–27`), explicitar a separação observada em `w/h` (`0.33–0.65` vs `2.99–4.88`) como limitação central: um filtro simples de razão de aspecto ou um YOLO de 2 classes não foi testado e constitui baseline obrigatório em trabalho futuro (ou antes da submissão!).

---

### MF-3 [CRÍTICO] — Título, Abstract, Contribuição (i) e Table I prometem "Closed-Loop" e "Person Search" que o experimento não exercitou (47/48 runs estacionárias em ≤ 0,14\,m)

- **Arquivo e linha:** `root.tex:63`, `90–92`; `sections/introduction.tex:20–23`, `52–54`, `62–65`; `sections/related_work.tex:135` (Table I); `sections/conclusion.tex:4–6`.
- **O que está escrito:**
  - Título (`root.tex:63`): `MissionAgent: Closed-Loop VLM Tool-Calling for UAV Person Search in a Simulated Landslide`
  - Contribuição (i) (`sections/introduction.tex:52–54`): `(i) MissionAgent, an architecture that executes natural-language UAV missions in closed loop through deterministic tools under action-level safety limits;`
  - Table I (`sections/related_work.tex:135`): `MissionAgent (ours)` recebe `CL: \checkmark^{e}` e `Safety guard: clamp + abort` e `Evaluation: 96 sim. missions^{f}`, enquanto `PEACE` recebe `CL: \circ^{a}` e `WareFly-VLA` recebe `CL: \circ^{d}`.
- **Por que está errado/frágil:**
  - Verificado em `manifest.json` (`tools.contagem`) e `pose.csv` (48 runs válidas):
    1. **12/12 `hibrido`** e **12/12 `yolo_only`** fizeram exatamente as mesmas 5 chamadas lineares (`get_drone_status`, `takeoff`, `search_for_target`, `land`, `complete_task`). Nenhum resultado de tool alterou o plano do agente no Hybrid.
    2. **47/48 missões** nunca se deslocaram horizontalmente mais que **0,14\,m** do ponto de decolagem (`hibrido`: 0,06–0,14\,m; `yolo_only`: 0,06–0,12\,m; `varredura_fixa`: 0,08–0,11\,m; `vlm_only`: 0,07–0,09\,m em 11/12). O drone decolou, girou o yaw no lugar e pousou — nunca navegou pelo deslizamento de 160×120\,m nem usou o raio de 40\,m. O artigo esconde isso (a coluna `Path (m)` de `tabela.tex` foi suprimida da Table II!).
    3. O **único** replanejamento adaptativo (`goto_relative` de 5,38\,m + 2ª `search_for_target`, 7 passos em `run_073_12`) e os **únicos** 2 `safe_abort` (`run_003_1`, `run_062_9`) ocorreram no braço **`vlm_only`** (sem detector), e o artigo sequer menciona o `goto_relative` do `vlm_only`.
    4. **0/48** runs dispararam clamp (`setpoints_clampados = 0`) ou recusa de guarda (`setpoints_recusados = 0`).
    5. Na Table I, dar `\checkmark^{e}` para `MissionAgent` em `CL` e `\circ` para `PEACE`/`WareFly-VLA` é duplo padrão explícito; somar as 48 runs do piloto saturado (`c01`) como `"96 sim. missions"` infla o $N$ efetivo.
- **ANTES / DEPOIS sugerido:**
  - *ANTES (Título, `root.tex:63`):* `MissionAgent: Closed-Loop VLM Tool-Calling for UAV Person Search in a Simulated Landslide`
  - *DEPOIS (Título honesto ao que os dados pagam):* `Detector-to-VLM Verification for UAV Victim Confirmation in a Simulated Landslide: A Pre-Registered Study` (ou `MissionAgent: Tool-Calling VLM Verification of Detector Candidates for Hover-Scan UAV Victim Search`)
  - *ANTES (Contribuição (i), `sections/introduction.tex:52–54`):* `(i) MissionAgent, an architecture that executes natural-language UAV missions in closed loop through deterministic tools under action-level safety limits;`
  - *DEPOIS:* `(i) MissionAgent, a ROS~2/PX4/Isaac Sim tool-calling architecture with per-tool altitude/radius clamps and structured per-instance confirmation (with adaptive replanning and guard interceptions implemented but not triggered in the Hybrid runs);`
  - *ANTES (Table I, `sections/related_work.tex:135`):* `\textbf{MissionAgent (ours)} & UAV, Isaac Sim (PX4, ROS~2) & \checkmark & \checkmark$^{e}$ & \checkmark & $\circ$ & \checkmark & clamp + abort & det$\rightarrow$VLM & 96 sim. missions$^{f}$ \\`
  - *DEPOIS:* `\textbf{MissionAgent (ours)} & UAV, Isaac Sim (PX4, ROS~2) & \checkmark & $\circ^{e}$ & \checkmark & $\circ$ & \checkmark & clamp + abort$^{g}$ & det$\rightarrow$VLM & 48+48 sim.$^{f}$ \\` (com nota $^{g}$: *Implemented, 0 clamps and 0 Hybrid aborts observed*; e em Results/Table II incluir o deslocamento horizontal máximo ≤ 0,14\,m em 47/48 missões e relatar o `goto_relative` de `run_073_12` em `vlm_only`).

---

### MF-4 [ALTO] — Afirmação factualmente falsa em `related_work.tex:66` ("only published cascade we found is Patrol Agent") e omissão de literatura-chave

- **Arquivo e linha:** `sections/related_work.tex:66–68`, `86–97`, `117–138` (Table I); `sections/methodology.tex:89`; `sections/appendix.tex:48`.
- **O que está escrito:**
  - `sections/related_work.tex:66–68`: *"For UAVs, the only published cascade we found is Patrol Agent; our study measures the same two quantities, the gain from the verifier and its cost, in closed-loop missions."*
- **Por que está errado/frágil:**
  - **Refutação direta #1 — CloudTrack** (Blei et al., **ICRA 2025**, pp. 15893–15899, DOI `10.1109/ICRA55743.2025.11128514`, arXiv:2409.16111): publicado em conferência IEEE flagship; §III-B descreve literalmente um detector open-vocabulary promptado com superclasse `"person"`/`"human"` → recorte com margem de 50\,px → verificador VLM promptado com a descrição em linguagem natural da vítima em UAV SAR (`"The drone needs to find an injured person..."`) → rastreador real-time embarcado (Jetson Orin NX / Raspberry Pi 4), avaliado no SARD e Referring VOT22! Omitir CloudTrack destrói a credibilidade da revisão de literatura diante de qualquer revisor de robótica aérea.
  - **Refutação direta #2 — Shrinking POMCP** (Zhang et al., 3rd Int. Conf. Assured Autonomy, arXiv:2411.12967, §III-A): descreve explicitamente percepção UAV SAR em dois estágios (*"Our two-stage approach first detects generic objects [YOLO-World], then uses a vision-language model (VLM) to detect attributes and relations"*) integrada ao AirSim-ROS2.
  - **Outras lacunas bibliográficas que enfraquecem argumentos:**
    - **HERIDAL** (Božić-Štulić et al., *IJCV* 127:1256–1278, 2019, DOI `10.1007/s11263-019-01177-1`): usado no treino do detector (`methodology.tex:89`, `appendix.tex:48`), mas sem entrada no `ref.bib` nem `\cite{}`.
    - **FlySearch** (Pardyl et al., NeurIPS 2025 Datasets & Benchmarks): benchmark público de exploração ativa de UAV com VLM em 3D fotorrealista (UE5) demonstrando falhas de VLMs em busca aérea; omiti-lo enfraquece a justificativa de criar cenário próprio e de não exercitar exploração espacial.
    - **QuadAgent** (Zhuang et al., arXiv:2604.02786): ataca exatamente o bloqueio de tools síncronas em laço ReAct de quadrotor (o mesmo problema arquitetural de `search_for_target`).
  *(Nota: conforme regra do projeto, não foram adicionadas entradas ao `ref.bib`; encaminhar ao bibliotecário na #90.)*
- **ANTES / DEPOIS sugerido:**
  - *ANTES (`sections/related_work.tex:66–68`):* `For UAVs, the only published cascade we found is Patrol Agent; our study measures the same two quantities, the gain from the verifier and its cost, in closed-loop missions.`
  - *DEPOIS:* `For UAVs, detector-to-VLM cascades have been published in Patrol Agent~\cite{patrol2024agent} (without accessible metrics), CloudTrack (ICRA 2025, which cascades a generic person detector with a cloud VLM verifier over 50\,px-padded crops and an onboard tracker for SAR), and Shrinking POMCP (two-stage generic detector plus VLM attributes in AirSim-ROS~2, focused on POMDP planning). Unlike CloudTrack's tracking evaluation on video benchmarks, our study compares Hybrid, VLM-only, YOLO-only, and a fixed sweep inside a PX4/ROS~2/Isaac Sim tool-calling loop under a pre-registered per-instance protocol.` *(Inserir `\cite{}` após a #90 adicionar as entradas no `ref.bib`, e adicionar CloudTrack à Table I.)*

---

### MF-5 [ALTO] — Contradição factual sobre compartilhamento de boot por seed (apenas 3/12 seeds compartilharam 1 boot, não 12/12)

- **Arquivo e linha:** `sections/methodology.tex:100–102`; `sections/appendix.tex:17–18`.
- **O que está escrito:**
  - `sections/methodology.tex:100–102`: *"Each campaign crosses the four conditions with 12 seeds (1--12), 48 missions; the seed shuffles the order of the conditions and a seed shares one simulator boot."*
  - `sections/appendix.tex:17–18`: *"one simulator boot serves a seed."*
- **Por que está errado/frágil:**
  Verificado por `config.ground_truth.session_id` em todos os 48 manifests válidos (`runs.csv`):
  - **Apenas 3/12 seeds** (seeds 1, 2 e 3) compartilharam um único boot do simulador entre as quatro condições.
  - **8/12 seeds** (seeds 4, 5, 6, 7, 8, 9, 11, 12) rodaram em **2 boots distintos**, e a **seed 10** rodou em **3 boots distintos** (`varredura_fixa` em `312d5a3b`, `vlm_only` em `14fdaa3b`, `yolo_only` + `hibrido` em `a8fd3338`) por causa das 26 re-execuções por infraestrutura (`http_429` e `url_error`). Em particular, em **8/12 seeds** `varredura_fixa` rodou em boot diferente dos braços com agente, e nas seeds 4, 6 e 10 os próprios braços com agente foram separados em boots e horários diferentes (inclusive cruzando a vigência da Emenda 1 nas 8 runs finais `run_067_10`–`run_074_12`).
- **ANTES / DEPOIS sugerido:**
  - *ANTES (`sections/methodology.tex:101–102`):* `the seed shuffles the order of the conditions and a seed shares one simulator boot.`
  - *DEPOIS:* `the seed shuffles the order of the conditions and nominally shares one simulator boot; in \texttt{c02}, infrastructure re-executions split seeds 4--12 across two boots (three on seed 10), so only seeds 1--3 shared a single boot across all four conditions.`
  - Ajustar igualmente `sections/appendix.tex:17–18`.

---

### MF-6 [ALTO] — Fig. 1 (`fig1_arquitetura.pdf`/`png`) contradiz a arquitetura real do código e a própria legenda

- **Arquivo e linha:** `sections/introduction.tex:33–42`; `figures/src/fig1_arquitetura.d2:22`, `28`, `35`.
- **O que está escrito/desenhado:**
  - Caixa inferior esquerda: `"Isaac Sim / camera, YOLO"` com seta tracejada direta para `"MissionAgent / VLM + memory"`.
  - Caixa inferior direita: `"Serial guards / 1 altitude, radius / 2 MAVROS link / 3 OFFBOARD, armed"`, enquanto a legenda logo abaixo (`introduction.tex:38–40`) diz `"Guards are per-tool preconditions on position setpoints, not a check of every setpoint"`.
- **Por que está errado/frágil:**
  1. **YOLO não roda no Isaac Sim** (Windows/GPU): YOLO roda dentro da camada de tools (`V2RosTools._run_yolo_detection`, `ros_tools.py:692`) no nó `v2_vlm_agent` em **CPU no WSL**! E o fluxo visual no Hybrid não vai de `Isaac Sim` direto para o planejador VLM: vai `Isaac Sim (camera) → Deterministic tools (YOLO + numbered boxes) → VLM verifier → structured confirmation → tool result → MissionAgent memory`.
  2. Chamar a caixa vermelha de `"Serial guards"` entre `Deterministic tools` e `MAVROS / PX4` contradiz a própria legenda e o código (`set_yaw`, `rotate_yaw`, `hover` em `ros_tools.py:1402–1415` não passam por essas pré-condições).
- **ANTES / DEPOIS sugerido:**
  - *ANTES (`fig1_arquitetura.d2`):* `sense: "Isaac Sim\ncamera, YOLO"`, `guards: "Serial guards\n..."`, `sense -> vlm`.
  - *DEPOIS:* separar `Isaac Sim (world, RGB camera)` de `Perception tools (YOLO CPU + numbered-box VLM verifier)`; renomear a caixa vermelha para `"Per-tool guards (takeoff: link, alt/rad; goto_*: OFFBOARD, armed, alt/rad)"` dentro ou acoplada a `Motion tools`; e incluir ao menos uma **nova figura** mostrando o cenário 160×120\,m (origem, zonas de vítimas 18–35\,m, pedestres, alcance do FOV a 3\,m vs. 5\,m) e um quadro real de confirmação com caixas numeradas.

---

### MF-7 [ALTO] — Reprodutibilidade bloqueada por ausência de URL do repositório (#95) e omissão da prosa falsa da #127 e da língua da instrução

- **Arquivo e linha:** `sections/introduction.tex:25–27` (rodapé 1); `sections/methodology.tex:67–69`, `128–136`; `sections/appendix.tex:8–10`, `20`, `113–120`.
- **O que está escrito:**
  - `introduction.tex:26`: `"available in the project repository"` (sem URL).
  - `methodology.tex:67–69`: cita a instrução em inglês sem informar que foi traduzida.
  - `appendix.tex`: não avisa que os 12 manifests de `varredura_fixa` contêm a prosa incorreta `"postura pela razao largura/altura"` em `resultado.resumo_agente` (`scripts/baseline_varredura.py:265`, issue #127).
- **Por que está errado/frágil:**
  - Sem URL pública estável (agora que o artigo **não** é double-blind!), um revisor não pode auditar manifests, scripts ou o código — o rodapé 1 fica como promessa vazia.
  - Nos 48 manifests, `tarefa` está em português (`'Decole ate 5 metros e procure uma pessoa deitada no chao...'`), e os prompts internos do VLM também estão em português (`tool_defs.py`, `confirmacao_instancia.py:464–489`); como comportamento de VLM varia por idioma, omitir isso prejudica reprodutibilidade. Além disso, a instrução pede `"wearing light clothes"`, mas os assets de vítima incluem traje escuro (`F_Business_02`, confirmado com `"vestindo roupas escuras"` em `hibrido` seeds 11–12 e `vlm_only` seed 6).
  - Quanto à **issue #127**: `methodology.tex:134` já declara corretamente que `posture: "lying"` é gravado por atribuição nos braços sem VLM, **mas** nada no Apêndice avisa que `resultado.resumo_agente` em todos os 12 manifests de `varredura_fixa` afirma o oposto (`"postura pela razao largura/altura"`), o que parecerá fraude ou bug a qualquer revisor que abra um manifest.
- **ANTES / DEPOIS sugerido:**
  - *ANTES (`introduction.tex:25–27`):* `\footnote{The reference implementation is the ROS~2 node \texttt{v2\_vlm\_agent}, available in the project repository.}`
  - *DEPOIS:* incluir a URL pública/DOI estável (ex.: GitHub/Zenodo da #95) na nota de rodapé e no Apêndice.
  - *ANTES (`methodology.tex:67–69`):* `All conditions receive the same instruction, \emph{``Take off to 5 meters...''}`
  - *DEPOIS:* `All conditions receive the same instruction in Portuguese (translated here): \emph{``Take off to 5 meters...''} (all VLM prompts are in Portuguese; one of the five victim assets wears dark business attire, and the VLM still confirmed it by posture).`
  - *No `appendix.tex` (ao final da Subseção A):* adicionar nota explícita sobre a #127: `In \texttt{yolo\_only} and \texttt{varredura\_fixa}, manifests record \texttt{posture: "lying"} by policy assignment (\texttt{motivo: "postura\_nao\_avaliada"}), and \texttt{varredura\_fixa}'s free-text \texttt{resumo\_agente} contains legacy prose mentioning aspect-ratio posture classification; neither field affects SR, FP, or TTD, which are computed solely from per-instance IoU $\ge 0.5$.`

---

### MF-8 [MÉDIO] — Imprecisão conceitual em `adaptive2025detector`, imprecisão menor em `blpr2026robust` e referência desatualizada (`generating2025robot`)

- **Arquivo e linha:** `sections/related_work.tex:59–66`; `ref.bib:313–320`.
- **O que está escrito:**
  - `related_work.tex:59–62`: *"In endoscopy, a VLM verifier over the detector's candidates raises mean recall by 19.1 percentage points over ten model--dataset pairs, with precision changing by $-3.6$ to $+1.7$ percentage points, and the full pipeline takes 78\,ms per frame~\cite{adaptive2025detector}."*
  - `related_work.tex:63–66`: *"against 0.725 at 18\,ms for the detector alone and 0.881 at 1\,205\,ms for the VLM on every frame~\cite{blpr2026robust}."*
  - `ref.bib:313–320`: `generating2025robot` citado como `@misc` arXiv 2025.
- **Por que está errado/frágil:**
  1. Os números de `adaptive2025detector` (`+19.1 pp`, `-3.6` a `+1.7 pp`, `78 ms`) **estão numericamente corretos** segundo a Tabela 2 e o texto de arXiv:2512.12492, **porém a frase soa matematicamente impossível**: um verificador sobre candidatos fixos não pode *aumentar* recall em +19,1 pp! O ganho de recall em AdaptiveDetector vem de **reduzir/adaptar o limiar de confiança do YOLO** guiado por qualidade de imagem + verificador VLM com GRPO.
  2. Os números de `blpr2026robust` (`0.896 / 402 ms`, `0.725 / 18 ms`, `0.881 / 1,205 ms`) **estão numericamente corretos** segundo a Tabela 9 de arXiv:2604.09927, mas `"detector alone"` e `"every frame"` são imprecisos: na Tabela 9, `Raw` é o **reconhecedor OCR YOLO26x isolado** e as latências são **por placa** (`per plate`), não por quadro completo.
  3. **`generating2025robot`** foi publicado no **CoRL 2025** (*Proc. 9th Conf. Robot Learn.*, PMLR vol. 305, pp. 4767–4823, 2025) — citar como preprint arXiv enfraquece a bibliografia (encaminhar ao bibliotecário na #90).
- **ANTES / DEPOIS sugerido:**
  - *ANTES (`related_work.tex:59–62`):* `In endoscopy, a VLM verifier over the detector's candidates raises mean recall by 19.1 percentage points over ten model--dataset pairs, with precision changing by $-3.6$ to $+1.7$ percentage points, and the full pipeline takes 78\,ms per frame~\cite{adaptive2025detector}.`
  - *DEPOIS:* `In endoscopy, pairing VLM-guided adaptive detector thresholding with a GRPO-tuned VLM verifier raises mean recall by 19.1 percentage points over ten model--dataset pairs, with precision changing by $-3.6$ to $+1.7$ percentage points, at 78\,ms per frame for the full pipeline~\cite{adaptive2025detector}.`
  - *ANTES (`related_work.tex:64–66`):* `against 0.725 at 18\,ms for the detector alone and 0.881 at 1\,205\,ms for the VLM on every frame~\cite{blpr2026robust}.`
  - *DEPOIS:* `against 0.725 at 18\,ms for the YOLO character recognizer alone and 0.881 at 1\,205\,ms for the VLM on every plate~\cite{blpr2026robust}.`

---

### MF-9 [MÉDIO] — `discussion.tex:22–25` subdeclara evidência real de veto no Hybrid e omite retries HTTP 503 dentro das 48 runs válidas

- **Arquivo e linha:** `sections/discussion.tex:22–25`; `sections/results.tex:94–96`; `sections/appendix.tex:116`.
- **O que está escrito:**
  - `discussion.tex:22–25`: *"The aggregated files count confirmations and abstentions (1.58 per Hybrid mission), not rejected candidates, so the veto is inferred from confirmation precision, not counted."*
  - `results.tex:94–96`: *"Hybrid made 8.17 VLM calls per mission, 2.92 of them vision and 5.25 planning... YOLO-only made 5.08, all planning"* (sem explicar por que `5.25` e `5.08` superam `5.00` quando todas tiveram exatamente 5 passos).
  - `appendix.tex:116`: erro tipográfico `manifest;\texttt{vlm.modelos\_usados}` (falta espaço após `;`).
- **Por que está errado/frágil:**
  - Nos manifests e evidências do `hibrido`: houve **35 chamadas de visão** (0 retries 503 de visão) = **12 confirmações + 19 abstenções + 4 rejeições explícitas (`standing`)** = **23 quadros candidatos não confirmados antes da confirmação**; e em **11/12** quadros de confirmação do `hibrido`, havia 2–5 caixas YOLO simultâneas e o VLM escolheu `box_id > 1` (rejeitando diretamente caixas de pedestre de maior confiança dentro do próprio quadro!). Dizer que o veto é "apenas inferido" desperdiça a melhor evidência positiva do artigo — desde que o script agregador passe a extrair esses números para manter a regra de proveniência!
  - Nas 48 runs válidas ocorreram **13 erros HTTP 503 transitórios com retry**: 3 em `hibrido` (`run_014_4`, planejamento → 8 chamadas em 5 passos, gerando média 5,25), 1 em `yolo_only` (`run_067_10`, planejamento → 6 chamadas em 5 passos, média 5,08) e 9 em `vlm_only` (2 planejamento, 7 visão → 135 quadros + 7 retries = 142 tentativas de visão, média 11,83). Declarar isso explica imediatamente os decimais `5.25`/`5.08` e evita dúvida sobre contaminação de latência por erro de rede.
- **ANTES / DEPOIS sugerido:**
  - *ANTES (`results.tex:94–96`):* `Hybrid made 8.17 VLM calls per mission, 2.92 of them vision and 5.25 planning, against 17.08 (11.83 vision) for VLM-only; YOLO-only made 5.08, all planning, and the sweep none.`
  - *DEPOIS:* `Hybrid made 8.17 VLM HTTP attempts per mission (2.92 vision, 5.25 planning, including 3 transient HTTP~503 planning retries in one mission), against 17.08 (11.83 vision, including 7 HTTP~503 vision retries across 5 missions) for VLM-only; YOLO-only made 5.08 planning attempts (1 HTTP~503 retry), and the sweep none.`
  - *ANTES (`appendix.tex:116`):* `manifest;\texttt{vlm.modelos\_usados}`
  - *DEPOIS:* `manifest; \texttt{vlm.modelos\_usados}`

---

## 3. Separação entre "Potencial" e "Demonstrado" por Contribuição

| Contribuição declarada (`introduction.tex:51–60`) | **Demonstrado pelos dados (com evidência verificável)** | **Apenas potencial / arquitetural / não demonstrado** |
| --- | --- | --- |
| **(i) MissionAgent: arquitetura que executa missões UAV em LN em malha fechada via tools determinísticas sob guardas de segurança no nível da ação** | • Integração funcional executando 48 missões válidas na `c02` (e 48 na `c01`) sobre Isaac Sim 6.2 + Pegasus + PX4 v1.14.4 + MAVROS + ROS 2 + Gemini 2.5 Flash + YOLOv8s fine-tuned.<br>• Em `vlm_only`, 2 missões acionaram `safe_abort` (`land_seguranca`) e 1 missão (`run_073_12`) acionou `goto_relative` + 2ª `search_for_target`.<br>• 12/12 missões `hibrido` e `yolo_only` concluíram o fluxo linear `get_drone_status → takeoff → search_for_target → land → complete_task`. | • **Malha fechada adaptativa no Hybrid:** 0/12 replanejamentos; todas as 12 missões `hibrido` fizeram exatamente as mesmas 5 chamadas de tool.<br>• **Busca espacial de UAV:** 47/48 missões nunca se deslocaram horizontalmente > 0,14\,m; o raio de 40\,m e o terreno 160×120\,m não foram percorridos.<br>• **Eficácia das guardas de segurança:** 0/48 setpoints clampados, 0/48 recusados, 0 testes adversariais, 0 medições de colisão ou distância a obstáculos.<br>• **Voo real / transferência sim→real / uso de memória de missão:** fora do estudo. |
| **(ii) Medição de 3 condições de percepção contra varredura fixa (`c01` saturou; `c02` pré-registrada: Hybrid 12/12 vs. 4/12, 3/12, 0/12)** | • **Diagnóstico da `c01`:** critério espacial de distância do drone saturou em 48/48; reprojeção offline pontuou 24/48 confirmações (apenas `yolo_only` e `varredura_fixa`), com apenas 1/24 a ≤ 3\,m de vítima (e cobrindo um pedestre).<br>• **Na `c02` (sob o protocolo exato congelado):** Hybrid 12/12 (0 FP, IoU 0,821–0,968) superou `vlm_only` em chamadas de visão (2,92 vs. 11,83; $p_{\text{Holm}}=0{,}0039$) e não foi inferior em SR (H1a, $p_{\text{Holm}}=0{,}0010$); superou `yolo_only` em FP (0 vs. 0,67; H2) e `varredura_fixa` em SR (12/12 vs. 0/12; H3). | • **Superioridade real de SR/FP do Hybrid sobre um `vlm_only` bem formatado:** 7/7 "FPs" do `vlm_only` são bug decimal `y/10` sobre vítimas reais (SR semântico real ≥ 8/12, 0/10 pedestres).<br>• **Superioridade real de FP do Hybrid sobre um `yolo_only` competitivo:** `yolo_only` rodou sem filtro de postura (`qualquer_pessoa`) e em 1 classe, quando $w/h$ separa 100% dos 8 FPs (`0,33–0,65`) das 16 vítimas (`2,99–4,88`).<br>• **Superioridade sobre varredura fixa equivalente:** `varredura_fixa` começou a 3\,m (vítimas fora do FOV em 46/47 quadros) e parou no 1º pedestre.<br>• **Isolamento do que causou o salto `c01→c02`:** 3 variáveis mudaram juntas (critério, distância das vítimas, detector fine-tuned) sem ablação.<br>• **Generalização:** 1 cenário, 12 seeds, 1 VLM hospedado, detector sim→sim. |
| **(iii) Mecanismo do ganho (VLM vetando caixas erradas do detector) e seu custo (menos chamadas que `vlm_only`, mais lento que `yolo_only` quando este acerta)** | • **Contra `yolo_only` no mesmo quadro e entre quadros:** em 11/12 quadros de confirmação do `hibrido` havia 2–5 caixas YOLO e o VLM escolheu `box_id > 1` (rejeitando caixas de maior confiança); nos quadros anteriores, 23 chamadas de visão do `hibrido` terminaram sem confirmação (19 abstenções + 4 rejeições explícitas).<br>• **Custo de chamadas e tempo:** Hybrid fez 2,92 chamadas de visão (vs. 11,83 em `vlm_only`, redução de 4×) e TTD médio de 25,89\,s entre sucessos (vs. 19,60\,s nos 4 sucessos de `yolo_only`; tempo de missão 36,4\,s vs. 24,0\,s). | • **Atribuir o ganho sobre `vlm_only` ao "veto de caixas" ou a erros semânticos do `vlm_only`:** **refutado pelos dados** — contra `vlm_only`, o ganho de precisão de caixa veio de o YOLO fornecer a geometria imune ao bug `y/10` do Gemini, além de evitar 2/12 `safe_abort`.<br>• **Necessidade do VLM para o veto de postura neste cenário:** não demonstrada, pois uma regra trivial de `w/h` ou YOLO 2-classes não foi comparada e tem custo ~0 ms.<br>• **Trade-off de latência sem viés de seleção:** comparar TTD médio de 4 runs (`yolo_only`) contra 12 runs (`hibrido`) mistura latência com seleção das seeds mais fáceis. |

---

## 4. O que um Revisor Cético do ICUAS Vai Atacar Primeiro

Em ordem de impacto letal numa rodada real de revisão do ICUAS:

1. **"Por que o seu `vlm_only` acertou só 3/12 quando o Gemini 2.5 Flash é bom em detecção — vocês auditaram os 7 falsos positivos?"**
   - Assim que o revisor perguntar se os 7 FPs do `vlm_only` eram pedestres ou caixas deslocadas (o artigo nem sequer separa `pedestre` de `nenhuma` nos FPs!), o bug `y/10` desmonta o número-manchete `3/12` e a frase *"VLM-only errs in deciding what it found"*.
2. **"Vocês desligaram a postura no `yolo_only` (`qualquer_pessoa`) e treinaram YOLO em 1 classe — por que um VLM de 4 segundos por chamada e não um filtro `w/h > 1.2` ou YOLO com 2 classes (`lying`/`standing`)?"**
   - Com 10 pedestres em pé e 5 vítimas deitadas no mesmo terreno sintético onde o detector já foi fine-tuned com rótulos do anotador do Isaac, qualquer revisor de visão computacional / UAV apontará imediatamente que **treinar 2 classes (`lying_person`, `standing_person`) ou filtrar por `w/h`** é o baseline óbvio de custo zero. Como todas as vítimas na `c02` têm $w/h \in [2{,}99;\, 4{,}88]$ e todos os FPs do `yolo_only` têm $w/h \in [0{,}33;\, 0{,}65]$, H2 parece fabricada por escolha de baseline fraco.
3. **"Por que a `varredura_fixa` tirou 0/12 se ela usa o MESMO YOLO e a MESMA política `qualquer_pessoa` que o `yolo_only` (que tirou 4/12)?"**
   - A resposta real — `varredura_fixa` decola para **3\,m** enquanto os agentes decolam para **5\,m**, e a 3\,m a câmera a $-25^\circ$ mal enxerga 25\,m, deixando vítimas fora do quadro em 46/47 quadros — faz H3 parecer um bug de desenho experimental não controlado.
4. **"Isso não é 'Closed-Loop' nem 'UAV Search': o drone decolou 5\,m, girou no lugar e pousou!"**
   - Um revisor do ICUAS lê *"UAV Person Search"* e espera planejamento de cobertura/exploração, navegação sobre o deslizamento de 160×120\,m, desvio de obstáculos e replanejamento. Descobrir que 47/48 missões se moveram ≤ 0,14\,m horizontalmente, que 12/12 runs Hybrid executaram 5 calls idênticas e que `search_for_target` encapsula a varredura inteira numa única tool síncrona derruba imediatamente o posicionamento como arquitetura de controle em malha fechada.
5. **"Vocês afirmam que Patrol Agent é a única cascata publicada em UAVs, mas ignoram CloudTrack (ICRA 2025) e FlySearch (NeurIPS 2025)."**
   - Em conferência IEEE de UAVs, errar o estado da arte em uma afirmação de unicidade (*"the only published cascade we found"*) quando um paper do ICRA 2025 (grupo de Wolfram Burgard) faz exatamente `person detector → crop → VLM semantic verification` para UAV SAR gera perda imediata de confiança no resto do manuscrito.
6. **"Cadê a evidência visual, o código e a generalização?"**
   - Um artigo de 8 páginas sobre visão em UAV sem **nenhuma imagem do simulador nem de uma detecção/confirmação** (só 2 figuras: um diagrama de 6 caixas errado e 4 barras), sem URL pública do repositório (#95), com detector avaliado *sim→sim* sobre apenas 10 vítimas distintas, e com 26/74 execuções descartadas por quota/rede quebrando o pareamento de boot em 9/12 seeds.

---

## 5. O que Foi Verificado (e Como) vs. Julgamento por Leitura

### A. Verificado por comando, script ou fonte primária externa

| Item verificado | Como foi verificado (comando / arquivo / fonte) | Resultado objetivo |
| --- | --- | --- |
| Validação estrita do protocolo `c02` | `python -I -X utf8 .zcode/skills/analise-resultados/scripts/agregar_runs.py npl-drone-tracking/runs/c02_deslizamento --validar --protocolo c02` | `74 execucoes validas [lidas], 0 problemas`, 26 marcadas inválidas (23 `http_429`, 3 `url_error`), `validacao: OK`. |
| Fidelidade numérica das Tables II, III e VI | Script Python sobre `results/c02_deslizamento/{resumo,vlm,plano_c02,runs}.csv` e os 74 `manifest.json` (`audit_manuscript_numbers.py`) | **100% de concordância** entre todos os números das Tables II, III e VI e os CSVs/manifests (incluindo arredondamento de `p_Holm`: `0.00024169 × 4 = 0.00096674 → 0.0010`). |
| Chamadas de ferramenta e replanejamento (`tools.contagem`) | Script Python sobre os 48 manifests válidos (`audit_c02.py`) | 12/12 `hibrido` e 12/12 `yolo_only`: exatamente `{get_drone_status:1, takeoff:1, search_for_target:1, land:1, complete_task:1}`. Em `vlm_only`: 2 `safe_abort` (`run_003_1`, `run_062_9`), 1 `get_drone_status:2` (`run_056_7`), 1 replanejamento com `goto_relative:1` + `search_for_target:2` (`run_073_12`). |
| Deslocamento horizontal real e altitudes (`pose.csv`) | Script Python sobre todos os 48 `pose.csv` válidos (`audit_c02_deep.py`) | `hibrido`: 0,06–0,14\,m (`max_z` 4,97–5,02\,m); `yolo_only`: 0,06–0,12\,m (`max_z` 4,08–5,00\,m); `varredura_fixa`: 0,08–0,11\,m (`max_z` 2,95–3,00\,m); `vlm_only`: 0,07–0,09\,m em 11/12, e 5,38\,m em `run_073_12`. |
| Guardas (`setpoints_clampados`, `setpoints_recusados`) | Script Python sobre `manifest.seguranca` nos 48 válidos (`audit_c02_deep2.py`) | `setpoints_clampados = 0` em 48/48; `setpoints_recusados = 0` em 48/48. |
| Bug `y/10` nas 10 confirmações de `vlm_only` | Cruzamento de `manifest.deteccao.confirmacoes[0].box` × `gt_frames.jsonl` × JSONs em `C:/projs/msc/npl-drone-mestrado/npl-drone-tracking/runs/search_evidence/search_20261204_*/target_step_*.json` (`audit_vlm_decimal_bug.py`, `audit_evidences.py`) | 10/10 em quadros com vítima real; 0/10 pedestres; `x` casa em 1–5 px em 10/10; 3/3 com $y_{\text{norm}} \ge 0{,}10$ dão IoU 0,787–0,890; 7/7 com $y_{\text{norm}} < 0{,}10$ dão IoU 0,000; 6/7 têm $y_{\text{VLM}}/y_{\text{GT}} \approx 7{,}5\text{--}10{,}6\times$; dividir `y/10` recupera IoU 0,667–0,819 em 5/7 (SR ≥ 8/12). Sensibilidade H1a calculada por `agregar_runs.nao_inferioridade_pareada_exata`: `8/12` → $p=0{,}0095$, `10/12` → $p=0{,}0356$. |
| Escolha multi-caixa e contagem de vetos no `hibrido` | `manifest.json` + JSONs de evidência do `hibrido` (`audit_c02_mechanisms.py`, `audit_evidences.py`, `audit_details.py`) | 35 chamadas de visão (0 retries 503 de visão) = 12 confirmações + 19 abstenções + 4 rejeições explícitas (`run_053_6`, `run_069_11`, `run_072_12`). Em 11/12 confirmações, `n_cand` ∈ [2, 5] e `box_id > 1` (rejeitando caixa #1 de maior confiança). |
| Separação por razão de aspecto (`w/h`) | Script Python sobre as 36 caixas YOLO confirmadas (`audit_aspect.py`) e leitura de `runs/c02_smoke_gt/validacao_postura_c02.md` | Vítimas: `hibrido` 3,03–4,88 (12/12), `yolo_only` 2,99–4,60 (4/4). Pedestres: `yolo_only` 0,33–0,65 (8/8), `varredura_fixa` 0,06–0,69 (11/12) e 1,35 (1/12). Em `validacao_postura_c02.md`: `geometria_plano` 0/275 lying→standing, 1/376 standing→lying; `razao` 88,7% lying recall. |
| Visibilidade de vítimas e FOV a 3\,m na `varredura_fixa` | `logs/sim_seed1.yaml:111–114`, `ground_truth.json` (12 seeds), `gt_frames.jsonl` (48 runs) (`audit_c02_deep2.py`, `audit_c02_mechanisms.py`) | VFOV = $2\arctan(11{,}785/36)=36{,}26^\circ$, raio superior $-6{,}87^\circ$, alcance plano a 3\,m = 24,9\,m vs. vítimas em 20,99–34,27\,m. Vítima visível em apenas 1/47 quadros de `varredura_fixa` (passos 1–7, nunca alcançou 6\,m/9\,m). |
| Compartilhamento de boot (`gt_session_id`), idioma e erros 503 | `manifest.json` (48 válidos) (`audit_c02.py`, `audit_details.py`) | 1 único boot compartilhado em apenas 3/12 seeds (1–3); 2 boots em 8/12 seeds; 3 boots na seed 10. 48/48 `tarefa` em português. 13 erros HTTP 503 com retry dentro das 48 válidas (3 `hibrido`, 1 `yolo_only`, 9 `vlm_only`). |
| Política `qualquer_pessoa` e issue #127 | Leitura direta de `confirmacao_instancia.py:86,245–251`, `tool_defs.py:82,107`, `scripts/baseline_varredura.py:265` e `manifest.json` | Confirmado: `por_yolo` retorna antes de `classificar_postura` com `posture="lying"` e `motivo="postura_nao_avaliada"`; 12/12 `varredura_fixa` gravam prosa falsa `"postura pela razao largura/altura"` em `resumo_agente`. |
| Correção da seed 8 (`yolo_only`) | `runs/c02_deslizamento/run_059_8/manifest.json` + `sections/appendix.tex` | Confirmado: `run_059_8` válida (`pedestre`, IoU 0,946), seed 8 completa (4/4), afirmação falsa removida do apêndice. |
| Fig. 1 e definição de `\appendix` | Leitura de `figures/src/fig1_arquitetura.d2`, inspeção visual de `figures/fig1_arquitetura.png`, `ros_tools.py:692,1344–1415` e `ieeeconf.cls:4064–4076` | Fig. 1 coloca `YOLO` em `Isaac Sim` e rotula `"Serial guards"` contra a legenda/código. `\appendix[Reproducibility]` é sintaxe válida em `ieeeconf.cls`. |
| Verificação bibliográfica externa (chaves não conferidas + contraexemplos) | Consultas diretas às APIs Crossref (`api.crossref.org/works/...`), arXiv (`export.arxiv.org/api/query`), HTML integral do arXiv (`arxiv.org/html/...`) e índice `proceedings.mlr.press/v305/` (`verify_refs.py`, `verify_paper_numbers.py`, `verify_tables_and_cascades.py`) + buscas web | • **CloudTrack**: ICRA 2025, pp. 15893–15899, DOI `10.1109/ICRA55743.2025.11128514`, arXiv:2409.16111 §III-B confirmado como cascata detector→VLM em UAV SAR.<br>• **Shrinking POMCP**: ICAA / arXiv:2411.12967 §III-A confirmado como percepção dois-estágios detector→VLM em UAV SAR.<br>• **FlySearch**: NeurIPS 2025 D&B confirmado.<br>• **QuadAgent**: arXiv:2604.02786 confirmado.<br>• **HERIDAL**: IJCV 2019, pp. 1256–1278, DOI `10.1007/s11263-019-01177-1` confirmado.<br>• `visa2026enhanced` (IROS 2026), `multiuav2026plat` (arXiv:2606.31073), `what2026guard` (arXiv:2610.05818; CoRL 2026 SPAIS Workshop): metadados e números conferidos.<br>• `generating2025robot`: texto/84,3%/safety brain conferidos, mas **publicado em CoRL 2025 (PMLR 305:4767–4823)** — `.bib` desatualizado.<br>• `adaptive2025detector` (arXiv:2512.12492) e `blpr2026robust` (MICAI 2026 / arXiv:2604.09927): números conferidos exatamente contra Tabelas 2 e 9, com imprecisões conceituais de redação apontadas no MF-8. |

### B. Julgamento por leitura e limites do que NÃO foi verificado com evidência primária

- **PDF compilado (`root.pdf`) e layout visual das 8 páginas:** não recompilado nem inspecionado visualmente página a página (conforme instrução do pedido: *"eu verifiquei, não precisa refazer"*); portanto, afirmações sobre contagem de páginas, ausência de `Overfull` e legibilidade da Fig. 2 (`c02_deslizamento_sr.pdf`) baseiam-se na informação fornecida e na leitura do código LaTeX, não em inspeção visual do PDF final.
- **PDFs fechados no Related Work (`look2026then` e `evidence2026fusion`):** verificados via metadados Crossref e resumos nas fichas locais (baseadas no abstract via Semantic Scholar); o texto integral de ambos é fechado e **não foi lido** — portanto, detalhes internos como "41,3% por fusão espaço-temporal" (`evidence2026fusion`) e a fase de aproximação (`look2026then`) ficam marcados como **não verificados contra o PDF completo**.
- **Demais chaves já auditadas pelo bibliotecário na #90 (`closed2024loop`, `comparative2025analysis`, `wi2026fi`, `plug2023safety`, `how2024can`, `onfly2026onboard`, `peace2026planner`, `agentic2025uavs`, `patrol2024agent`):** não foram re-auditadas linha a linha nos PDFs originais nesta rodada (apenas conferido o escopo de `bibliotecario-precheck-2026-12-03.md` e coerência interna com `related_work.tex`).
- **Comportamento contrafactual de `vlm_only` sob escala `[0, 1000]` e de `yolo_only` sob filtro `w/h` ou YOLO 2-classes:** o recálculo `y/10` e a separabilidade `w/h` provam o mecanismo nos **quadros já capturados**, mas não equivalem a rodar o sistema em malha fechada (por exemplo, se `yolo_only` rejeitasse o pedestre do passo 2, seguiria girando e poderia encontrar uma vítima ou outro pedestre em passo posterior). Só uma nova execução controla esse efeito dinâmico.
- **Eficácia de `c02_yolov8s_person.pt` fora do simulador e treino HERIDAL:** os números do detector (`91,5%`, `1,2%`, `0,019 FP/quadro`) foram conferidos contra `docs/detector_historico.md` e `protocolo.md`, não re-executando a inferência sobre as imagens de `runs/c02_detector/` (que ficam fora do git).
