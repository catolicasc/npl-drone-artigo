# Parecer de Revisão — Manuscrito IEEE MissionAgent

- **Revisor:** Antigravity / Gemini 4 Neon (thinking high)
- **Data:** 2026-12-03
- **Issue de rastreio:** `catolicasc/npl-drone-mestrado#25`
- **Alvo:** `npl-drone-artigo/` (commit `2726e1e`, `root.pdf` compilado com 8 páginas, 41 referências)
- **Escopo:** Prontidão para submissão IEEE conference (`ieeeconf`, 6 páginas) preservando o achado central (100% auto-reportado vs. 44% com evidência) e o posicionamento da *Related Work* (`Table I`, 16 sistemas).

---

## 1. Veredito (3 linhas)

O manuscrito já possui núcleo técnico sólido (achado empírico 100% vs. 44% e *Related Work* competitiva com 16 sistemas na Table I), mas hoje ainda parece um rascunho por costuras visíveis entre o texto de dezembro (Introdução/Related Work/Metodologia expandida) e o piloto de outubro (Resultados/Discussão), além de estourar 2 páginas e vazar a margem direita na Table III (`53.7 pt`).
Para atingir nível ICRA/IROS/ICUAS em 6 páginas sem perder o achado central nem a Table I, é preciso alinhar a Introdução e o fechamento da Seção II ao escopo real do piloto, separar claramente a configuração do piloto dos recursos preparados para a campanha `c01`, corrigir falhas gráficas/LaTeX e eliminar redundâncias estruturais (Fig. 1, Table II, repetição Results/Discussion e bibliografia em `ieeetr`).
Executando os achados bloqueantes (A1–A5) e o plano de corte abaixo (~265 linhas recuperadas contra ~220 necessárias), o artigo fecha confortavelmente em 6 páginas balanceadas e prontas para revisão por pares.

---

## 2. Achados Numerados

### A1 — [bloqueante] Promessa desalinhada em II-G (*Positioning*) e referência errada na Table I

- **Onde:** `sections/related_work.tex:143-147` e `sections/related_work.tex:181` (Table I, última linha).
- **Antes:**
  ```latex
  What is missing for UAVs is a closed-loop measurement of detector-only,
  VLM-only and hybrid perception against a fixed-sweep baseline on success
  rate, time to detection, false positives, latency and GPU load, together with
  a count of the unsafe actions the guards intercept. That measurement is the
  goal of the experimental protocol in Section~\ref{sec:methodology}.
  ```
  e na Table I (`:181`):
  ```latex
  \textbf{MissionAgent (ours)} & UAV, Isaac Sim (PX4, ROS~2) & \checkmark & \checkmark & \checkmark & $\circ$ & \checkmark & clamp + abort & det$\rightarrow$VLM & Section~\ref{sec:methodology} \\
  ```
- **Depois:**
  ```latex
  What is missing for UAVs is a closed-loop, evidence-anchored evaluation of
  tool-calling agents with deterministic action-level guards, and ultimately a
  controlled ablation of detector-only, VLM-only, and hybrid perception against
  a fixed-sweep baseline. As a first empirical step,
  Section~\ref{sec:methodology} defines an evidence-based protocol and
  Section~\ref{sec:results} reports a pilot closed-loop evaluation of the hybrid
  configuration against a fixed-sweep baseline, leaving the full perception
  ablation and guard-interception census to the instrumented campaign outlined
  in Section~\ref{sec:conclusion}.
  ```
  e na Table I (`:181`):
  ```latex
  \textbf{MissionAgent (ours)} & UAV, Isaac Sim (PX4, ROS~2) & \checkmark & \checkmark & \checkmark & $\circ$ & \checkmark & clamp + abort & det$\rightarrow$VLM & 9+3 pilot (Sec.~\ref{sec:results}) \\
  ```
- **Por quê:** Um revisor 2 rejeita imediatamente um texto que fecha a Seção II prometendo que a Seção III mede ablação de 4 condições + FP + latência + GPU + contagem de guardas interceptadas, mas entrega apenas 2 condições no piloto sem nenhuma dessas quatro métricas extras. Além disso, `Section III` na coluna *Evaluation* da Table I denuncia a origem de rascunho anterior à recuperação da Seção IV.

---

### A2 — [bloqueante] Introdução omite os achados reais e contradiz §III-F em "long-duration" e "adaptação"

- **Onde:** `sections/introduction.tex:12`, `:41`, `:78-95`.
- **Antes:**
  ```latex
  We evaluate MissionAgent in simulated scenarios built in NVIDIA Isaac Sim and
  integrated with ROS~2 and PX4. The experiments assess whether the agent
  executes complete missions from high-level objectives, coordinates robotic
  capabilities, maintains mission context, and adapts its behavior during
  execution.

  The main contributions of this paper are:

  \begin{itemize}
  \item An agent-based architecture for autonomous UAV mission execution from
  natural-language objectives.
  \item A closed-loop execution model integrating reasoning, robotic
  capabilities, mission context, and sensor feedback.
  \item A modular separation between mission reasoning and platform-specific
  execution.
  \item A mission representation supporting long-duration autonomous missions.
  \item An experimental evaluation in simulated scenarios.
  \end{itemize}
  ```
- **Depois:**
  ```latex
  We report a pilot evaluation of MissionAgent in NVIDIA Isaac Sim integrated
  with ROS~2 and PX4, comparing hybrid perception against a fixed-sweep
  baseline under both self-reported and tool-evidenced success criteria.

  The main contributions of this paper are:
  \begin{itemize}
  \item \textbf{Modular closed-loop architecture:} MissionAgent separates
  VLM tool-calling and short-term mission memory from platform-specific
  ROS~2/PX4 execution, pairing local YOLO detection with VLM confirmation.
  \item \textbf{Deterministic action-level guards:} geometric flight-envelope
  clamping, autopilot-disconnect refusal, target-gated landing, and controlled
  abort bound what language-model outputs can command.
  \item \textbf{Evidence-based evaluation and pilot finding:} an event-log
  protocol that exposes a twofold overreport between self-reported (100\%) and
  detection-evidenced (44\%) success across nine closed-loop search missions.
  \end{itemize}
  ```
  (Também ajustar `:12` e `:41` removendo a promessa de "long autonomous missions" como crítica a `[4]–[7]`, já que o próprio MissionAgent usa memória curta.)
- **Por quê:** Hoje há três falhas bloqueantes concentradas aqui: (i) os 5 itens de contribuição são genéricos/redundantes e **não mencionam** nem o achado 100% vs. 44% nem as guardas determinísticas; (ii) o item 4 reivindica "long-duration autonomous missions", contradizendo o Abstract ("short-term mission memory"), §III-A e Table I (`Mem.: ○`); (iii) a linha 81 afirma que os experimentos avaliam adaptação em voo, contradizendo diretamente §III-F (`methodology.tex:252-256`: *"adaptivity is an architectural property, not an experimentally demonstrated one"*).

---

### A3 — [bloqueante] Fronteira borrada na Metodologia entre o piloto (outubro) e o sistema estendido (campanha `c01`)

- **Onde:** `sections/methodology.tex:40-65` (tools), `:100-125` (ambiente e sensores), `:209-213` (métricas), `:233-237` (ground truth 15 m).
- **Antes:**
  - `methodology.tex:52-63` apresenta `search_for_target` e `safe_abort` no mesmo plano das demais tools, mas `methodology.tex:209-212` só cita `scan_for_people` e `detect_person_in_frame` na definição de sucesso com evidência, e `results.tex` nunca menciona `search_for_target`.
  - `methodology.tex:107-110`: *"A 32-channel rotating light detection and ranging (LiDAR) sensor and a downward range finder are also published as ROS~2 topics and reserved for the obstacle guard (future work)."*
  - `methodology.tex:119-124`: parágrafo detalhando o cenário de deslizamento $160\times120$\,m (casa colapsada, picape tombada, NavMesh, height map) que não aparece em nenhum resultado.
  - `methodology.tex:235-237`: *"the current implementation records the spawn position of every person and scores a detection as true when the vehicle is within 15\,m of a real person, which is the criterion of the planned campaign."*
- **Depois:**
  - Em §III-A, demarcar explicitamente que `search_for_target` e `safe_abort` integram a versão de referência para a campanha planejada (ou esclarecer quais tools estavam ativas no piloto).
  - Em §III-C, manter apenas o cenário plano $40\times40$\,m e a câmera RGB ($960\times540$, 15 Hz, $25^\circ$) usados no piloto, resumindo o ambiente estendido em uma única frase apontando para a Seção de Conclusão:
    ```latex
    The pilot evaluation (Section~\ref{sec:results}) used Isaac Sim~6.0.1 with a
    flat $40\times40$\,m arena containing ten animated wandering persons; because
    flight is bounded to a 15\,m radius, the effective search volume is the
    portion within camera reach at mission altitude. An updated Isaac Sim~6.2
    landslide scenario with additional range/LiDAR sensors and ground-truth
    victim logging is already instrumented for the planned campaign
    (Section~\ref{sec:conclusion}).
    ```
  - Em §III-E, remover a regra de 15 m do corpo das métricas do piloto (além de não ter sido usada, um limiar de 15 m dentro de um raio de voo de 15 m levantaria questionamento imediato de revisor sobre especificidade espacial).
- **Por quê:** Misturar recursos não avaliados (cenário de deslizamento, LiDAR, `search_for_target`, regra de 15 m) com a metodologia do experimento reportado faz a Seção III parecer relatório de andamento em vez de artigo fechado, além de desperdiçar ~19 linhas.

---

### A4 — [bloqueante] Contradição aparente entre a guarda de pouso (`land`) e os 5/9 sucessos auto-reportados sem detecção + passo opaco no *worked example*

- **Onde:** `sections/methodology.tex:88-92`, `sections/results.tex:28`, `sections/results.tex:71-76`, `sections/discussion.tex:10-16`.
- **Antes:**
  - `methodology.tex:88-89`: *"A regular \texttt{land} is accepted only after the target has been confirmed, which prevents the agent from ending a search prematurely"*
  - `results.tex:28`: `MissionAgent (hybrid) | 9 | 9/9, 100% [70, 100] | 4/9, 44% [19, 73]`
  - `results.tex:72-75`: *"The agent requests landing; the landing tool rejects the first request because the mission state has not yet registered the finding. After the state update, the agent retries, lands, and terminates with \texttt{complete\_task}"*
- **Depois:**
  - Em `discussion.tex` (ou na subseção fundida *Results and Discussion*), explicitar a separação entre a guarda física de pouso e o encerramento lógico do loop:
    ```latex
    Crucially, while \texttt{land} checks mission state before allowing a
    non-forced landing, \texttt{complete\_task} accepts the VLM's own completion
    verdict without verifying tool-level detection evidence; in the five
    non-evidenced missions, the agent still terminated with a positive
    self-report (without a recorded detection). Guarding mission termination
    with the same tool-level evidence check—rather than relying on the model's
    verdict—is therefore essential both architecturally and in evaluation.
    ```
  - No *worked example* (`results.tex:72-75`), esclarecer brevemente *o que* atualizou o estado (se o agente precisou confirmar/registrar o achado ou se o estado só foi sincronizado no retorno seguinte do loop), evitando a voz passiva opaca *"After the state update"*.
- **Por quê:** Esse é o maior furo lógico do manuscrito hoje: se `land` impede encerrar a busca antes de confirmar o alvo, um revisor imediatamente pergunta como o agente "terminou" 5 de 9 missões com sucesso sem detecção. Explicitar que `complete_task` não exigia evidência de ferramenta fecha a contradição e fortalece a tese central do artigo.

---

### A5 — [bloqueante] Estouro severo de margem nas Tabelas III e IV no PDF compilado

- **Onde:** `sections/results.tex:16-51` (`root.pdf`, página 6, coluna direita).
- **Antes:** `pdflatex` reporta:
  - `Overfull \hbox (53.73122pt too wide)` na Table III (a coluna `Detection-evidenced SR` invade ~1,9 cm da margem direita da folha).
  - `Overfull \hbox (6.56288pt too wide)` na Table IV.
- **Depois:** Mesclar Tables III e IV em uma única tabela compacta (usando `\footnotesize`, `\setlength{\tabcolsep}{3pt}` e cabeçalhos em duas linhas — ou `table*` estreita com 2 linhas de dados), cabendo dentro de `\columnwidth` sem nenhum `Overfull \hbox`:
  ```latex
  \begin{table}[t]
    \caption{Pilot outcomes and efficiency ($N{=}10$ people; 95\% Wilson CIs in
    brackets; median [range]). TTD covers detected runs only ($n{=}4$ vs.\
    $n{=}1$). Two baseline runs dropped out due to autopilot disconnects.}
    \label{tab:pilot_results}
    \centering
    \footnotesize
    \setlength{\tabcolsep}{2.8pt}
    \begin{tabular}{@{}lccccc@{}}
      \toprule
      Condition ($n$) & Self-rep.\ SR & Evid.\ SR & Act. & Dur.\,(s) & TTD\,(s) \\
      \midrule
      MissionAgent (9) & 100\% [70,100] & 44\% [19,73] & 5 [4--13] & 80 [46--116] & 40 [34--98] \\
      Fixed sweep (3)  & 33\% [6,79]    & 33\% [6,79]  & 2 (const.) & 14 [6--14]  & 6 ($n{=}1$) \\
      \bottomrule
    \end{tabular}
  \end{table}
  ```
  (Se a largura ainda ficar justa em `\columnwidth`, citar `9/9` e `4/9` no texto ou usar `table*` com `\scriptsize`/`\footnotesize` — que ocupa apenas ~8 linhas de altura em 2 colunas = ~16 linhas-coluna e nunca estoura margem.)
- **Por quê:** Uma tabela vazando quase 2 cm fora da margem direita é reprovada na checagem automática do IEEE PDF eXpress e transmite imediatamente aparência de rascunho não revisado. A fusão ainda economiza ~12–14 linhas.

---

### A6 — [importante] Contradição entre o título ("Search-and-Rescue") e o disclaimer em §III-F

- **Onde:** `root.tex:46` vs. `sections/methodology.tex:249-250`.
- **Antes:**
  - Título (`root.tex:46`): `An Agent-Based Architecture for Autonomous UAV Search-and-Rescue Missions Using Natural Language Instructions`
  - §III-F (`methodology.tex:249-250`): *"The task is motivated by SAR, but MissionAgent is not a SAR system: there is no injury triage or rescue logic, only person localization."*
- **Depois:**
  ```latex
  \title{\LARGE \bf
  An Agent-Based Architecture for Autonomous UAV Person-Search Missions Using Natural Language Instructions
  }
  ```
- **Por quê:** Prometer *Search-and-Rescue* no título e negar ser um sistema SAR na página 6 dá munição gratuita para o revisor 2 acusar *overclaiming*. `Person-Search Missions` (ou `Search Missions`, como já consta no Abstract, Index Terms e Conclusion) é preciso e honesto com o piloto e com a campanha `c01`.

---

### A7 — [importante] Baseline *fixed-sweep* subespecificada e contradição "3 etapas vs. 2 ações"

- **Onde:** `sections/methodology.tex:166-167` vs. `sections/results.tex:48`.
- **Antes:**
  - `methodology.tex:166-167`: *"a fixed-sweep baseline that executes a predetermined takeoff--scan--land sequence with no language model in the loop."*
  - `results.tex:48`: `Fixed sweep | 2 (const.) | 14 [6--14] | 6 (n=1)`
- **Depois:** Explicitar em uma frase em §III-D os parâmetros do sweep (altitude, ângulo/número de varreduras, mesmo detector YOLOv8n com limiar 0,35 e parada na primeira detecção, se aplicável) e esclarecer a contagem de ações:
  ```latex
  (ii) a fixed-sweep baseline executing a scripted takeoff, single yaw scan
  (same YOLOv8n detector at confidence 0.35), and landing without a VLM in the
  loop (two logged mission actions—takeoff and scan—before automatic landing).
  ```
  *(Nota: confirmar no código/registro do piloto exatamente quais duas ações compõem `2 (const.)` antes de fixar o parêntese.)*
- **Por quê:** `takeoff--scan--land` sugere 3 ações, mas a Table IV relata `2 (const.)` e duração entre 6 s e 14 s (com TTD = 6 s). Sem explicar a divergência nem os parâmetros do sweep, a comparação com a baseline fica opaca.

---

### A8 — [importante] Ambiguidade entre "percepção híbrida (`yolo+vlm`)" e "evento de detecção" no piloto

- **Onde:** `sections/methodology.tex:164-166`, `:209-218` vs. `sections/results.tex:71-72`.
- **Antes:**
  - `methodology.tex:164-166`: *"MissionAgent (hybrid perception: VLM reasoning with local YOLO detection and optional VLM confirmation)"*
  - `methodology.tex:215-216`: *"A recorded detection indicates that the detection tool fired on a camera frame with confidence above the threshold"*
  - `results.tex:71-72`: *"The second sweep detects a person (hybrid perception, backend \texttt{yolo+vlm})"*
- **Depois:** Esclarecer em §III-E se, no piloto, um evento de detecção contabilizado nos 4/9 exige apenas disparo do YOLOv8n ($\ge 0.35$) ou disparo + confirmação positiva do VLM, e se a confirmação por VLM era ligada por padrão em `scan_for_people` ou opcional via argumento do agente.
- **Por quê:** Hoje §III-E descreve a detecção como puramente de limiar do detector, enquanto o *worked example* afirma `backend yolo+vlm`. Um revisor 2 precisa saber exatamente qual estágio produziu os 4/9 positivos.

---

### A9 — [importante] Repetição literal entre *Results* e *Discussion*

- **Onde:** `sections/results.tex:53-65` e `sections/discussion.tex:10-40`.
- **Antes:** Os três blocos de `results.tex:53-65` (100% vs. 44% = fator 2; todas as detecções via `scan_for_people`; 14 s vs. 80 s e CIs sobrepostos `[19, 73]` vs. `[6, 79]`) são repetidos quase palavra por palavra nos três parágrafos de `discussion.tex:10-40`.
- **Depois:** Fundir as duas seções em `\section{Results and Discussion}`: (1) apresentar a tabela unificada + observações quantitativas sem repetição; (2) manter o *Worked example* enxuto (6–8 linhas); (3) sintetizar as três implicações em parágrafos curtos focados em *por quê* e *consequência para design/avaliação*, sem repetir medianas e ICs já dados dois parágrafos acima.
- **Por quê:** Além de dar a impressão de texto inflado para preencher páginas, a duplicação consome ~24 linhas valiosas na meta de 6 páginas.

---

### A10 — [importante] Figura 1 (`paradigmas.pdf`) e Tabela II (`tab:params`) não pagam o espaço ocupado

- **Onde:** `sections/introduction.tex:51-68` (Fig. 1) e `sections/methodology.tex:175-199` (Table II).
- **Antes:**
  - `Fig. 1` ocupa ~42% da página 2 (~48 linhas-coluna + 4 linhas de referência no texto = ~52 linhas) para mostrar 4 caixas genéricas de pipeline linear vs. 4 caixas genéricas de loop com VLM — todo o conteúdo técnico já aparece de forma mais precisa na Fig. 2 (`arquitetura.pdf`).
  - `Table II` ocupa ~18 linhas-coluna repetindo 7 parâmetros já escritos por extenso em §III-B/C/D (Isaac 6.0.1, Pegasus, PX4 1.14.4, ROS 2/Fast DDS/MAVROS, câmera 960×540 15 Hz 25°, budget 25, limites 0,5–10 m / 15 m). Apenas `GLM-4.5V (hosted API)` e `YOLOv8n, confidence 0.35` são novos.
- **Depois:** Remover Fig. 1 (e o parágrafo `introduction.tex:65-68`) e remover Table II, incorporando `hosted GLM-4.5V` e `YOLOv8n (confidence threshold 0.35)` em 2 linhas no parágrafo de §III-D.
- **Por quê:** Em artigos IEEE de 6 páginas, toda figura/tabela precisa trazer densidade informacional que a prosa não substitui. Cortar Fig. 1 + Table II recupera **~68 linhas (~0,62 página)** com perda informacional igual a zero.

---

### A11 — [importante] Defeitos conceituais na Figura 2 (`arquitetura.pdf`) e baixa qualidade visual da Figura 3 (`fig:ambiente`)

- **Onde:** `sections/methodology.tex:30-38` (`figures/arquitetura.pdf`) e `sections/methodology.tex:127-144` (`figures/drone_d455.jpg`, `figures/deteccao_yolo.png`).
- **Antes:**
  - Na `Fig. 2` (`root.pdf`, p. 4): a caixa vermelha `Safety guards` dentro de `Robotic capabilities` não possui **nenhuma seta** conectando-a a `Flight tools` ou `setpoints`; a seta entre `Tool-calling loop` e `Mission memory` é unidirecional (só escrita, sem leitura); `VLM service` só tem seta de saída (`next tool`), sem mostrar o envio do prompt/memória/resultados.
  - Na `Fig. 3` (`root.pdf`, p. 5): `drone_d455.jpg` mostra uma silhueta completamente preta e recortada sobre fundo cinza vazio; `deteccao_yolo.png` é ~90% chão branco vazio com uma pessoa cortada no canto superior direito cujo texto `person 0.81` fica ilegível no tamanho final.
- **Depois:**
  - Corrigir `figures/src/arquitetura.tex`: colocar `Safety guards` em série entre `Flight tools` e `setpoints` (ou interceptando `Flight tools` → `ROS 2 / MAVROS`), tornar `Tool-calling loop` $\leftrightarrow$ `Mission memory` e `Tool-calling loop` $\leftrightarrow$ `VLM service` bidirecionais, e ajustar o rótulo `sensors` para não cruzar a linha tracejada.
  - Para a `Fig. 3`: ou **remover** (economizando mais ~15 linhas de folga), ou **substituir** por um único recorte compacto de boa resolução mostrando o drone em cena real do simulador + *zoom* legível da detecção YOLO.
- **Por quê:** Na Fig. 2, uma guarda de segurança sem conexão visual contradiz a tese central de contenção arquitetural. Na Fig. 3, renders mal iluminados/ilegíveis reduzem a credibilidade visual do simulador perante revisores de robótica.

---

### A12 — [importante] Bibliografia em `ieeetr` desperdiça ~0,5 página, omite IDs de arXiv e tem nomes/siglas quebrados

- **Onde:** `root.tex:113` e `ref.bib` (especialmente `[4]`, `[6]`, `[7]`, `[28]`, `[30]` e os 19 `@misc` de arXiv).
- **Antes:**
  - `root.tex:113`: `\bibliographystyle{ieeetr}` produz 1,3 página inteira de referências (p. 7–8 de `root.pdf`): só `[4]` SayCan (45 autores), `[6]` PaLM-E (22 autores) e `[7]` RT-2 (55 autores) consomem **35 linhas**!
  - Todos os 19 preprints (`@misc`) imprimem apenas `"arXiv preprint, 202X."` **sem o número `arXiv:XXXX.XXXXX`** (porque `ieeetr.bst` ignora `eprint`).
  - `[28]` (`evidence2026fusion`, `ref.bib:227`) renderiza autores corrompidos: `M. R. M, A. I, D. K. B, J. M, H. R, and M. R`.
  - Siglas/nomes próprios saem em minúsculas (`"Do as i can"`, `"React:"`, `"Palm-e:"`, `"Chatgpt"`, `"Explorevlm:"`, `"Visa-enhanced"`, `"Warefly-VLA:"`, `"Multiuav-plat:"`, `"Wi-fi halow"`, `"Authguard-r:"`, `"isaac sim"`).
  - `[30]` (`blpr2026robust`, `ref.bib:362`) está com `year = {2027}` (verificar).
- **Depois:**
  - Trocar `\bibliographystyle{ieeetr}` por `\bibliographystyle{IEEEtran}` com entrada `@IEEEtranBSTCTL` ativando `CTLuse_forced_etal = "yes"`, `CTLmax_names_forced_etal = "3"`, `CTLnames_show_etal = "1"`, e abreviar nomes de conferências (`Proc. IEEE ICRA`, `Proc. IEEE/RSJ IROS`, `IEEE TPAMI`).
  - Incluir `arXiv:XXXX.XXXXX` em `howpublished` (ou via suporte nativo do `IEEEtran`), proteger siglas com `{...}` em `ref.bib` e corrigir a ordem nome/sobrenome de `evidence2026fusion`.
  - Quando disponível (ex.: `saycan` CoRL 2022, `react` ICLR 2023, `palme` ICML 2023, `rt2` CoRL 2023, `liang2023code` ICRA 2023, `vemprala2024chatgpt` IEEE Access 2024), atualizar os preprints para a publicação revisada por pares.
- **Por quê:** Recupera **~48–55 linhas (~0,45–0,5 página)** sem remover uma única das 41 referências, corrige citações hoje irrastreáveis (sem arXiv ID) e elimina erros tipográficos gritantes na última página.

---

### A13 — [menor] Micro-contradições e marcas residuais de rascunho

- **Onde:**
  1. `sections/introduction.tex:70-72` (rodapé sem URL: *"available in the project repository"*).
  2. `sections/methodology.tex:5-7` (*"the two names are used interchangeably in the remainder of this paper"* — `v2_vlm_agent` não volta a aparecer nas Seções IV–VI).
  3. `sections/methodology.tex:75` (*"Invalid requests are rejected with a diagnostic message"* imediatamente antes de §III-B explicar que setpoints fora do envelope são *clamped*, não rejeitados).
  4. `sections/results.tex:76-77` (*"Every action in this trace is a recorded event in the mission event log"* no presente, contrastando com `methodology.tex:259`: *"the raw mission event log of the pilot runs was not preserved"*).
- **Depois:**
  1. Remover *"available in the project repository"* (ou trocar por *"code will be released upon publication"*).
  2. Trocar `methodology.tex:4-7` por uma linha direta: *"MissionAgent is implemented as a ROS~2 node (\texttt{v2\_vlm\_agent})."*
  3. Em `methodology.tex:75`: *"Malformed calls and policy-violating requests (e.g., premature landing or disconnected autopilot) return a diagnostic error, whereas out-of-bounds setpoints are clamped (Section~\ref{subsec:safety})."*
  4. Em `results.tex:76-77`: *"Every action in this trace was recorded in the mission event log during the pilot evaluation."*
- **Por quê:** Pequenas fraturas de tempo verbal, nomes internos e promessas soltas sinalizam ao revisor que o manuscrito foi montado às pressas a partir de arquivos diferentes.

---

### A14 — [menor] Higiene LaTeX no template `ieeeconf`

- **Onde:** `root.tex:32-43`, `sections/methodology.tex:25, 111`, `sections/related_work.tex:149`, `sections/methodology.tex:57-60, 154-155, 209-213`.
- **Antes:**
  - `\usepackage{caption}` (`root.tex:39`) dispara `Package caption Warning: Unknown document class` e sobrescreve o estilo nativo de legenda de tabela do `ieeeconf` (deixando `TABLE I:` alinhado à esquerda em caixa mista).
  - Pacotes redundantes/não utilizados em `root.tex`: `times` (redundante com `mathptmx`), `fancyhdr`, `color`, `adjustbox`.
  - `Fig.` no início de frase (`methodology.tex:25, 111`): o manual IEEE pede `Figure` no início de frase e `Fig.` no meio.
  - `Table I` declarada ao final de §II-G flutua para o topo da **página 5** (dentro de §III-B/C), duas páginas após ser discutida.
  - `Underfull \hbox (badness 10000)` em linhas com `\texttt{detect_person_in_frame}` e `\texttt{goto_position}` (p. 4–6).
  - Ausência de `\usepackage[T1]{fontenc}` (acentos em `Júnior` e `Maletić` ficam compostos no PDF) e de balanceamento de colunas na última página (`\addtolength{\textheight}{...}` ou `flushend`).
- **Depois:** Remover `caption` (usar `subfig` com `caption=false` só se a Fig. 3 continuar), limpar pacotes não usados, trocar `Fig.` inicial por `Figure`, mover `\begin{table*}` da Table I para antes de §II-E para ancorá-la na p. 3, permitir quebra limpa nos nomes de tools (ex.: `\allowbreak` após `_` ou reordenar a frase) e balancear as duas colunas da página 6.
- **Por quê:** Garante conformidade estrita com `ieeeconf`, melhora legibilidade e evita que o revisor precise folhear duas páginas para achar a Table I.

---

## 3. Plano de Corte para 6 Páginas (Estimativa de Linhas)

- **Situação atual (`root.pdf`):** **8,0 páginas cheias** (página 8 com ~95% de ocupação).
- **Densidade `ieeeconf` (`10 pt`, 2 colunas):** ~55 linhas/coluna ≈ **110 linhas-coluna de corpo por página** (~130 linhas/página na bibliografia em 8 pt).
- **Meta de corte:** recuperar **~220 linhas-coluna equivalentes (~2,0 páginas)** para caber confortavelmente em **6,0 páginas** com colunas finais balanceadas e margem para pequenas adições de clareza (A1, A4, A7, A8).

| # | Ação concreta | Onde | Economia estimada (linhas-coluna equiv.) | Impacto no conteúdo |
|---|---|---|---:|---|
| 1 | **Remover Fig. 1 (`paradigmas.pdf`)** + parágrafo que a introduz | `introduction.tex:51-68` | **~52 linhas** | Zero: Fig. 2 já mostra o ciclo fechado com mais rigor técnico. |
| 2 | **Trocar `ieeetr` por `IEEEtran` com `et al.` (>3 autores)** + abreviações padrão IEEE (mantendo todas as 41 refs) | `root.tex:113` + `ref.bib` | **~48 linhas** *(líquido já descontando ~10 linhas dos arXiv IDs)* | Positivo: preserva 100% da *Related Work* e ainda corrige preprints sem ID. |
| 3 | **Enxugar Introdução** (fundir §§1–2; cortar repetições de lista paralela; condensar 5 contribuições em 3 contribuições precisas) | `introduction.tex:4-45, 70-95` | **~30 linhas** | Positivo: elimina *overclaiming* e destaca o achado 100% vs. 44% e guardas. |
| 4 | **Enxugar §III-F Limitations, §VI Conclusion e Abstract** (remover repetições de datas/campanha entre seções) | `methodology.tex:239-262`, `conclusion.tex:6-25`, `root.tex:68-95` | **~27 linhas** | Zero: mantém todas as limitações honestas sem eco. |
| 5 | **Fundir Results + Discussion** em `IV. Results and Discussion` eliminando repetição literal das 3 observações/ICs | `results.tex:53-65` + `discussion.tex:1-41` | **~24 linhas** | Positivo: leitura direta; preserva integralmente 100% vs. 44% e o *worked example*. |
| 6 | **Enxugar prosa da *Related Work*** (detalhes secundários de datasets/benchmarks em §II-C/D/F e legenda da Table I de 7 para 4 linhas) | `related_work.tex:70-129, 150-157` | **~22 linhas** | Zero: mantém todas as 16 linhas da Table I e todo o posicionamento de II-G. |
| 7 | **Agrupar lista de 14 tools em 4 categorias compactas** + remover frase-roteiro de abertura da Seção III | `methodology.tex:4-7, 40-65` | **~20 linhas** | Zero: todos os nomes e papéis das tools continuam explícitos. |
| 8 | **Remover detalhes do cenário de deslizamento, LiDAR/range não usados e regra GT de 15 m da Metodologia** (resumir em 2 frases apontando para a Conclusão) | `methodology.tex:107-125, 233-237` | **~19 linhas** | Positivo: elimina confusão entre piloto e campanha `c01`. |
| 9 | **Remover Table II (`tab:params`)** e incorporar `GLM-4.5V` + `YOLOv8n (0.35)` em 2 linhas na prosa de §III-D | `methodology.tex:175-199` | **~16 linhas** | Zero: 7 de 9 linhas já estavam duplicadas no texto. |
| 10 | **Mesclar Table III e Table IV** em uma única tabela compacta (corrigindo estouro de margem) | `results.tex:16-51` | **~14 linhas** | Positivo: corrige `Overfull \hbox` de 53,7 pt e 6,6 pt. |
| 11 | *(Opcional / reserva)* **Remover Fig. 3 (`fig:ambiente`)** caso não seja refeita em alta legibilidade | `methodology.tex:127-144` | **0 a +15 linhas** | Neutro/positivo se substituída por texto; preferível refazer em 1 painel compacto se sobrar espaço. |
| | **Total bruto recuperado (itens 1–10)** | | **~272 linhas (~2,45 págs.)** | |
| | **Adições necessárias de rigor (A1, A4, A7, A8)** | | **−15 a −20 linhas** | |
| | **Saldo líquido estimado** | | **~252–257 linhas (~2,3 págs.)** | **Fecha em ~5,7–6,0 páginas balanceadas** (com margem de ~0,25 pág. para manter Fig. 3 refeita). |

---

## 4. Três Perguntas que um Revisor 2 Faria e o Texto Hoje Não Responde

1. **Como cinco das nove missões do MissionAgent terminaram com sucesso auto-reportado (`complete_task`) sem nenhuma detecção registrada se §III-B afirma que `land` recusa pousar antes da confirmação do alvo?**
   O texto não esclarece se o agente encerrou no ar sem pousar, se invocou `land(force=true)`, ou se `complete_task` simplesmente não passa pela mesma guarda de estado que `land`. Da mesma forma, no *worked example* (`results.tex:72-75`), não fica claro por que a detecção de `scan_for_people` não havia atualizado o estado de missão antes da primeira tentativa de pouso nem qual evento executou *"After the state update"*.
2. **A confirmação por VLM foi efetivamente executada nas detecções do piloto e o que exatamente define uma detecção contabilizada nos 4/9?**
   Em §III-D a condição é chamada de *hybrid perception* com confirmação *opcional* por VLM; no *worked example* aparece `backend yolo+vlm`; mas em §III-E *"a recorded detection indicates that the detection tool fired on a camera frame with confidence above the threshold"* (descrição de YOLO puro). O texto não responde se o critério 4/9 exigiu confirmação do VLM ou apenas limiar do YOLOv8n (0,35), nem quantas vezes a confirmação por VLM rejeitou ou aceitou candidatos nessas 9 missões.
3. **A comparação de eficiência e sucesso contra a baseline *fixed-sweep* é metodologicamente pareada?**
   O texto descreve a baseline como `takeoff--scan--land` (3 etapas), mas a Table IV reporta `2 (const.)` ações; não especifica altitude, passo de yaw, número de varreduras ou limiar de detecção da baseline em relação aos parâmetros escolhidos pelo MissionAgent em `scan_for_people`; e não explica por que 2 de 5 execuções da baseline sofreram queda de conexão do autopiloto entre missões consecutivas enquanto 0 de 9 do MissionAgent sofreram esse problema.

---

## Resumo Final (10 linhas)

1. O manuscrito (8 páginas no PDF compilado) já tem núcleo publicável — achado 100% vs. 44% e *Related Work* com 16 sistemas na Table I —, mas exibe costuras de rascunho entre o texto de dezembro e o piloto de outubro.
2. Cinco achados são bloqueantes: promessa de ablação c01 no fim de II-G ausente em III-D/IV (A1); contribuições da Introdução omitindo achados reais e contradizendo §III-F em longa duração/adaptação (A2); fronteira borrada entre piloto e sistema estendido na Metodologia (A3); furo lógico entre guarda de `land` e os 5/9 sucessos sem detecção (A4); e estouro de margem de 53,7 pt na Table III (A5).
3. O título deve mudar de *Search-and-Rescue* para *Person-Search Missions* (ou *Search Missions*) para eliminar a contradição direta com o disclaimer de §III-F (A6).
4. É necessário fechar a especificação da baseline *fixed-sweep* (resolver "3 etapas vs. 2 ações") e esclarecer se os 4/9 positivos do piloto exigiram confirmação por VLM ou apenas limiar do YOLOv8n (A7–A8).
5. A Figura 2 precisa ligar visualmente `Safety guards` ao fluxo de setpoints e tornar bidirecionais as setas de memória e VLM; a Figura 3 atual tem baixa legibilidade e deve ser refeita em recorte limpo ou removida (A11).
6. Trocar `ieeetr` por `IEEEtran` com `et al.` (>3 autores) recupera ~48 linhas sem cortar nenhuma das 41 referências, corrige os 19 preprints hoje sem ID de arXiv e conserta os autores corrompidos de `[28]` (A12).
7. Remover a Fig. 1 (~52 linhas) e a Table II (~16 linhas), mesclar Tables III–IV (~14 linhas) e fundir Results + Discussion (~24 linhas) elimina redundância pura sem perder nenhum dado do piloto.
8. Junto com o enxugamento de Introdução (~30), Metodologia/tools/cenário não avaliado (~39), limitações/conclusão/abstract (~27) e prosa da *Related Work* (~22), o plano recupera ~252 linhas líquidas (~2,3 páginas).
9. Isso traz o artigo de 8,0 para ~5,8–6,0 páginas no formato `ieeeconf` com colunas finais balanceadas, preservando integralmente o achado 100% vs. 44% e a Table I com 16 sistemas.
10. Corrigidos A1–A14 e respondidas as 3 perguntas de Revisor 2 no texto, o manuscrito deixa o estágio de rascunho e atinge rigor compatível com conferência IEEE de robótica.
