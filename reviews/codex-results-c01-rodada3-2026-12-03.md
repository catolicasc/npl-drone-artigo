# Parecer de Results e Discussion da c01 — rodada 3, 2026-12-03

Pré-check IEEE por Codex gpt-6.2-sol (high), sobre `npl-drone-artigo@4d48514` e `npl-drone-tracking@5d5c626`, em continuidade ao parecer da rodada 2 (`38e7e03`). A campanha quantifica a conclusão protocolar, os custos de missão e as tentativas HTTP. A identidade da pessoa confirmada continua indeterminada. Os resultados numéricos conferem. Restam ajustes de redação na definição do desfecho e na descrição da família de testes.

## Estado por item

Os caminhos dos arquivos TeX são relativos ao artigo. O código do scorer e das ferramentas está em `npl-drone-tracking/ros2_ws/src/v2_vlm_drone/v2_vlm_drone/`.

| Item da rodada 2 | Estado | Evidência |
| --- | --- | --- |
| Must-fix 1 · Conclusão pelo critério do scorer (G4/G6) | parcial | `root.tex:87–91`, `sections/introduction.tex:83–86`, `sections/methodology.tex:227–240`, `sections/results.tex:133–142` e `sections/discussion.tex:4–22` explicitam o prazo simulado e distinguem conclusão de identificação. A re-pontuação está condicionada em Discussion, linhas 24–35. Falta definir a elegibilidade em Metrics e explicar como a pose medida entra na pontuação espacial. |
| Must-fix 2 · Relato estatístico (G4/G6) | parcial | O Abstract e a Conclusion nomeiam corretamente o único resultado que passa por Holm (`root.tex:94–95`, `sections/conclusion.tex:12–15`). A Discussion trata H1 como não inferioridade (linhas 37–47). Persistem uma generalização do pareamento em Results, linhas 17–22, e uma frase ambígua sobre quais pares foram testados em Discussion, linhas 60–63. |
| Must-fix 3 · Denominadores e relógios dos custos (G4/G6) | resolvido | `sections/methodology.tex:245–261` diferencia relógios. `sections/results.tex:57–75,167–178` dá tentativas HTTP por missão válida, incluindo falhas e repetições, e percentis de parede agrupados sobre essas tentativas. `sections/discussion.tex:37–41` distingue planejamento e visão no YOLO-only. |
| Correção 1 · Prazo, confirmação e falha de infraestrutura | parcial | Introduction, Results e Metrics usam `complete_task` bem-sucedido em 600 s simulados. Metrics inclui o script de varredura. Discussion, linhas 70–76, trata o 503 como falha de infraestrutura com impacto na conclusão protocolar. Resta a definição de “eligible confirmation”. |
| Correção 2 · Contrastes, H1, steps e IC | parcial | `sections/methodology.tex:264–279` e `sections/results.tex:20–28,81–86` nomeiam Fisher e Wilcoxon, explicitam que os IC bootstrap são pontuais e sem ajuste e incluem steps na família, com operações distintas e igualdade entre agentes tratada descritivamente. As frases gerais sobre pareamento precedem essa distinção. Em `sections/discussion.tex:62–63`, “Only the Hybrid--fixed sweep pair is tested inferentially” pode ser lido como exclusão dos outros contrastes de caminho, que estão na tabela. A frase é defensável se restrita às comparações **com a varredura**. |
| Correção 5 · Orçamento, tentativas, validade externa e amostragem | parcial | Table II (`sections/methodology.tex:214–218`), a tabela de custos e `sections/discussion.tex:78–83` aplicam as mudanças. A descrição de `search_for_target` passou a falar de quadros amostrados, mas ainda atribui detector seguido de consulta ao VLM à ferramenta em geral (`sections/methodology.tex:52–56`). `ros_tools.py:632–639,668–707,1035–1051` executa a percepção do modo ativo, com consulta disparada por candidato apenas na configuração Hybrid da c01. |
| Correção 6 · Cobertura da re-pontuação offline | resolvido | `sections/discussion.tex:24–35` condiciona a cobertura à associação da pessoa e à geometria retida. Conferi os pares JSON/PNG das 48 válidas. `run_002_1` (Hybrid) tem duas caixas e um único veredito do quadro. `run_049_3` (VLM-only) tem pose e veredito sem caixas. |
| Correção 7 · Trabalhos relacionados e limites das guardas | parcial | `sections/related_work.tex:138–163,178–190` descreve o replanejamento de PEACE e a avaliação em malha aberta de WareFly-VLA, com notas na Table I. OnFly agora inclui tarefas com pessoas, mas “its tasks are” soa exaustivo. O artigo de OnFly, §V-D e Fig. 6, traz também navegação em corredor e navegação de precisão. “Its tasks include” basta. `sections/methodology.tex:80–91,303–306` e `sections/conclusion.tex:17–20` restringem a garantia aos setpoints de posição, distinguem pouso e aborto e registram os clamps sem alegar avaliação de eficácia. O campo `seguranca.setpoints_clampados` consta nos 48 manifests válidos. [OnFly, IROS 2026](https://arxiv.org/html/2603.10682v1) |
| Correção 8 · Abertura do parágrafo de custos | resolvido | `sections/results.tex:167–174` começa pela unidade e pelas contagens por finalidade. O superlativo sobre diferenças entre condições saiu. |

## Conferência numérica

Os quatro CSVs e os demais artefatos da c01 são idênticos aos da rodada 2. Reconferi as células das três tabelas de resultados à precisão impressa, as médias e os DP amostrais a partir de `runs.csv` e os contrastes médios por seed. A redação nova explicita valores que já existiam no manuscrito, nos CSVs ou no protocolo.

| Conferência | Fonte e resultado |
| --- | --- |
| Conclusão e denominadores | `runs.csv:2–51` contém 50 registros e 48 missões válidas, 12 por condição. As duas exclusões e reexecuções são VLM-only, seeds 3 e 6. As válidas usam relógio simulado, terminam em `complete_task` e têm zero FP do scorer. `resumo.csv:2,9,16,23` confirma 12/12 e IC Wilson impresso de [76%, 100%] em cada condição. |
| Trajeto e tempo | `resumo.csv:6,20,27,13/media` confere com 7,1 m, 7,0 m, 6,9 m e 4,2 m em Hybrid, VLM-only, YOLO-only e Fixed sweep. O 7,0 m agora escrito na Discussion já estava na tabela. `resumo.csv:5,26/media` confirma os 29,0 s e 21,9 s simulados citados para Hybrid e YOLO-only. |
| Família inferencial | `contrastes.csv:2–16` confirma 3 Fisher e 12 Wilcoxon, incluindo steps com todos os p ajustados iguais a 1. Apenas a linha 6 passa por Holm, Hybrid × Fixed sweep em caminho (+2,9050 m, IC [2,0192, 3,8508], p ajustado 0,0146). As linhas 11 e 16 registram os outros dois contrastes de caminho, ambos com p ajustado de 1,0000. |
| Tentativas e latência | `vlm.csv:2–3,9–10,13–15` confirma as médias de 7,2 versus 8,3 tentativas totais, 2,2 versus 3,2 de visão e cinco de planejamento com zero de visão no YOLO-only. `runs.csv/vlm_chamadas` soma 86, 99 e 60 nas válidas. Os p50/p95 de parede, conferidos em `vlm.latencias_ms` nos manifests, são 2,2/8,6 s, 2,7/6,4 s e 1,6/5,3 s, respectivamente. |
| Valores do protocolo e da geometria | `protocolo.md:44–46,59–70` e `config.max_steps,config.orcamento_s` dos 48 manifests válidos confirmam 25 chamadas de ferramenta ou 24 pontos de varredura, conforme a condição, e prazo comum de 600 s simulados. Os JSONs de evidência e o ground truth confirmam o limite publicado de 0,17 m na horizontal entre decolagem e confirmação. |

## Must-fix restantes

1. **Definir “eligible confirmation” em Methodology → Metrics** (`sections/methodology.tex:227–235`), antes do primeiro uso ou substituindo a frase que começa com “A confirmation means”. Manter a expressão, pois o TTD também depende dela (linhas 245–247). Uma redação possível é “The scorer accepts positive observations (found=true) from successful perception records. YOLO-only and fixed sweep require YOLO confidence of at least 0.5. VLM-only and Hybrid require an affirmative VLM verdict, with a YOLO detection triggering the VLM query in Hybrid. Spatial scoring also requires a measured pose at the confirmation frame with finite horizontal coordinates.” Referenciar Metrics no primeiro uso da Introduction. O código filtra resultados válidos e positivos, aplica a evidência do modo e trata a pose em etapa distinta (`run_manifest.py:162–177,194–253,502–525`). A confirmação pode passar pelo filtro do modo sem pose aproveitável, caso em que fica sem classe espacial válida para conclusão. Preservar essa distinção na definição do TTD.
2. **Precisar o alcance da inferência.** Em `sections/results.tex:17–22` e `sections/methodology.tex:269–275`, ligar “paired by seed” aos quatro desfechos quantitativos e atribuir explicitamente os contrastes de SR a Fisher. Em `sections/discussion.tex:60–63`, explicitar que, dentre os contrastes de caminho com a varredura, foi testado Hybrid × Fixed sweep e que esse foi o único contraste da família que passou por Holm. As outras comparações de caminho contra Hybrid permanecem na tabela.

Na correção 5, a descrição curta de `search_for_target` pode dizer que a ferramenta aplica o modo de percepção ativo aos quadros amostrados durante a busca em yaw.

## Rubrica IEEE para o pré-check

| Critério | Rodada 2 | Rodada 3 | Justificativa |
| --- | ---: | ---: | --- |
| Originalidade | 7 | 7 | Table I situa o agente e a cascata. O diferencial avaliado é a execução em malha fechada nas condições declaradas (`sections/related_work.tex:131–163`). |
| Relevância | 8 | 8 | A tarefa com vítimas e pedestres delimita a aplicação de busca. A saturação informa a escolha do desfecho em avaliações futuras (`sections/discussion.tex:4–22`). |
| Rigor metodológico | 7 | 7 | Condições, controles e limites da análise estão descritos. A definição operacional de elegibilidade e o alcance do pareamento ainda pedem precisão (`sections/methodology.tex:224–279`). |
| Resultados | 8 | 8 | Dispersão, estimativas e IC conferem. O Abstract e a Conclusion agora identificam o contraste correto após Holm (`root.tex:92–95`, `sections/conclusion.tex:12–15`). |
| Reprodutibilidade | 7 | 7 | CSVs, manifests e código sustentam a reconstrução dos resultados. Os parâmetros efetivos de amostragem carecem de registro por missão e os quadros da campanha estão no checkout local (`sections/methodology.tex:284–292`). |
| Apresentação | 7 | 8 | Tabelas e texto distinguem tentativas de planejamento e visão, denominadores e relógios. As ambiguidades restantes são localizadas (`sections/results.tex:17–28,57–75,167–178`). |

**Média 7,5/10. Revisão menor.** Os ajustes remanescentes cabem na redação com as evidências disponíveis.

Veredito: aprovado com ajustes
