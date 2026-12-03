# Matriz de evidências — manuscrito atual (2026-12-03)

Escopo: `sections/introduction.tex` e `sections/methodology.tex` (`root.tex` em
`982f7cc`) cruzados contra `npl-drone-tracking` em `f4a3b9e`
(branch `feat/cenario-sensores-visuais`). Issue #12 (gate G0).

## 1. Resumo executivo

Foram revisadas 22 afirmações técnicas. Resultado: **11 consistentes, 6
desatualizadas, 4 não comprovadas, 1 ausente**. Os riscos principais estão na
Seção III: (a) duas afirmações de **segurança** não correspondem ao código —
`land` não é "sempre permitido" (é bloqueado sem alvo confirmado, salvo
`force=true`/`safe_abort`) e os limites de voo são aplicados por *clamp*
(o setpoint é trazido para dentro do limite), não por recusa com diagnóstico;
(b) o ambiente descrito ("flat scenario", pessoas estáticas) foi substituído
pelo cenário de deslizamento com pedestres animados, vítimas por zona e três
sensores novos; (c) toda a avaliação (Introdução e §III-D) é promessa: não há
campanha gravada. A lista de tools no texto omite `search_for_target` e
`safe_abort`, que hoje são o núcleo do laço de busca.

## 2. Matriz

Status: `consistente` | `desatualizada` | `não comprovada` | `ausente`.

| # | Afirmação (arquivo:linha) | Evidência (tracking) | Status | Ação |
| --- | --- | --- | --- | --- |
| 1 | Intro:72 "agent-based architecture... from natural-language instructions" | `ros2_ws/.../v2_vlm_agent_node.py:84-122` (`/v2/task` → laço de tools) | consistente | manter |
| 2 | Intro:72 "maintains mission context during execution" | `memory.py:10-47` (`V2Memory`: alvo, home, ações, achados) | consistente | manter; ver #13 sobre "long-duration" |
| 3 | Intro:67 "revises its decisions from sensor feedback acquired during flight" | `v2_vlm_agent_node.py:122-161` (resultado da tool volta à conversa) | consistente | manter |
| 4 | Intro:80 "We evaluate MissionAgent in simulated scenarios built in NVIDIA Isaac Sim... ROS 2 and PX4" | ambiente existe (`apps/isaac_app`, `scripts/v2_start_px4.sh`); **nenhuma campanha em `runs/`** (só `search_evidence/` de execuções manuais) | não comprovada | reescrever no futuro ("we evaluate") ou condicionar à campanha c01 (#11, #17) |
| 5 | Intro:80 "experiments assess whether the agent executes complete missions... adapts its behavior" | idem; sem protocolo executado | não comprovada | idem |
| 6 | Intro:88-99 contribuição "mission representation supporting long-duration autonomous missions" | `memory.py`: memória **curta** (resumo textual); nada específico para longa duração | ausente | remover ou redefinir como "short-term mission memory" |
| 7 | Intro:72 rodapé "available in the project repository" | repositório privado (`catolicasc/nlp-drone-tracking`) | não comprovada | tornar público na submissão ou remover (#8 prepara) |
| 8 | Met:12 "VLM-only agent... explicit tool calls" | `tool_defs.py` (14 tools), `_chat_for_next_tool` | consistente | manter |
| 9 | Met:12 "if the VLM service is unavailable, the node aborts startup with a clear error" | `v2_vlm_agent_node.py:35-39` (`VlmClient.from_env()` → log + `raise`) | consistente | manter |
| 10 | Met:17 "sends the operator task, the current mission memory, and the available tools to the VLM" | `v2_vlm_agent_node.py:108-124` (`messages` com memória; `tools=tool_schemas()`) | consistente | manter |
| 11 | Met:17 "until the agent invokes complete_task or a maximum number of steps" | `max_steps` (param, 25) `:26,121-122` | consistente | citar o valor 25 no texto |
| 12 | Met:22 "memory accumulates the home pose, the most recent actions, and the visual findings" | `memory.py:33-42` (+ `set_target/confirm_target`, não citados) | desatualizada (incompleta) | acrescentar "target description and confirmation state" |
| 13 | Met:38-55 lista de tools (12) | `tool_defs.py`: 14 tools; faltam `search_for_target` (busca em laço com confirmação VLM contra descrição do alvo, saída por timeout/bateria/conexão) e `safe_abort` (RTL→LAND) | desatualizada | acrescentar as duas; `scan_for_people` virou auxiliar |
| 14 | Met:42 "detect_person_in_frame runs a local YOLO detector... optionally asks the VLM to confirm" | `ros_tools.py:384-400` (`confirm_vlm`) | consistente | manter |
| 15 | Met:44 "scan_for_people rotates... configurable sweeps and step angles... stops early when a person is found" | `ros_tools.py:444-465` (`sweeps` 1–3, `step_deg` 15–120) | consistente | manter |
| 16 | Met:58 "Any requested setpoint that would exceed these limits is rejected with a diagnostic message... no command is sent" | `ros_tools.py:252-261` `_safe_xyz`: **clampa** raio e altitude e envia o setpoint corrigido; `takeoff:700` clampa z | desatualizada | ANTES/DEPOIS abaixo (§3.1) |
| 17 | Met:58 "Movement tools also refuse to act when MAVROS reports the autopilot as disconnected" | `takeoff:698`, `_connected()` `:233`; demais tools de movimento idem | consistente | manter |
| 18 | Met:58 "land is the only exception and remains available as a safety action" | `ros_tools.py:770-786`: `land` **bloqueado** quando `target_found=false` (salvo `force=true`); ação de segurança é `safe_abort:796` (RTL com fallback LAND) | desatualizada | ANTES/DEPOIS abaixo (§3.2) |
| 19 | Met:60 "between 0.5 m and 10 m of altitude and within a 15 m radius... ROS 2 parameters" | `v2_vlm_agent_node.py:27-29` | consistente | manter |
| 20 | Met:74 "NVIDIA Isaac Sim with the Pegasus extension, PX4 SITL... MAVROS" | `apps/isaac_app/standalone/main.py`, `scripts/win/v2_start_sim.ps1`, `v2_start_px4.sh`, `v2_start_mavros.sh` | consistente | acrescentar versões (Isaac 6.2, PX4 1.14.4, ROS 2 Jazzy) |
| 21 | Met:74 "flat scenario populated with a configurable number of person assets placed at ground level" | `config/sim.yaml`: `world.terrain: cenario_deslizamento` (160×120 m, encosta, casa, pickup, entulho, mata), `people` 10 **animadas** (IRA/NavMesh), `people.victims` 5 por zona via `heightmap.json` | desatualizada | ANTES/DEPOIS abaixo (§3.3) |
| 22 | Met:74 "single quadrotor (iris)... forward-facing, downward-tilted camera that publishes an RGB image stream" | `sensors.py` (960×540, 15 Hz, pitch 25°) **+ profundidade** (`/drone/camera/depth`), LiDAR OS1 e range para baixo (`sensors_obstacle.py`) | desatualizada (incompleta) | acrescentar os sensores; a figura `drone.png` mostra o drone antigo (cubo vermelho) — regerar com a D455 |
| 23 | Met:114 protocolo: "successful when the agent locates at least one person and terminates with complete_task within the step budget" | critério existe só no texto; nenhuma execução gravada com esse critério; ground truth de posição inexistente | não comprovada | protocolo c01 (#11) define critério com distância ≤ 15 m à pessoa real |

## 3. Correções ANTES/DEPOIS (aplicar com aprovação)

### 3.1 Limites de voo (Met:58)
**ANTES**
> Any requested setpoint that would exceed these limits is rejected with a diagnostic message indicating the violated bound, and no command is sent to the autopilot.

**DEPOIS**
> Any requested setpoint outside these bounds is projected back onto the allowed envelope before publication: the horizontal target is scaled to the maximum radius around the home position and the altitude is clipped to the configured range. The tool result reports the active limits so that the agent can reason about the correction.

### 3.2 Pouso e aborto (Met:58)
**ANTES**
> Movement tools also refuse to act when MAVROS reports the autopilot as disconnected; \texttt{land} is the only exception and remains available as a safety action.

**DEPOIS**
> Movement tools refuse to act when MAVROS reports the autopilot as disconnected. A regular \texttt{land} is accepted only after the target has been confirmed, which prevents the agent from ending a search prematurely; emergency termination is handled by \texttt{safe\_abort}, which stops setpoint streaming and commands return-to-launch with automatic fallback to landing, and by \texttt{land} with \texttt{force=true}.

### 3.3 Ambiente (Met:74)
**ANTES**
> The simulated world is a flat scenario populated with a configurable number of person assets placed at ground level, intended to stand in for individuals to be located during a mission.

**DEPOIS**
> The simulated world is a 160\,m $\times$ 120\,m landslide scenario generated procedurally (terrain, debris block, collapsed house, overturned pickup, rubble piles and a tree line) with mesh collision for the vehicle and a navigation mesh for animated pedestrians. A configurable number of pedestrians walk along the navigation mesh, and a seeded set of static person assets ("victims") is placed in named zones of the terrain (mud fan, road, collapsed house, forest edge) using the terrain height map; these are the individuals to be located during a mission.

### 3.4 Tools (Met:38-55)
Acrescentar à lista:
> \item \texttt{search\_for\_target}: closed-loop search that varies yaw, runs the YOLO detector on every frame and, on a candidate, asks the VLM to confirm it against the target description given by the operator; it returns when the target is confirmed or on search timeout, low battery, lost connection or exhausted sweeps, in which case the agent is expected to call \texttt{safe\_abort}.
> \item \texttt{safe\_abort}: safety termination (return-to-launch with fallback to landing) that ends the mission as a controlled failure.

### 3.5 Sensores (Met:74)
> ...a forward-facing, downward-tilted RGB-D camera (960$\times$540 at 15\,Hz, 25$^\circ$ pitch), a 32-channel rotating LiDAR and a downward range finder, all published as ROS~2 topics. Only the RGB stream is consumed by the perception tools in the experiments reported here; the depth, LiDAR and range streams are reserved for the obstacle guard (future work).

## 4. Prosa de IA (`estilo-ia`)
Nenhum padrão forte. Pontos menores: Intro:9 e Intro:80 usam listas de quatro
itens paralelos ("executes..., coordinates..., maintains..., adapts...") duas
vezes — cortar uma; Met:4 "This section describes..." é fechamento vazio.

## 5. Lacunas que exigem decisão do pesquisador
1. Afirmações #4, #5, #23: manter "we evaluate" só se a campanha c01 fechar
   antes da submissão; caso contrário, reescrever como protocolo proposto.
2. #6: remover a contribuição de "long-duration" ou implementar memória
   persistente (hoje é resumo curto).
3. #7: repositório público ou retirar o rodapé.
4. #21: assumir o cenário SAR explicitamente (o código já tem "vítimas" por
   zona), fechando o `% TODO(decision)` da §III-C.
5. Figuras `drone.png`/`pessoa.png`: regerar com o drone atual (D455 + OS1) e
   uma vítima no cenário (há renders em `npl-drone-tracking/docs/img/`).
