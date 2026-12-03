# revisar-artigo: pré-check de submissão (2026-12-03, issue #90)

Escopo: versão de 6 páginas na `main` do artigo (worktree `agent-ab09c6f200b91a01d`, merge `9d5944e`; `sections/methodology.tex` III-A a III-F, `results.tex`, `discussion.tex`; abstract/conclusion só como eco). Implementação: `npl-drone-tracking` em `main` (`c6a27cd`), conferida contra os manifests de `runs/c01_deslizamento` (48 válidos + 2 inválidos) e, onde a lógica mudou, contra o código que rodou a campanha. Nenhum `.tex` foi editado. Números dos Results foram recomputados dos manifests e de `agregar_runs.py` (saída em scratchpad, não gravada no repo).

## 1. Resumo executivo

73 afirmações técnicas cruzadas: **64 consistentes, 5 desatualizadas, 2 não comprovadas, 2 ausentes**.

- Os pontos pedidos explicitamente (limites 0,5–10 m / 15 m; grade 3/6/9 m, 8 × 45°, 24 pontos; 600 s; elegibilidade; regras de associação por braço e raio 3 m; 0,17 m; 0,6× tempo real; "no replanning was exercised") estão consistentes com o código e os manifests, com as ressalvas listadas abaixo.
- "It never publishes setpoints" está consistente (só `V2RosTools._publish_setpoint` publica em `/mavros/setpoint_position/local`).
- Desatualizadas (precisam de correção de texto): D1 recusa por MAVROS desconectado; D2 orçamento de 25 "tool calls"; D3 "steps = tool calls"; D4 varredura fixa visita os 24 pontos; D5 "successful complete_task".
- Não comprovadas: N1 detector em CPU (sem log por missão); N2 "covers a standing pedestrian" (inferência da altura estimada 1,41 m, sem posição real de pedestre).
- Ausentes (esperado, o texto os trata como trabalho futuro): X5 e X8.

Aviso de versão: 44 das 48 missões rodaram no commit `8527991`, 4 (seed 1) no `7f7c6e0` (mesmo código de `ros_tools`/agente) e as 2 substituições VLM-only em `a0710d2`. A `main` atual está 85 commits à frente com reescritas em `ros_tools.py`, `run_manifest.py`, `tool_defs.py` e no nó do agente. Conferi que a estrutura dos guardas (`_safe_xyz`, `takeoff` com `_connected`, `goto_position` com armed+OFFBOARD, `set_yaw`/`hover` sem gate, `_perceive_person`, `elegibilidade`) é a mesma em `8527991`, `a0710d2` e `main`; não diffei linha a linha. Recomenda-se citar `8527991` (+ `a0710d2`) como versão do código.

## 2. Matriz de evidências

Legenda: C = consistente, D = desatualizada, N = não comprovada, A = ausente. Caminhos relativos a `npl-drone-tracking/`; `RT` = `ros2_ws/src/v2_vlm_drone/v2_vlm_drone/ros_tools.py`, `RM` = `.../run_manifest.py`, `PA` = `.../projecao_alvo.py`, `AG` = `.../v2_vlm_agent_node.py`.

### III-A Arquitetura e limites

| ID | Afirmação | St | Evidência |
| --- | --- | --- | --- |
| M1 | VLM escolhe tool calls, sem fallback heurístico | C | `AG:_laco_da_missao` (sem tool call => `break`/`finished` falha); nenhum ramo heurístico |
| M2 | Laço: instrução + memória + tools ao VLM, resultado anexado, repete até `complete_task`; memória guarda home, alvo e confirmação, ações, achados | C | `AG:205-240`; `memory.py` (`home`, `target_found`, `add_action`, `add_finding`) |
| M3 | Orçamento "tool-call budget (25)" / "budget of 25 tool calls" | D | ver D2 |
| M4 | Só a camada de tools fala com MAVROS/PX4/Isaac | C | `AG` não referencia MAVROS; `RT:170` (publisher), `_call_service`; o recorder só assina (observador) |
| M5 | 14 tools em quatro grupos | C | `tool_defs.py:_TOOLS` (get_drone_status; inspect_camera, detect_person_in_frame, scan_for_people, search_for_target; takeoff, goto_position, goto_relative, set_yaw, rotate_yaw, hover; land, safe_abort, complete_task) |
| M6 | `search_for_target`: laço fechado que varia yaw; modos com VLM checam a descrição, YOLO-only confirma só por detecção | C | `RT:_perceive_person` (vlm_only: VLM no frame; hybrid: YOLO + VLM vs descrição; yolo_only: só YOLO) |
| M7 | Motion tools publicadas como setpoints locais ao MAVROS | C | `RT:355-365` (`PoseStamped` em `/mavros/setpoint_position/local`) |
| M8 | `land` só após alvo confirmado ou forçado; `safe_abort` = RTL com fallback LAND | C | `RT:land` (`target_found` ou `force`), `RT:safe_abort` (RTL e, se não confirmado, LAND) |
| M9 | O VLM nunca publica setpoints nem detecções | C | único publicador de setpoint: `RT:_publish_setpoint`; detecções só via `_perceive_person` |
| M10 | Motion tools impõem altitude mínima/máxima e raio; setpoint fora é projetado (horizontal escalado, altitude saturada) | C | `RT:_safe_xyz` (444-458); chamado em `takeoff` e `goto_position` (`goto_relative` delega). `set_yaw`/`rotate_yaw`/`hover` não mudam posição. O limite vale para o setpoint comandado, em torno do home (primeira pose, `RT:_on_pose`->`set_home`). Manifests: `setpoints_clampados=0`, `setpoints_recusados=0` nas 48 |
| M11 | "Motion tools refuse to act when MAVROS reports the autopilot as disconnected" | D | ver D1 |
| M12 | Configuração 0,5–10 m e raio 15 m; limites são parâmetros ROS 2 | C | `AG:33-35` (`min_alt_m=0.5`, `max_alt_m=10.0`, `max_radius_m=15.0`); manifests `config.limites` iguais nas 48. Nota: na varredura fixa os limites são flags de CLI (`baseline_varredura.py --min-alt/--max-alt/--max-radius`, mesmos defaults), não parâmetros ROS |
| M13 | Nenhum setpoint de posição publicado por motion tool sai do envelope | C | `_cmd_x/_cmd_y/_cmd_z` só são atribuídos via `_safe_xyz` (`RT:1170`, `1207`); o setpoint só é publicado após `takeoff` |

### III-B Ambiente de simulação

| ID | Afirmação | St | Evidência |
| --- | --- | --- | --- |
| M14 | Isaac Sim 6.2 headless, Pegasus, PX4 v1.14.4 SITL lockstep, MAVROS sobre Fast DDS | C | `docs/reproducao_c01.md:51-53`; `docs/setup-windows-wsl.md:13`. Versões não vão no manifest (só `sim_yaml_sha256`) |
| M15 | Render 30 Hz, física 250 Hz | C | `config/sim.yaml:14,23` (`physics_hz: 250`, `render_hz: 30`). `config.amostragem` só existe após #89 (ausente nos manifests da c01) |
| M16 | Iris, câmera frontal RGB-D inclinada 25°, RGB 960×540 a 15 Hz | C | `config/sim.yaml:96-105,121-123` (`width/height`, `frequency: 15`, `pitch_down_deg: 25.0`, `publish_depth: true`) |
| M17 | Nenhuma tool usa o range finder nem o LiDAR | C | `RT` só assina estado, pose, imagem, bateria, `/clock`; sem `range_down`/`PointCloud2`; `obst_min_m=null` nos manifests |
| M18 | Cenário 160×120 m (terreno, entulho, casa, pickup, mata) com NavMesh | C | `docs/terrenos.md:14` |
| M19 | 10 pedestres animados (clareira, estrada, borda da mata) e 4 vítimas deitadas (encosta, leque de lama, clareira sul) | C | `config/sim.yaml:184-188,207-232`; manifests `pessoas_reais=4`, `pessoas_animadas=10` nas 48 |
| M20 | Scorer usa pose do drone e vítima mais próxima; seed fixa a colocação dos dois grupos; movimento dos pedestres não é pareado | C | `RM:distancia_pessoa_mais_proxima`, `pessoas_alvo`; GT `seeds` (vítimas=ira=S); trajetórias dos pedestres não gravadas |
| M21 | Vítima mais próxima a 6,5–12,3 m do takeoff; seed 2 tem outra a 16,0 m | C | recomputado dos 12 `ground_truth.json`: mínimo 6,54 (seed 9), máximo 12,29 (seed 10); seed 2 = [11,53; 12,70; 13,83; 16,00] |

### III-C Protocolo

| ID | Afirmação | St | Evidência |
| --- | --- | --- | --- |
| M22 | Mesma instrução nas 4 condições; a varredura só a registra como metadado | C | `scripts/win/campanha.sh:23,86-88`; manifests `tarefa` idêntica; `baseline_varredura.py` só usa `--task` em `started`/memória |
| M23 | Definição das 4 condições (Hybrid, VLM-only, YOLO-only, varredura) | C | `runs/c01_deslizamento/protocolo.md` §2; `RT:_perceive_person`; `VISUAL_VLM_TOOLS` bloqueia `inspect_camera` em yolo_only |
| M24 | Varredura: decola a 3 m, 8 yaws de 45° em 3, 6, 9 m (24 pontos), YOLO em cada ponto | C | `baseline.py:grade_varredura` (8 × 3 = 24); `baseline_varredura.py` (`--alturas 3 6 9`, `--yaw-step 45`); manifest `max_steps=24`. Ressalva em D4 |
| M25 | Redação implica que todos os 24 pontos são visitados | D | ver D4 |
| M26 | Varredura com as mesmas tools e limites | C | `V2RosTools(..., perception_mode="yolo_only")` em `baseline_varredura.py` |
| M27 | Gemini 2.5 Flash hospedado; GPT-5 mini declarado e nunca usado | C | manifests: `config.vlm_model` e `vlm.modelos_usados` só Gemini nas 48, `backend_trocado=false`; `protocolo.md` §0 |
| M28 | YOLOv8n com limiar de confiança 0,5 | C | manifests `config.yolo_conf=0.5` nas 48; `RM:CONF_MIN_C01` |
| M29 | YOLOv8n em CPU | N | ver N1 |
| M30 | 4 condições × 12 seeds = 48; runs de uma seed compartilham o boot; seed embaralha a ordem | C | `campanha.sh:97` (`random.Random(S).shuffle`); `protocolo.md` §4; `docs/reproducao_c01.md:26` |
| M31 | Prazo de 600 s de simulação | C | manifests `orcamento_s=600`, `relogio=sim`, `tempo_base=simulacao(/clock)` nas 48; `RM:_criterio_de_sucesso`; maior `t_missao_s`=46,98 s |
| M32 | Inválida só por falha de infraestrutura; 2 VLM-only (seeds 3 e 6) substituídas | C | `run_011_3`, `run_022_6`: `motivo_invalida="infra: vlm indisponivel (http_503)"`, `verdadeiras=1`; substitutas `run_049_3`, `run_050_6` |
| M33 | H1–H3 como definidas; "chamada = tentativa HTTP" | C | `protocolo.md` §1; `vlm_client.py` (`vlm_attempts`, `chamadas` contam tentativas incl. retentativas) |

### III-D Métricas

| ID | Afirmação | St | Evidência |
| --- | --- | --- | --- |
| M34 | Sucesso = confirmação elegível com o drone a ≤ 15 m (horizontal) de vítima mapeada no frame que a disparou | C | `RM:distancia_pessoa_mais_proxima` (hypot, pose do frame), `_classificar_confirmacoes` (`d <= fp_raio_m`, 15,0) |
| M35 | "finishes with a successful `complete_task`" | D | ver D5 |
| M36 | Elegibilidade: `found` true de resultado `ok`; YOLO-only/varredura = caixa com conf ≥ 0,5 e sem confirmação VLM; VLM-only/Hybrid = confirmação VLM; candidato Hybrid sem VLM não pontua | C | `RM:elegibilidade` (208-231), `extrair_confirmacoes` (`ok is True`, `found is True`) |
| M37 | Scorer compara com posições gravadas no spawn; confirmação > 15 m é FP sem pedestres, não verificável com pedestres (ramo FP inalcançável) | C | `RM:_classificar_confirmacoes` (`animadas > 0` => `nao_verificavel`); manifests: `falsos_positivos=0` e `nao_verificaveis=0` nas 48 |
| M38 | TTD = segundos simulados do evento `started` ao primeiro frame de confirmação elegível, sobre sucessos | C | `RM:_tempo_det` (`t_sim - t0_sim`), `t_primeira_deteccao_s` |
| M39 | "steps, i.e., tool calls until `complete_task`" | D | ver D3 |
| M40 | Comprimento de trajetória 3-D | C | `RM:distancia_trajetoria` (`math.dist` em x,y,z) |
| M41 | Tentativas HTTP incl. retries/falhas, planejamento x visão, mediana/p95 da latência em parede | C | manifests `vlm.chamadas`, `chamadas_planejamento/visao`, `latencias_ms` |
| M42 | Média, s.d. amostral, IC bootstrap percentil (2000), contrastes pareados por seed, Wilcoxon, Fisher, Holm em 15 comparações | C | `agregar_runs.py:bootstrap_ic` (`n_boot=2000`); recomputado: 3 contrastes × 5 métricas = 15, p_Holm máximo/mínimo coerentes (R5) |

### III-E Projeção suplementar

| ID | Afirmação | St | Evidência |
| --- | --- | --- | --- |
| M43 | Re-pontuação offline sem repetir missões nem tocar nos manifests | C | `scripts/repontuar_projecao.py` lê manifests/`status.log`, grava CSV em `runs/c01_deslizamento/` |
| M44 | Pé da caixa (centro-inferior), pinhole com intrínsecos do simulador (960×540), pitch 25°, rotação pela pose (posição e yaw), interseção com o heightmap | C | `PA:pe_da_caixa`, `raio_do_pixel`, `altura_terreno`; `fx=fy≈824,6` = 18 mm / 20,955 mm × 960 (CSV); ver O4 |
| M45 | Raio-alvo 3 m; métrica k/n com Wilson, não taxa de identificação | C | `PA:RAIO_ALVO_PADRAO_M=3.0`; `repontuar_projecao.py:wilson`, `_resumo_grupo` |
| M46 | Associação por braço: YOLO-only e varredura = `yolo.best`; Hybrid: várias caixas = ambíguo; caixa única ambígua se descrição cita pessoa deitada e altura estimada ≥ 1,2 m, ou cita mais pessoas que caixas; VLM-only sem caixa | C | `PA:selecionar_caixa` (343-398), `conflito_veredito_caixa`, `ALTURA_EM_PE_MIN_M=1.2`, `REGRAS_ASSOCIACAO`. Detecção de "deitada"/"mais pessoas" é por léxico PT/EN (`_DEITADA`, `n_pessoas_descritas`) |
| M47 | Pontuáveis = com interseção e não ambíguas; caixas truncadas contadas; limitações (drone nivelado, frames PX4-Isaac alinhados, pé != contato, spawn de pedestre fraco) | C | `PA` docstring; `FRACAO_BORDA=0.01`; `resumo_projecao.csv`: `sem_projecao=0`, `pe_truncado` 1/3/0/2 = 6 |

### III-F Limitações

| ID | Afirmação | St | Evidência |
| --- | --- | --- | --- |
| M48 | Só simulação, um cenário, 12 seeds por condição, um VLM | C | `protocolo.md` §0, §3 |
| M49 | Parâmetros de amostragem não logados por missão | C | temperatura fixa no código (0,2 planejamento `vlm_client.py:495`; 0,1 visão `RT:788`) e ausente do manifest |
| M50 | GPU e distância a obstáculo não coletadas | C | `protocolo.md` §6; `seguranca.obst_min_m=null` |
| M51 | Manifests registram clamps geométricos; efetividade do guarda não quantificada | C | `seguranca.setpoints_clampados` (0 nas 48) |
| M52 | Replanejamento adaptativo não avaliado: instrução de objetivo único, sem perturbação | C | `protocolo.md` §2/§5; R6 |

### Results

| ID | Afirmação | St | Evidência |
| --- | --- | --- | --- |
| R1 | 48 válidas (12 por condição); 2 VLM-only com HTTP 503 após confirmação pontuada verdadeira, substituídas | C | M32 |
| R2 | Tabela I (TTD, tempo, path, Att., Vision, Lat.; Steps 5,0 ± 0,0 e 4,2 ± 3,2) | C | recomputado: TTD 21,14/19,25/16,51/19,57; tempo 29,00/26,11/21,89/21,86; path 7,12/7,03/6,90/4,21; Att. 7,17/8,25/5,0/0; Vision 2,17/3,17/0/0; s.d. conferidos; passos varredura média 4,17, s.d. amostral 3,16 |
| R3 | SR 100% nas 4 (Wilson 76–100%), Fisher p=1, nenhum FP/não verificável | C | manifests (`sucesso=true` 48/48; `falsos_positivos=nao_verificaveis=0`); `agregar_runs.py` |
| R4 | Poses de confirmação a ≤ 0,17 m do takeoff em todas as válidas | C | recomputado dos `status.log` (48 observações positivas, incl. VLM-only): máximo 0,1668 m (`run_016_4`), altitude 0,88–5,99 m. Para as 12 VLM-only a pose não está no CSV de re-pontuação, só no `status.log` |
| R5 | Contrastes Hybrid−YOLO-only (TTD +4,62 [1,58; 8,12]; tempo +7,11 [1,68; 12,91]), Hybrid−varredura (tempo +7,15 [2,16; 12,45]); Holm ≥ 0,226; contra VLM-only inclui zero | C | `agregar_runs.py --familia`: 4,62 [1,58; 8,12], 7,11 [1,68; 12,91], 7,15 [2,16; 12,44]; p_Holm 0,2256 (>= 0,226 com arredondamento) e 0,3491; ver O7 |
| R6 | As 36 missões de agente usaram as mesmas 5 tool calls; replanejamento não exercido | C | manifests `tools.contagem` idêntica nas 36 (`get_drone_status`, `takeoff`, `search_for_target`, `land`, `complete_task`, 1 cada). Ressalva: dentro de `search_for_target` o yaw varia (adaptação interna), o que o texto já circunscreve ao nível de tool call |
| R7 | Path Hybrid−varredura +2,90 m [2,02; 3,85], p_Holm 0,015 | C | `--familia`: p=0,0010, p_Holm=0,0146 |
| R8 | Custo VLM: 7,2 vs 8,3 tentativas, 2,2 vs 3,2 de visão, ICs [1,6; 2,8] e [2,4; 4,0] | C | `vlm.csv`: 2,1667 [1,5833; 2,8333]; 3,1667 [2,4167; 4,0000] |
| R9 | Latência agregada: 86/99/60 tentativas, medianas 1,6–2,7 s, p95 5,3–8,6 s | C | recomputado: 86/99/60; p50 2,22/2,67/1,58; p95 8,55/6,42/5,33 |
| R10 | Simulação a cerca de 0,6× tempo real | C | manifests `config.sim_rate`: 0,488–0,657, média 0,605, mediana 0,608; `docs/reproducao_c01.md:77` |
| R11 | Tabela II e texto da projeção (24 pontuáveis, 1/24 = 4,2% [1; 20], erros 9,2/11,9/10,6 m, 0/7/5, 12/0/0, truncados 1/3/0/2, 1/19, 2/36) | C | `resumo_projecao.csv`, `repontuacao_projecao.csv` |
| R12 | Fig. 3: `run_015_4`, varredura, seed 4, conf 0,77, 1,58 m | C | CSV: `conf_caixa=0.7675`, `dist_vitima_m=1.5778`, `classe_projetada=verdadeira_projetada` |
| R13 | A caixa a 1,58 m "covers a standing pedestrian beside the lying victim" (Fig. 3, Results, Discussion, abstract, conclusion) | N | ver N2 |

### Discussion e Conclusion

| ID | Afirmação | St | Evidência |
| --- | --- | --- | --- |
| X1 | Critério saturado: raio de 15 m contém vítima desde o takeoff; confirmação no local recebe crédito | C | M21, R4 (todas as seeds têm ≥ 3 vítimas a ≤ 15 m, a mais próxima a 6,5–12,3 m) |
| X2 | 1/24 pontuáveis a ≤ 3 m; "remaining 24 of 48" ambíguas ou sem caixa; contraste é o resultado central | C | 12 sem caixa + 7 várias caixas + 5 associação desconhecida = 24 |
| X3 | Dados "consistentes com" confirmação nas primeiras vistas, sem estabelecer; não ranqueia condições | C | R4; denominadores 0/12/0/12 (`resumo_projecao.csv`); redação já hedgeada |
| X4 | Sensibilidades 1/19 e 2/36 | C | `pontuaveis_sem_truncados=19`, `n_melhor_caixa=36`, `proximas_melhor_caixa` 1+1+0 |
| X5 | Segunda campanha: veredito estruturado ligado a uma caixa, pose 6-DoF sincronizada com calibração, GT por frame e por instância incl. pedestres, vítimas além do raio inicial | A | Não implementado, e o texto o apresenta como requisito futuro ("should"). Hoje: veredito do VLM é do quadro inteiro; pose logada só x,y,z,yaw; GT só no spawn (`pedestrians_spawn`); vítimas dentro do raio. Sem ação |
| X6 | Custos: 7,2 vs 8,3 tentativas, ~7 s a mais que YOLO-only; H1 aberta; H2/H3 inavaliáveis | C | R2, R5; `protocolo.md` §1 |
| X7 | Hybrid/VLM-only perguntam ao VLM por pessoa deitada; os outros dois aceitam qualquer detecção com conf ≥ 0,5 | C | `RM:elegibilidade`; `RT:_perceive_person` |
| X8 | Conclusion: "further directions are GPU load, guard interceptions, transfer to physical platforms" | A | GPU e distância a obstáculo não coletadas (`protocolo.md` §6); sem contador de interceptações além de `setpoints_clampados` (zero nas 48); sem plataforma física. Trabalho futuro, sem ação |

## 3. Correções ANTES/DEPOIS (desatualizadas)

**D1 (M11): recusa por MAVROS desconectado.** Só `takeoff` checa `_connected()` (`RT:1165`); `goto_position`/`goto_relative` checam armed e OFFBOARD (`RT:1203`); `set_yaw`/`rotate_yaw`/`hover` não têm gate; o laço de `search_for_target` aborta por `_safety_status` (conexão, estado/pose desatualizados, desarme, modo, prazo, bateria).

ANTES:
```latex
Motion tools refuse to act when MAVROS reports the autopilot as
disconnected.
```
DEPOIS:
```latex
\tool{takeoff} refuses to act when MAVROS reports the autopilot as
disconnected, and \tool{goto\_position} and \tool{goto\_relative} refuse unless
the vehicle is armed in OFFBOARD mode; the search loop aborts on a lost
connection, stale state or pose, disarming, or an exceeded deadline, and the
yaw and hover tools only republish the last bounded setpoint.
```
Opcional (precisão de M10): trocar "All motion tools enforce" por "The position-changing motion tools (\tool{takeoff}, \tool{goto\_position}, \tool{goto\_relative}) enforce".

**D2 (M3): orçamento de 25.** `max_steps=25` conta passos do laço do agente, isto é, respostas do VLM (`AG:208 for step in range(1, max_steps+1)`); cada passo pode trazer mais de uma tool call (`_despachar_tools` itera sobre `tool_calls`).

ANTES:
```latex
... or exhausts the tool-call budget (25).
...
the agent has a budget of 25
tool calls (the fixed sweep has 24 scripted points).
```
DEPOIS:
```latex
... or exhausts the budget of 25 agent steps (VLM turns, each of which may
issue more than one tool call).
...
the agent has a budget of 25
steps (the fixed sweep has at most 24 scripted points).
```

**D3 (M39): definição de steps.** O manifest grava `passos = max(vlm_step.step)` (`RM:775`), ou seja, turnos do VLM; na c01 coincide com as 5 tool calls porque cada turno emitiu uma só.

ANTES:
```latex
steps, i.e., tool calls until \texttt{complete\_task} (scripted points for the
fixed sweep, a different operation);
```
DEPOIS:
```latex
steps, i.e., agent steps (VLM turns) until \texttt{complete\_task}, which here
equal the number of tool calls (scripted points visited for the fixed sweep, a
different operation);
```

**D4 (M25): varredura fixa.** `stop_on_found` é o padrão: a varredura para na primeira detecção, pousa e conclui; os 24 pontos são o máximo (média observada 4,2; manifest `max_steps=24`). Há também um hover de 6 s após a decolagem (`--hover-apos-decolar`).

ANTES:
```latex
a
deterministic script with no VLM that takes off to 3\,m and steps through eight
$45^{\circ}$ yaw angles at 3, 6, and 9\,m (24 points), running YOLO at each
point with the same tools and safety limits.
```
DEPOIS:
```latex
a
deterministic script with no VLM that takes off to 3\,m and steps through up to
24 points (eight $45^{\circ}$ yaw angles at 3, 6, and 9\,m), running YOLO at
each point and stopping at the first detection, with the same tools and safety
limits.
```

**D5 (M35): "successful `complete_task`".** O critério usa `complete_task` executado com `ok=true` (argumentos válidos); a flag `success` do próprio agente é gravada à parte (`sucesso_agente`) e não decide (`RM:_criterio_de_sucesso`, docstring "o autorrelato do agente nunca decide"). Nas 48 válidas `sucesso_agente=true`, então os números não mudam.

ANTES:
```latex
and finishes with a
successful \texttt{complete\_task} within 600 simulation seconds.
```
DEPOIS:
```latex
and finishes with an accepted \texttt{complete\_task} call (the tool returns
ok; the success flag the agent reports is recorded but does not decide) within
600 simulation seconds.
```

## 4. Não comprovadas e ausentes (decisão humana, sem texto proposto como fato)

**N1 (M29): YOLOv8n "on CPU".** Está documentado (`docs/reproducao_c01.md:56`; `protocolo.md` §2), mas o dispositivo não é gravado por missão (o manifest tem `yolo_model` e `yolo_conf`, sem device). Decisão: manter citando a documentação de reprodução, ou registrar o device no manifest na c02. Sem mudança de texto necessária se o risco for aceito.

**N2 (R13): "covers a standing pedestrian".** A evidência é a altura estimada da caixa (1,41 m em `run_015_4`, acima do limiar de 1,2 m) e, presumivelmente, inspeção visual do quadro (pacote de 48 quadros, commit `e5ac73e`). A posição real de pedestres não é gravada (o spawn mais próximo de `run_015_4` está a 8,2 m, pedestres andam). Decisão do pesquisador: inspecionar o quadro de `run_015_4` (e declarar a inspeção) antes de manter a afirmação. Se confirmada, proposta de hedge para Results/Discussion/abstract/conclusion/Fig. 3:

ANTES (Fig. 3, Results, Discussion): `it covers a standing pedestrian beside the lying victim`
DEPOIS (condicional à inspeção): `its estimated height (1.4\,m) and its appearance in the frame indicate a standing pedestrian beside the lying victim (pedestrian positions are not logged)`

**X5 e X8 (ausentes):** o texto os apresenta como trabalho futuro e não afirma implementação. Nenhuma correção.

## 5. Observações fora da matriz (não alteram os status)

- O1. O `search_for_target` do agente tem corte próprio de 180 s simulados (`search_timeout_sec`, `protocolo.md` §2); o texto só menciona o prazo de 600 s. Sem efeito nos resultados (maior missão: 46,98 s; maior TTD: 40,26 s). Nota de rodapé opcional.
- O2. Versão do código: ver aviso no §1; citar `8527991`/`a0710d2`.
- O3. `config/sim.yaml` está modificado no working tree do tracking (`people.seed` e `victims.seed` 7 -> 1, escritos pelo driver por seed). O `HEAD` tem sha `d0f53c97` (= `yaml_aplicado_sha256` da re-pontuação); os manifests carregam 12 shas distintos (um por seed), consistente com a troca de seed, não diffeado. Não commitar a modificação.
- O4. A projeção usa o deslocamento da lente no corpo (0,18; 0; −0,01 m, `sim.yaml:position`) na origem do raio; o texto não cita. Efeito < 0,2 m; citação opcional.
- O5. O CSV classifica também `pedestre_provavel` (raio 2 m ao spawn, informativo; a vítima prevalece). O artigo não usa essa classe; k/n não é afetado.
- O6. `protocolo.md` (congelado) diz vítimas "dentro do raio de 15 m", mas a seed 2 tem uma a 16,00 m; o artigo está correto e o protocolo, imprecisão imutável.
- O7. Limite superior do contraste tempo Hybrid−varredura: 12,45 no artigo, 12,44 na reexecução de `agregar_runs.py` (bootstrap, seed 0). Diferença de arredondamento; reconferir ao regenerar a tabela.
- O8. Opcional em III-F: "sampling parameters were not logged" pode citar que a temperatura é fixa no código (0,2 planejamento, 0,1 visão), sem estar no manifest.
- O9. Avaliação de estilo (`estilo-ia`) não foi o foco desta passada; a revisão de texto da versão de 6 páginas está em `reviews/revisor-texto-corte-6pag-2026-12-03.md`.
