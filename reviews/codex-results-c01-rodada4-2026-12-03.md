# Parecer da c01 — rodada 4, 2026-12-03

Confirmação do pré-check IEEE por Codex gpt-6.2-sol (high), sobre `npl-drone-artigo@dc8b425` e `npl-drone-tracking@98dea0b`. Os dois must-fix da rodada 3 e o ajuste sobre OnFly foram resolvidos. Resta uma ressalva de redação em `search_for_target`.

| Item | Estado | Evidência |
| --- | --- | --- |
| (a) Elegibilidade e varredura fixa | Resolvido | `methodology.tex:227–255` distingue a observação positiva de uma ferramenta bem-sucedida, a evidência exigida em cada modo e a pose medida do quadro com `x,y` finitos. Em `run_manifest.py:163–170,187–254,504–515,767–770`, YOLO-only requer `yolo.best.confidence` finita e ≥ 0,5 na c01 e rejeita `vlm_confirmed=true`. Hybrid e VLM-only exigem `vlm_confirmed=true`. Uma confirmação elegível sem pose válida recebe `sem_pose_medida`, pode marcar o TTD e não conta para o sucesso. O critério YOLO vale para a varredura. `scripts/win/campanha.sh:83–88` chama `scripts/v2_baseline.sh`, que exporta `PERCEPTION_MODE=yolo_only` na linha 17. `scripts/baseline_varredura.py:95,182–184,235` usa e publica o modo e chama `detect_person_in_frame`. Todos os 12 manifests da varredura registram `config.perception_mode=yolo_only`. |
| (b) Alcance da inferência | Resolvido | `results.tex:17–28` e `methodology.tex:279–287` reservam o pareamento por seed e Wilcoxon aos quatro desfechos quantitativos, usam Fisher nos três contrastes de SR e mantêm a família de 15 testes. `discussion.tex:62–65` delimita o contraste de caminho com a varredura a Hybrid × Fixed sweep, o único que passa por Holm. Os três contrastes de caminho estão em `contrastes.csv:6,11,16`. |
| (c) `search_for_target` | Parcial, ajuste menor | `methodology.tex:52–56` agora descreve a percepção do modo ativo em quadros amostrados. A expressão “checking the target description given by the operator” ainda se aplica gramaticalmente a todos os modos. `ros_tools.py:671–719,1032–1046` passa a descrição ao VLM quando consultado. YOLO-only confirma presença de pessoa pela detecção. Basta restringir a checagem da descrição aos modos com avaliação por VLM. |
| (d) OnFly | Resolvido | `related_work.tex:142–145` usa “include”. O artigo original, §V-D e Fig. 6, documenta seguimento de pedestre, navegação de longo alcance em corredor, navegação de precisão e navegação até uma pessoa especificada. [OnFly](https://arxiv.org/html/2603.10682v1) |
| Números publicados | Conferidos | A sequência de valores numéricos é idêntica nos cinco `.tex` alterados pela rodada 4. Os CSVs, a tabela gerada e as figuras da c01 são idênticos aos da rodada 3 (`4d48514`). |

**Rubrica IEEE (rodada 3 → rodada 4).** Originalidade 7 → 7, relevância 8 → 8, rigor metodológico 7 → 8, resultados 8 → 8, reprodutibilidade 7 → 7 e apresentação 8 → 8. Média **7,7/10**. O ganho em rigor reflete a definição operacional da elegibilidade e a delimitação da família de testes.

Veredito: aprovado com ajustes
