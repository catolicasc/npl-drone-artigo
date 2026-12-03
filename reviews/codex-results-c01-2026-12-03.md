# Parecer de Results e Discussion da c01 — 2026-12-03

## 1. Resumo executivo

Pré-check de manuscrito para ICRA/IROS/ICUAS, em contingência ao Antigravity, por Codex gpt-6.2-sol (high). Revisão de `npl-drone-artigo@e2994d3` e `npl-drone-tracking@8825e34`. Das 22 afirmações auditadas, 10 são consistentes, 7 estão desatualizadas, 4 não estão comprovadas e 1 capacidade está ausente. As médias, os IC de Wilson, os IC bootstrap de visão, os percentis e as contagens da campanha reproduzem. Os bloqueios são a interpretação de sucesso como localização, a análise inferencial que ignora os blocos por seed e a garantia de que todas as confirmações podem ser re-pontuadas pela mesma projeção. A contribuição defensável é a execução em malha fechada, com comparação descritiva de custos e diagnóstico da saturação do critério. A c01 mantém seu protocolo original, e a re-pontuação #46 é o trabalho futuro imediato.

## 2. Matriz de evidências

`resumo.csv`, `vlm.csv` e `runs.csv` estão em `npl-drone-artigo/results/c01_deslizamento/`. As referências a `protocolo.md`, `diario.md`, `manifest.json`, `ground_truth.json` e `pose.csv` apontam para `npl-drone-tracking/runs/c01_deslizamento/`. `agregar_runs.py` está em `.zcode/skills/analise-resultados/scripts/`. `ros_tools.py`, `vlm_client.py` e `run_manifest.py` estão em `npl-drone-tracking/ros2_ws/src/v2_vlm_drone/v2_vlm_drone/`.

| # | Afirmação (artigo) | Evidência | Status | Ação |
|---|---|---|---|---|
| 1 | 48 válidas, 4 condições, 12 seeds por condição, seeds 1–12 (`root.tex:83–87`, `introduction.tex:78–83,95–97`, `related_work.tex:181`, `methodology.tex:171–174,210,253`, `results.tex:4–6,19–20,42,79,87–89,133–135`, `discussion.tex:9–10,23–24,66–67`, `conclusion.tex:4–8,17–18`) | `resumo.csv:2,9,16,23` → `n=12`; `runs.csv:2–51` → 50 registros, 48 `valida=True`, um por par (seed, condição) | consistente | manter |
| 2 | Duas VLM-only, seeds 3 e 6, excluídas por HTTP 503, com repetições válidas; seed 3 recuperada por retentativa; sem fallback (`results.tex:6–13`, `discussion.tex:59–62`, `methodology.tex:199–200`) | `runs.csv:12,23` → `valida=False, termino=erro`; `:50–51` → `valida=True, sucesso=True`; todas → `vlm_backend_trocado=False`; `diario.md:9–12`; `run_049_3/manifest.json:141–163` | consistente | manter com a qualificação do achado 5 |
| 3 | TTD, passos, tempo de missão e caminho nas quatro linhas da tabela e nas repetições em prosa (`results.tex:32–35,94–116`, `root.tex:92–93`, `discussion.tex:16,47–54`, `conclusion.tex:9–11`) | `resumo.csv` → `media`, na ordem TTD/passos/tempo/caminho: Hybrid `:2,4–6`; VLM-only `:16,18–20`; YOLO-only `:23,25–27`; Fixed sweep `:9,11–13`. Todas as médias conferem com o arredondamento do texto. `distancia_m` soma deslocamentos 3D (`run_manifest.py:97–101`). | consistente | manter |
| 4 | As tabelas reportam desvio-padrão **amostral** (`results.tex:14,23,32–35,43,54–57,112`, `methodology.tex:246`) | `resumo.csv` → `dp` nas mesmas células da linha 3; `vlm.csv:2–3,6–7,9–10,13–14` → `dp`; `agregar_runs.py:256–259` usa `statistics.pstdev` (divisor N). | desatualizada | corrigir (achado 3) |
| 5 | SR 12/12, 100%, IC Wilson de 95% [76, 100], Fisher `p=1.00` (`results.tex:20,32–35,79–89`, `methodology.tex:230–231,246–248`) | `resumo.csv:2,9,16,23` → `sucessos=12, sr=1.0000, sr_ic_lo=0.7575, sr_ic_hi=1.0000`; `runs.csv:2–51` → `sucesso` nas 48 válidas; `agregar_runs.py:187–194,231–245` reproduz o IC e Fisher. | consistente | manter valor e explicitar escopo da análise (achado 2) |
| 6 | Nenhum FP registrado (`results.tex:89–90`, `discussion.tex:18`) | `resumo.csv:8,15,22,29` → `falsos_positivos/media=0`; `runs.csv:2–51` → `falsos_positivos=0` nas válidas. Os manifests também têm `nao_verificaveis=0` nas 48 válidas. | consistente | manter como contagem do scorer |
| 7 | O Abstract usa distância a uma pessoa e o Discussion afirma que confirmação de pedestre entra como unverificável (`root.tex:87–90`, `discussion.tex:12–23`) | `protocolo.md:18–19,65–72`; `run_manifest.py:104–108,389–412`; `run_002_1/manifest.json:156–182` e `run_049_3/manifest.json:180–206`. Mede-se distância horizontal do drone à vítima mais próxima. No cenário com pedestres, `nao_verificavel` é a classe de confirmações distantes de todas as vítimas. | desatualizada | corrigir (achado 1) |
| 8 | Vítima mais próxima a 6,5–12,3 m de decolagem; raio de voo e de pontuação de 15 m; dez pedestres e quatro vítimas (`root.tex:89–90`, `discussion.tex:12–19,42–44`, `methodology.tex:116–122,209,218–226`) | `protocolo.md:18–19,43–45,53,65–72`; `ground_truth.json` das 12 seeds → mínimo horizontal de `victims[].x/y` a `drone_spawn[0:2]` por seed, extremos em `run_033_9` e `run_037_10`; `run_001_1/ground_truth.json:89–108` → contagens e origem. Dados de geometria ficam fora dos três CSVs. | consistente | manter com fonte |
| 9 | Todas as vítimas estão dentro dos 15 m de voo (`methodology.tex:119–122`) | `run_005_2/ground_truth.json:20–30,104–108` → `victim_1` a 16,00 m na seed 2. O mínimo por seed continua dentro do raio. | desatualizada | corrigir (achado 1) |
| 10 | Abertura da Discussion generaliza que missões com agente demoram mais e atribui a diferença à confirmação mediada pelo VLM (`discussion.tex:4–7,47–57`, `introduction.tex:81–83`) | `resumo.csv:5,12,19,26` → `t_missao_s/media`; YOLO-only e Fixed sweep arredondam para 21,9 s. `runs.csv:2–51` → `t_missao_s,distancia_m` medem a missão inteira. `methodology.tex:150,165–168` e `baseline_varredura.py:195–242` descrevem regimes de voo/busca diferentes. | não comprovada | relatar diferenças descritivas (achado 4) |
| 11 | Fisher e Mann–Whitney/Cliff são suficiente para o desenho e `p=0.977` caracteriza as séries constantes de passos (`methodology.tex:246–248`, `results.tex:14–16,87–116`) | `protocolo.md:55–63,83–87` prevê blocos por seed, Fisher vs Hybrid com Holm e Mann–Whitney para TTD/passos/chamadas. `runs.csv:2–51` → `seed` e `passos`; `agregar_runs.py:205–228` usa variância sem ajuste de empates e aproximação normal com continuidade, inclusive para duas séries constantes. Os números publicados são reproduzíveis por essa implementação. | desatualizada | corrigir (achado 2) |
| 12 | Agente usa cinco tools em todas as 36 missões (`root.tex:93–94`, `results.tex:108–112`, `discussion.tex:54–56`) | `resumo.csv:4,18,25` → `passos/media=5, dp=0`; `runs.csv:2–51` → `passos` por condição válida; `run_002_1/manifest.json:94–101`, `run_049_3/manifest.json:94–101` e demais manifests do agente → `tools.contagem` confirma uma chamada de cada uma das mesmas cinco tools. Os 36 status.log no checkout original confirmam também a ordem. | consistente | manter sem igualar passos de agente a pontos do baseline |
| 13 | Contagens de VLM por missão, 1,0 chamada de visão a menos no Hybrid, e IC bootstrap de visão ([1,6; 2,8] e [2,4; 4,0]) (`results.tex:54–57,118–123`, `discussion.tex:31–36`, `root.tex:91–92`, `conclusion.tex:9–10`) | `vlm.csv:2–4,6–7,9–11,13–15` → `media,ic_lo,ic_hi`; `runs.csv:2–51` → `vlm_chamadas,vlm_chamadas_visao`. Texto principal de Results usa IC de **visão** (`:3,10`); IC para **total** são `:2,9`. O DP é o do achado 3. | consistente | nomear o estimando em cada ocorrência |
| 14 | p50/p95 de 2,2/8,6; 2,7/6,4; 1,6/5,3 s e 86/99/60 chamadas para Hybrid/VLM-only/YOLO-only (`results.tex:44–57,124–128`) | `runs.csv:2–51` → soma `vlm_chamadas` entre válidas; manifests → `vlm.latencias_ms`; `agregar_runs.py:262–266,287–292` → percentis interpolados das tentativas HTTP. `vlm.csv:5,12,16` → `latencia_media_ms` é média de médias por run, uma estatística diferente. | consistente | nomear os segundos de relógio de parede e as tentativas HTTP |
| 15 | H1 “holds” e sobreposição dos IC embasa a leitura das diferenças; “What discriminates” apoia distinção de custos/semântica (`discussion.tex:31–45`, `results.tex:118–123`, `root.tex:90–92`, `conclusion.tex:9–10`) | `protocolo.md:31–33,83–85`; `resumo.csv:2,16` → SR igual sob a regra; `vlm.csv:2–3,9–10` → estimativas e IC marginais, sem IC do contraste nem teste de não inferioridade; os manifests identificam o caminho de confirmação, sem identidade do alvo. | não comprovada | restringir leitura à direção observada e ao funcionamento dos modos (achados 1–2) |
| 16 | Todos os registros contêm simultaneamente bbox YOLO e resposta do VLM (`discussion.tex:23–29`) | `run_049_3/manifest.json:190–206` → referência da confirmação `vlm`; 48 JSONs/PNGs localizados na máquina da campanha via `deteccao.evidencias`. VLM-only tem resposta sem bbox; YOLO-only e Fixed sweep têm bbox sem resposta VLM; Hybrid tem os dois. | desatualizada | corrigir (achado 6) |
| 17 | Associação espacial entre o veredito VLM e uma instância/caixa (`discussion.tex:24–29,39–44`, `root.tex:94–96`, `conclusion.tex:17–20`) | `ros_tools.py:539–561,619–664` → `found`, confiança e descrição no quadro inteiro. No Hybrid, o YOLO habilita a consulta do quadro. O veredito não aponta para `yolo.best` nem para outra instância. No VLM-only, o schema também não retorna localização. | ausente | qualificar a promessa de re-pontuação (achado 6) |
| 18 | Table II, configuração de campanha (`methodology.tex:199–210`) | `protocolo.md:13,20,23,41–48`; `run_049_3/manifest.json:12–65` → Gemini 2.5 Flash, GPT-5 mini, YOLOv8n/0,5, orçamento, relógio e limites; `config/sim.yaml:14–24,96–108` → física 250 Hz, render 30 Hz, RGB 960×540/15 Hz, inclinação 25°; PX4 1.14.4, SITL lockstep, CPU e Isaac Sim 6.2 headless constam no protocolo. Parâmetros de amostragem não constam por missão, embora o código passe temperatura nominal (`vlm_client.py:359–376`, `ros_tools.py:736`). | consistente | manter; especificar que a linha de orçamento se refere ao agente |
| 19 | A instrução é dada da mesma forma nas quatro condições, cada seed tem um único boot, e todos os tempos são segundos simulados (`methodology.tex:147–152,165–181`, `results.tex:13–14`) | `protocolo.md:20–22,41,55–63`; `runs.csv:12,23,50–51` → `gt_session_id` mudou nas repetições, `relogio=sim`; `run_001_1/manifest.json:61,82–89` registra a tarefa e as tools do script; `results.tex:126–128` explicita latência de parede. | desatualizada | corrigir relógio e exceção, distinguir instrução de objetivo (achado 5) |
| 20 | A contribuição de comparação e a Table I demonstram execução em malha fechada. O posicionamento também anuncia qualidade perceptual, GPU e interceptação de ações inseguras como medições da c01 (`introduction.tex:65–83,88–97`, `related_work.tex:131–157,181`, `methodology.tex:264–269`) | `runs.csv:2–51` → N, conclusão e resultados; `results.tex:87–92,108–111`; `protocolo.md:74–81` → GPU/VRAM e distância a obstáculo não coletadas; Results não apresenta a contagem de ações interceptadas. A Table I define CL como execução e Evaluation como N. | não comprovada | manter escopo arquitetural da Table I e reescrever o posicionamento da avaliação (achado 7) |
| 21 | Deslocamento horizontal perto da origem deduzido dos comprimentos médios; alegação de sucesso atribuída “more” ao critério que à percepção (`discussion.tex:11–17`) | `resumo.csv:6,13,20,27` → `distancia_m/media`; `run_manifest.py:97–101` → comprimento 3D; os JSONs locais de evidência (`pose.x/y`) confirmam diretamente as 48 poses perto da origem. A pontuação não identifica o que havia no quadro nem a contribuição isolada da percepção para o resultado. | não comprovada | substituir a inferência por observação direta e delimitar a regra (achados 1 e 4) |
| 22 | YOLO puro e script aceitam escore acima de 0,5; LiDAR é publicado na avaliação (`results.tex:130–135`, `methodology.tex:106–109,202,221–223,267–269`) | `protocolo.md:23,43,65–68,80–81` → `>= 0,5`, LiDAR desligado na c01; `config/sim.yaml:134–145` → `lidar.enabled: false`. Respostas dos 24 quadros Hybrid/VLM-only descrevem pessoa deitada. A correção dessa descrição frente à identidade real permanece indeterminada. | desatualizada | corrigir (achados 1 e 5) |

## 3. Achados e correções

### 1. Bloqueante — a classe do scorer não estabelece a identidade da pessoa

**Onde** `root.tex:87–90`; `methodology.tex:119–122,218–226,261–264`; `results.tex:87–92,130–136`; `discussion.tex:9–23,35–45,59–60`; `conclusion.tex:7–9`.

**Antes** “within 15 m of a person”; “the victims are placed inside it”; “a confirmation of a pedestrian […] is counted as unverifiable”; “after a correct confirmation”.

**Depois** No Abstract/Results, “All 48 valid missions met the completion criterion. That criterion accepts a confirmation if the drone is within 15 m horizontally of a mapped victim at the confirmation frame and the mission completes within budget.” Na Discussion, “Every seed placed at least one victim within the scoring radius of takeoff. A confirmation near takeoff could therefore receive credit regardless of which person triggered it. The scorer labels a confirmation outside every victim's radius as unverifiable in a scene with pedestrians. The observed zero false positives and zero unverifiable confirmations refer to these scoring labels.” Usar “after a confirmation scored as true” nos dois relatos de 503. Em Methodology, “At least one victim lies within 15 m of takeoff in every seed.” Para os modos YOLO, usar “confidence at or above 0.5”.

**Por quê** Os 48 registros válidos têm uma confirmação por missão rotulada `verdadeira`. O código classifica pela pose do drone e pela vítima mapeada mais próxima antes de considerar pedestres. Neste cenário, com pedestres em todas as runs, a ramificação que incrementa `falsos_positivos` fica inacessível. Os arquivos de GT guardam posições iniciais de pedestres, sem posições no instante de cada confirmação. Um pedestre confirmado dentro do raio recebe crédito pelo proxy. O extremo de 16,00 m na seed 2 também refuta a descrição de que todas as vítimas nasceram dentro de 15 m. H2 e H3 ficam sem evidência sobre qualidade perceptual. A SR observada é legítima como medida protocolar de conclusão.

### 2. Bloqueante — inferência ignora o pareamento e transforma empates em um teste espúrio

**Onde** `methodology.tex:171–174,246–248`; `results.tex:14–16,87–116,118–123`; `discussion.tex:31–56`; `root.tex:90–94`; `conclusion.tex:9–11`.

**Antes** “No difference is detectable at N=12”; “steps do not differ between agent conditions (p=0.977, δ=0.00)”; “H1 […] holds”; “the intervals overlap”; “Mann–Whitney U […] for the other metrics”.

**Depois** “The four conditions were compared descriptively across 12 matched seeds. Every agent run used five tool calls. Hybrid used fewer VLM attempts on average than VLM-only. The observed success rates and call counts do not establish H1.” Se os testes planejados forem mantidos, declarar quais foram executados, informar que são não pareados e exploratórios, e documentar a família e correção de cada comparação. Para sustentar inferência com as runs existentes, usar contrastes por seed com efeito e IC da diferença, registrar essa análise como pós-hoc e esclarecer que VLM-only teve duas repetições em novas sessões. Tratar a SR constante descritivamente, com IC de Wilson por condição. Explicitar a comparação planejada de chamadas VLM ou seu desvio.

**Por quê** O bloco é a seed, com mesmos `cena_hash` e layout por seed nas condições. Os testes reproduzidos são de grupos independentes. O protocolo prevê Holm para Fisher vs Hybrid e Mann–Whitney para TTD, passos e chamadas. A versão do artigo estende os testes a tempo/caminho, declara os valores não corrigidos e omite o teste planejado de chamadas. Fisher dá 1,00 mesmo após Holm, por ausência de falhas. O agregador usa postos médios, mas não corrige a variância por empates (`agregar_runs.py:205–228`). Em duas séries constantes a distribuição por permutação é degenerada; “0,977” é o artefato da aproximação com continuidade. Em agente vs baseline, chamadas de tool e pontos de varredura são contagens de operações distintas, com valor principalmente descritivo. Sobreposição entre IC marginais não testa a diferença, e a igualdade pontual das SR não demonstra não inferioridade à margem de 10 p.p. A ressalva de que 0,030 não passa Bonferroni para três comparações é correta. O manuscrito ainda precisa definir a família inferencial e distinguir resultados descritivos.

### 3. Importante — os DP copiados são populacionais, e os IC precisam de unidade de análise

**Onde** `results.tex:14,23,32–35,43,54–57,112,121–123`; `methodology.tex:246–248`.

**Antes** “Dispersion is the sample standard deviation”; “Means are reported with the sample standard deviation.”

**Depois** Se preservar as tabelas atuais, “Values are means with standard deviations computed across the observed missions using divisor N.” Se a opção editorial for DP amostral, recalcular todas as células `dp` a partir de `runs.csv` com divisor `N−1`. Explicitar os IC bootstrap percentis de médias por missão e que as tabelas mostram DP, enquanto o IC Wilson é para SR. Ao inferir diferenças entre condições, usar IC do contraste por seed.

**Por quê** `results.tex:32–35` → `resumo.csv:2,4–6,9,11–13,16,18–20,23,25–27/dp`; `results.tex:54–57` → `vlm.csv:2–3,6–7,9–10,13–14/dp`; `results.tex:112` → `resumo.csv:11/dp`. Por exemplo, TTD Hybrid tem `dp=5.8775` (5,9 publicado), enquanto o DP amostral de `runs.csv:3,9,11,15,18,25,28,30,34,41,42,46/ttd_s` é 6,1388 (6,1). Passos do baseline têm `dp=3.0231` (3,0 publicado), contra 3,1575 amostral (3,2). Os IC de visão reproduzem com o bootstrap de 2.000 reamostragens por condição (`agregar_runs.py:197–202,256–259`). Abstract e Conclusion citam chamadas totais e podem rotular os IC do total (`vlm.csv:2,9`) ou omitir a menção à sobreposição.

### 4. Importante — tempo e caminho são resultados de missão, sem estimativa isolada do custo de raciocínio

**Onde** `results.tex:101–128`; `discussion.tex:4–7,16–17,47–57`; `introduction.tex:81–83`; `root.tex:90–94`; `conclusion.tex:9–11`.

**Antes** “agent missions take longer than scripted ones”; “Reasoning costs time”; “the execution-time overhead of VLM-mediated confirmation”; “The mean paths […] are short relative to the 15 m radius”.

**Depois** “Hybrid had the largest mean mission time (29.0 simulation s). The three agent conditions had longer mean 3-D paths than the fixed sweep, which used a different takeoff and scan profile. These are whole-mission observations. The confirmation-frame poses placed the drone within 0.17 m horizontally of takeoff in all valid missions.” Na legenda da tabela de VLM, “Attempt latency (wall-clock s), pooled across missions.” Relatar separadamente as médias de tempo de missão e de chamadas por missão.

**Por quê** `discussion.tex:53–54` → `resumo.csv:6,13/media` e `runs.csv:2–51/distancia_m` dão 7,1 m, 4,2 m e `p=0.0003` especificamente para Hybrid vs Fixed sweep. VLM-only/YOLO-only têm 7,0/6,9 m; em tempo, YOLO-only e baseline arredondam ambos para 21,9 s. O desenho compara estratégias completas, incluindo altitude de decolagem, giro, sequência de busca e tempo de parada. Caminho 3D inclui deslocamento vertical, e compará-lo com o raio horizontal não valida a localização. A checagem de `pose.x/y` nos 48 JSONs locais de confirmação confirma diretamente a proximidade horizontal (máximo 0,16682 m em `run_016_4`). O cliente mede cada tentativa HTTP, inclusive falhas, e o backoff fica fora da tentativa (`vlm_client.py:164–169,196–226,438–454`). A duração da missão tem outra base temporal. Em Methodology (:232–238), explicitar também o início e o fim registrados. Por exemplo, run_049_3 usa 64,200 − 31,944 = 32,256 s, arredondado para 32,26 em runs.csv:50/t_missao_s. O evento da tool complete_task é anterior (64,168 s), como mostra o status.log do checkout original.

### 5. Importante — delimitar as condições e a infraestrutura na Methodology e Table II

**Onde** `methodology.tex:100–109,147–181,199–210,250–269`; `results.tex:4–16`; `discussion.tex:59–71`.

**Antes** “In every mission the operator issues the same natural-language instruction”; “Each seed has one simulator boot”; “All times are simulation seconds”; “A 32-channel […] LiDAR sensor and a downward range finder are also published”; “no […] dynamic obstacles”.

**Depois** “Agent conditions received the same instruction. The fixed sweep implemented the same search objective with a predefined scan. The original runs shared one boot per seed. Both replacements used their original seeds in new simulator sessions after a client retry update. TTD runs from the recorder’s started event to the first eligible confirmation frame. Mission duration runs from started to the terminal event. Both use simulation seconds from /clock. VLM attempt latency uses wall-clock seconds.” Em Table II, rotular “Agent budget” ou incluir os 24 pontos do baseline. Em Simulation, “The range finder was enabled. LiDAR was disabled for this campaign.” Na validade externa, informar que não havia cenário de evasão de obstáculos dinâmicos e que havia pedestres animados. Documentar os limites de amostragem a partir do que está configurado em código e registrado por run.

**Por quê** `methodology.tex:173` → `runs.csv:12,23,50–51/gt_session_id` mostra sessões novas para duas runs. `diario.md:9–12` identifica a troca antes das reexecuções. O layout coincide pelo `cena_hash`; o estado dos pedestres em movimento não é emparelhado quadro a quadro. O baseline registra a mesma tarefa textual como metadado, mas executa script com grade fixa. `results.tex:13` → `runs.csv:2–51/relogio=sim` vale para métricas da missão; percentis vêm dos manifests, e `vlm.csv:5,12,16/unidade=ms` traz a média de latência de parede. A taxa “about 0.6 of real time” confere para a média das 48 runs (`config.sim_rate`, 0,6046, entre 0,488 e 0,657), sem justificar converter durações individuais por um fator fixo. `methodology.tex:106–109` contradiz `:267–268` e `config/sim.yaml:138–141`. Os parâmetros nominais de temperatura constam do código, enquanto a configuração efetiva de amostragem não está registrada por missão.

### 6. Bloqueante — a re-pontuação precisa associar a confirmação à pessoa referida

**Onde** `discussion.tex:23–29,39–45`; `root.tex:94–96`; `conclusion.tex:17–22`; `related_work.tex:134–137`.

**Antes** “Each confirmation stores […] the YOLO bounding box […] the VLM answer”; “This rescoring does not require repeating the campaign”; “which separates correct confirmations from confirmations made far from any victim”.

**Depois** “We will attempt offline rescoring using the recorded frames and drone poses. We will project YOLO boxes where the detected instance is the confirmed target. VLM-only confirmations require offline localization in the retained images. For Hybrid, we will verify which person the frame-level VLM verdict refers to before projecting a box. Ambiguous confirmations will be reported separately.” No Abstract/Conclusion, encurtar para “The next step is offline target localization and rescoring on the retained imagery.” Em Related Work, descrever a cascata como YOLO seguido de veredito VLM ao nível do quadro.

**Por quê** Localizei os 48 pares JSON/PNG no checkout original da campanha, seguindo os caminhos nos manifests. O worktree de revisão contém os manifests e o GT. Dos 48 JSONs, 36 têm YOLO e 24 têm resposta VLM. Em `run_002_1`, `search_20261203_092715/target_step_007.json` contém duas caixas e uma descrição que não seleciona nenhuma delas. Em `run_049_3`, `search_20261203_105115/target_step_006.json` contém apenas o veredito e a descrição. O item #46 explicita a lacuna em VLM-only. Retenção das imagens viabiliza tentar a re-pontuação offline sem repetir a campanha. Sua cobertura e validade dependem da identificação do alvo em cada quadro e da associação de pose, intrínsecos e terreno. Projetar o pé de `yolo.best` no Hybrid pode localizar a pessoa errada.

### 7. Importante — alinhar a contribuição alegada à avaliação que o leitor encontra

**Onde** `introduction.tex:65–83,88–97`; `related_work.tex:131–157,181` (Table I); `methodology.tex:253–269`; `root.tex:78–96`; `conclusion.tex:4–22`.

**Antes** “compares […] perception […] why and what does”; “What is missing […] false positives, latency and GPU load, together with a count of the unsafe actions […]”; “adapts to new observations”.

**Depois** “We report a 48-mission closed-loop execution study across three perception modes and a scripted baseline. The study quantifies mission and VLM costs and identifies where the distance-based endpoint saturates.” Em Table I, conservar CL como “closed-loop execution” e Evaluation como “48 simulated missions”. No posicionamento, especificar o que foi medido e tratar GPU e avaliação do desempenho dos guardas como trabalho futuro. Manter capacidade arquitetural de adaptar ações e a ressalva explícita de que replanejamento não foi exercitado.

**Por quê** Sensor → tool → resultado → agente basta para justificar CL na definição da Table I. Todas as missões com agente usaram o mesmo conjunto de cinco chamadas, e o protocolo não perturbou a missão para avaliar replanejamento. A tarefa de busca de pessoas justifica a marca na coluna Person. Desempenho de localização, métricas de GPU, segurança comparativa e duração longa carecem de evidência nesta campanha. A distância ao spawn e a regra de pontuação precisam aparecer junto da contribuição experimental, não só no parágrafo de limitações.

### 8. Menor — apresentação com termos e eixos da análise final

**Onde** `root.tex:90–92`; `introduction.tex:82–83`; `results.tex:62–83,94–99,118–125`; `discussion.tex:4–9,31,47`.

**Antes** `estilo-ia` — “Cost differed in direction, not conclusively”; “why and what does”; “The conditions differ most”; a Fig. de passos chama o eixo de “Agent steps” inclusive para a varredura.

**Depois** Abrir a Discussion pela observação de saturação e seu efeito na pergunta experimental. Usar os mesmos nomes de condição na figura e nas tabelas, rotular o painel de passos como “Agent tool calls / fixed-sweep points” e identificar os boxplots na legenda. No Abstract, apresentar as médias diretamente e escrever “simulation seconds” na primeira ocorrência de tempo de missão.

**Por quê** A figura de SR replica os quatro valores idênticos da tabela. TTD e passos agregam informação de distribuição se a legenda explicar o gráfico. Os PDFs versionados mostram rótulos internos e “Agent steps” (`agregar_runs.py:409–425`), que não descreve a unidade do baseline. A hierarquia de custos precisa de métricas de unidade e escala explícitas.

### Rastreio dos testes publicados

Reproduzi os valores abaixo com `agregar_runs.py:205–252` sobre os campos de `runs.csv:2–51`, retendo somente linhas com `valida=True` e agrupando por `condicao`. Pares e métricas são os do texto. Os CSVs não têm células de p/δ. Esta tabela verifica reprodução numérica do procedimento publicado, sem endossar a inferência.

| Artigo | Campo de `runs.csv` | Pares na ordem do texto | p / δ publicados |
|---|---|---|---|
| `results.tex:87–89` | `sucesso` | Qualquer par | 1,00 / — |
| `results.tex:94–99` | `ttd_s` | H–Y, H–F, H–V | 0,089/+0,42; 0,371/+0,22; 0,371/+0,22 |
| `results.tex:101–107`, `discussion.tex:47–52`, `root.tex:92–93`, `conclusion.tex:10–11` | `t_missao_s` | H–Y, H–F, H–V | 0,030/+0,53; 0,053/+0,47; 0,488/+0,17 |
| `results.tex:108–113` | `passos` | Agente–agente, H–F | 0,977/0,00 (artefato); 0,089/+0,42 |
| `results.tex:113–116`, `discussion.tex:53–54` | `distancia_m` | H–F, V–F, Y–F | 0,0003/+0,88; 0,0004/+0,86; 0,0004/+0,86 |

H = Hybrid, Y = YOLO-only, F = Fixed sweep, V = VLM-only. A mediana e o p95 de latência, na ordem H/V/Y, reproduzem em milissegundos como 2223,0/8550,25; 2669,7/6422,46; 1579,7/5330,515, em 86/99/60 tentativas. O p95 de 8,6 s do Hybrid confere com os manifests. A faixa 5,3–6,4 s no brief da issue deixa esse grupo de fora. Ler os IC/bootstrap usando a unidade missão e os percentis usando a unidade tentativa.

## 4. Escopo das lacunas e rubrica IEEE

| Demonstrado | Requer evidência adicional |
|---|---|
| 48 missões válidas, conclusão sob a regra registrada, carga de chamadas, latência de parede e métricas de missão | Identidade/localização correta da pessoa e estimativa de FP com ground truth no quadro da confirmação |
| Encadeamento em malha fechada e adoção das três rotas de confirmação registradas | Benefício de usar percepção híbrida, não inferioridade à margem do protocolo, vantagem causal de raciocínio ou replanejamento |
| Arquivos de imagem, pose e vereditos retidos na máquina de campanha | Cobertura da re-pontuação #46, incluindo alvo ambíguo no quadro e instância sem bbox |

| Critério | Nota | Justificativa |
|---|---:|---|
| Originalidade | 7 | A Table I posiciona a integração e registra as 48 execuções. A cascata tem precedentes e o ganho perceptual não foi medido (`related_work.tex:131–147,181`). |
| Relevância | 8 | Busca aérea em cenário de deslizamento com vítimas e pedestres é uma tarefa pertinente. O manuscrito delimita a aplicação de SAR em `methodology.tex:253–266`. |
| Rigor metodológico | 5 | Desenho por seed, regras a priori e baseline estão documentados. Identidade do alvo e dependência entre condições precisam orientar a interpretação e a análise (`methodology.tex:171–185,218–248`). |
| Resultados | 5 | Tabelas, dispersão e dados existem. A SR é saturada, o teste de passos constantes é inválido como reportado, e as conclusões sobre custo de raciocínio excedem o que tempo de missão mede (`results.tex:87–128`, `discussion.tex:47–57`). |
| Reprodutibilidade | 7 | CSVs e manifests permitem reproduzir as estatísticas do texto, incluindo percentis via manifests. Os quadros para a projeção estão na máquina da campanha e o esquema de associação da instância ainda precisa ser definido (`discussion.tex:23–29`). |
| Apresentação | 6 | A estrutura acompanha as perguntas da campanha. Abstract, legendas, posicionamento e Discussion ainda misturam escopos e unidades (`root.tex:87–96`, `results.tex:13–16,62–83`, `related_work.tex:143–147`). |

**Média 6,3/10. Recomendação da rubrica — revisão maior.** Avaliação de seção e de coerência interna, com posicionamento consultado na tabela comparativa do projeto.

### Três must-fix

1. **Definir a conclusão experimental pelo que o scorer mede.** Corrigir vítima vs pessoa, regra de FP e geometria. Propagar o enquadramento para Abstract, Methodology, Introduction/Table I e Conclusion. Explicar a re-pontuação #46 como próxima etapa e documentar a associação distinta do alvo no Hybrid e no VLM-only. Achados 1, 6 e 7. Gates G4/G6.
2. **Regularizar o relato estatístico.** Corrigir o tipo de DP, retirar o p espúrio de passos, distinguir o plano do protocolo dos contrastes exploratórios e evitar afirmar H1. Para qualquer alegação inferencial, usar contrastes por seed com efeito, IC e família de ajustes declarados. Achados 2 e 3. Gates G4/G6.
3. **Apresentar custos com seus denominadores e relógios.** Nomear as tentativas HTTP e a latência de parede, explicar a diferença entre os regimes de voo e registrar as novas sessões da reexecução. Identificar os eixos e remover a atribuição causal do tempo de missão. Achados 4, 5 e 8. Gates G4/G6.

## 5. Fontes consultadas

- `npl-drone-artigo/root.tex`; `npl-drone-artigo/sections/{introduction,related_work,methodology,results,discussion,conclusion}.tex`; `npl-drone-artigo/results/c01_deslizamento/{resumo,vlm,runs}.csv` e os três PDFs de figuras do diretório.
- `npl-drone-tracking/runs/c01_deslizamento/{protocolo,diario}.md`, `run_*/{manifest.json,ground_truth.json,pose.csv}`; `runs/search_evidence/` no checkout original, seguindo as referências dos manifests das 48 válidas.
- `npl-drone-tracking/config/sim.yaml`, `scripts/baseline_varredura.py`, `scripts/win/campanha.sh` e `ros2_ws/src/v2_vlm_drone/v2_vlm_drone/{run_manifest,ros_tools,vlm_client}.py` do tracking; `.zcode/skills/analise-resultados/scripts/agregar_runs.py`; `referencias/tabela-comparativa.md`.
- [Católica SC #46, critério por projeção](https://github.com/catolicasc/npl-drone-mestrado/issues/46) e [#65, escopo da revisão](https://github.com/catolicasc/npl-drone-mestrado/issues/65).

Veredito: reprovado
