# Review simulado — MissionAgent: Closed-Loop VLM Tool-Calling for UAV Person Search in a Simulated Landslide (2026-12-03)  [modo: review — pré-check de submissão, issue #90]

Revisor 2 (ICRA/IROS/ICUAS). Alvo: `root.pdf` de 6 páginas no worktree `agent-ab09c6f200b91a01d` (commit `9d5944e`, merge de `exec/sonnet-rodada-final-88`). Números conferidos contra `results/c01_deslizamento/{resumo,contrastes,resumo_projecao,vlm,runs}.csv`. Pareceres anteriores lidos: `codex-results-c01-rodada4`, `matriz-evidencias`, `antigravity-manuscrito`, `comparacao-pdf-inicial`. A `tabela-comparativa.md` da skill `estado-da-arte` ainda é o modelo (3 linhas, "preencher após campanha"); o posicionamento real está na Table I do artigo (16 sistemas), que é o que avaliei.

## Conferência numérica

Todos os valores da Table II (TTD, tempo, caminho, tentativas, visão), dos contrastes (4,62 s [1,58; 8,12]; 7,11 s [1,68; 12,91]; 7,15 s [2,16; 12,45]; +2,90 m [2,02; 3,85], p_Holm = 0,015; p_Holm mínimo restante 0,226), da Table III (0/7/5; 1/12; 0/12; 1/24 [1–20 %]; 9,2 m; 11,9 m; truncadas 1/3/2; 1/19; 2/36) e das duas reexecuções (runs 011_3 e 022_6 → 049_3 e 050_6) batem com os CSVs. Duas exceções, sem erro aparente mas sem fonte nos CSVs entregues: as medianas/p95 de latência agrupadas (1,6–2,7 s / 5,3–8,6 s; `vlm.csv` só traz média por missão) e o "0,17 m de takeoff" (coerente com `drone_x,drone_y` em `repontuacao_projecao.csv`, mas não há coluna agregada). Encaminhar à skill `revisar-artigo` para gerar esses dois números por script.

## O que o artigo demonstra vs. promete

| Demonstrado (com dado) | Prometido (sem dado) |
| --- | --- |
| 48 missões válidas, 4 condições × 12 seeds, com manifests (Table II, `runs.csv`) | "Closed-loop" com replanejamento: as 36 missões-agente usaram exatamente os mesmos 5 tool calls (Results, l. 51–54); nenhum resultado de tool alterou a decisão seguinte |
| SR = 12/12 em todas as condições, Wilson 76–100 % (Table II) | "Person search": as poses de confirmação ficaram a ≤ 0,17 m horizontais do ponto de decolagem (Results, l. 41–43) — nenhuma missão se deslocou antes de confirmar; a "busca" foi uma rotação de yaw no local |
| Custos: 7,2 vs 8,3 tentativas HTTP, 2,2 vs 3,2 de visão; TTD/tempo com IC bootstrap pareado e Holm (Table II, Results l. 46–67) | Memória de missão, guardas de segurança (clamp/abort) e `safe_abort`: nenhuma interceptação registrada ("guard effectiveness was not quantified", III-F) |
| Reprojeção offline de 24/48 caixas; 1/24 ≤ 3 m; a única caixa cobre um pedestre (Table III, Fig. 2) | H1 (não-inferioridade + menos chamadas), H2 (falsos positivos), H3 (SR > varredura): nenhuma avaliada — H1 "aberta", H2/H3 "não avaliáveis" (Discussion, l. 35–40) |
| Latência de VLM hospedado: medianas 1,6–2,7 s, p95 5,3–8,6 s (Results, l. 64–67) | Validade da reprojeção: erro de projeção não calibrado contra nenhuma pose conhecida; o erro médio de 9–12 m até a vítima mais próxima pode ser erro do método, não do agente (III-E, Discussion l. 22–25) |
| Table I com 16 sistemas e critérios declarados (Related Work) | Diferença defensável vs. Patrol Agent/PEACE/CloudTrack: o próprio texto admite "the hybrid cascade itself is not new" (Related Work, l. 74); o que seria novo (a medição) não discriminou nada |

## Notas

| Critério | Nota | Justificativa (seção/linha) |
| --- | --- | --- |
| Originalidade | 6 | Table I é o ponto forte: 16 sistemas, colunas explícitas, notas de rodapé honestas. Mas a lacuna declarada ("closed-loop measurement of detector-only, VLM-only, and hybrid perception against a fixed-sweep baseline", Related Work l. 74–78) é preenchida com uma medição que não separa condições; a arquitetura é, por admissão, uma cascata conhecida com tool-calling (Agentic UAVs [18], PEACE [19], Patrol Agent [21]). Faltam CloudTrack (2024/25, detector OV + VLM confirmando descrição textual para UAV) e FlySearch (NeurIPS 2025 D&B, VLM buscando pessoas perdidas em drone simulado), ambos mais próximos da contribuição (ii) do que vários itens da tabela. |
| Relevância | 8 | Busca de pessoas em deslizamento com UAV é problema real e bem motivado (Intro, l. 1–23; cenário III-B). Desconto porque a tarefa como executada (confirmar em ≤ 0,17 m do takeoff, vítima garantida dentro do raio de 15 m em todas as seeds, III-B l. 59–60) não representa busca e rescue: o resultado tem pouca transferência para o problema que motiva o artigo. |
| Rigor metodológico | 5 | Há protocolo pré-registrado com hipóteses, N, seeds, baseline, deadline, regra de invalidade, família de Holm e seção de limitações (III-C, III-D, III-F) — isso é acima da média da área. Porém o desenho contém falhas que eram previsíveis antes da campanha: (a) critério de 15 m com vítima a 6,5–12,3 m do takeoff em toda seed torna o sucesso trivial; (b) 10 pedestres não-alvo com scorer que "does not identify which person triggered the confirmation" (III-D l. 68–70) torna o ramo de falso positivo "unreachable" — H2 morre no desenho; (c) as condições diferem na semântica de "confirmado" (pessoa deitada conforme descrição vs. qualquer detecção ≥ 0,5; Discussion l. 40–43), logo os contrastes de TTD/custo comparam tarefas diferentes; (d) movimento de pedestres não pareado entre condições (III-B l. 57–58) e parâmetros de amostragem do VLM não registrados (III-F). A reprojeção (III-E) é post hoc, cobre 50 % das confirmações e zero das duas condições com VLM, e seu erro nunca foi calibrado. |
| Resultados | 5 | Métricas definidas, dispersão, IC bootstrap, Wilcoxon/Fisher, Holm, figura legível, resultado negativo discutido (Results, Discussion) — tudo o que a rubrica pede está lá, e os números conferem com os CSVs. A nota é baixa porque nenhuma das métricas responde à pergunta do artigo: SR saturou, H1–H3 ficaram abertas, e o único contraste que sobrevive a Holm (+2,90 m de caminho vs. varredura) é um artefato de perfis de decolagem distintos (Results l. 54–58). O "1/24" não pode ser atribuído a condição alguma (Hybrid e VLM-only têm 0 caixas pontuáveis) nem separado do erro do próprio projetor. |
| Reprodutibilidade | 5 | Versões (Isaac 6.2, PX4 1.14.4, YOLOv8n, Gemini 2.5 Flash), seeds, limites e budget estão no texto (III-B, III-C). Mas o rodapé 1 cita "the project repository" sem URL (Intro, l. 25–27; a memória do projeto indica repositório privado); manifests, CSVs e scripts de agregação não são disponibilizados; o VLM é um serviço hospedado sem versão datada nem temperatura/top-p; duas missões foram substituídas por 503 sem registro público do manifest original. Sem repositório e dados públicos, ninguém regenera a Table II. |
| Apresentação | 7 | Estrutura IEEE completa em 6 páginas, texto direto, tabelas e figuras referenciadas, Table I bem construída. Problemas: o abstract é uma lista de números sem frase-tese (root.tex, Abstract); o título promete "Closed-Loop" e "Person Search" que o corpo nega (nenhum replanejamento, nenhuma pessoa identificada); Fig. 1 ocupa 4,6 cm para mostrar caixas genéricas; as notas de rodapé da Table I ocupam mais espaço que a legenda; a Table III tem colunas "Ambig." com tripla "a/b/c" que exige reler a legenda; falta uma figura do cenário/trajetória que mostre ao leitor que o drone não saiu do lugar. |

**Média:** 6,0/10 — **Recomendação:** revisão maior. Para ICRA/IROS, na prática, rejeição com incentivo a ressubmeter: dois critérios em 5 e o achado central não sustenta as contribuições (i) e (ii).

## O achado central: resultado publicável ou experimento falho?

Posição adversarial, com justificativa:

1. **É um experimento falho, relatado com honestidade.** A saturação não é um achado empírico sobre agentes VLM; é consequência direta de três decisões de desenho conhecidas antes da campanha: vítima dentro do raio em toda seed (III-B l. 59–60), scorer que aceita qualquer pessoa com 10 pedestres em cena (III-D l. 68–72) e tarefa que termina na primeira confirmação. O artigo afirma que "the contrast is the central result of this campaign" (Discussion l. 12). Não é: o contraste 100 % × 1/24 compara um critério trivialmente satisfeito com um critério não validado. Nenhum dos dois mede busca de pessoa.
2. **O 1/24 não tem barra de erro metodológica.** O projetor assume drone nivelado, alinhamento PX4–Isaac e pé da caixa como ponto de solo (III-E, l. 150–160). O erro médio de 9–12 m à vítima mais próxima é compatível tanto com "o agente confirmou pedestres" quanto com "o projetor erra em ~10 m". Sem calibrar a projeção em pelo menos um caso de pose e alvo conhecidos, o leitor não consegue distinguir. A Fig. 2 (caixa a 1,58 m da vítima cobrindo um pedestre em pé) sugere que o projetor funciona nesse quadro, mas é n = 1.
3. **A cobertura é assimétrica por condição.** As duas condições que definem a contribuição (Hybrid, VLM-only) têm 0 caixas pontuáveis. Logo a frase "1 of 24 scorable boxes lies within 3 m" no abstract e na Intro (l. 54–55) descreve apenas YOLO-only e varredura fixa — o leitor apressado lerá como um veredito sobre o agente híbrido.
4. **O que sobrevive como contribuição real:** (a) a demonstração de que um critério espacial por distância do drone é inadequado para busca de pessoas com não-alvos em cena, com diagnóstico das regras de associação necessárias (III-E, Discussion "Path to the second campaign"); (b) a infraestrutura (Isaac 6.2 + Pegasus + PX4 + MAVROS + agente com tools + scorer com manifests) e o protocolo pré-registrado; (c) os custos de VLM descritivos. Isso é um artigo de **lições de avaliação/resultado negativo** — material de workshop ou de seção de metodologia de um artigo maior — não um artigo de arquitetura nem de resultado para ICRA/IROS.

Veredito: **publicável como nota metodológica honesta em workshop; não publicável como resultado de "closed-loop person search" em conferência principal** até que uma campanha com alvo por instância produza pelo menos um contraste interpretável.

## Must-fix (bloqueiam aceitação)

1. **Reposicionar as contribuições para o que foi demonstrado** — reescrever abstract, contribuições (Intro l. 49–57), título e Conclusion: ou (a) o artigo é "uma auditoria do critério de sucesso em busca de pessoas simulada com agente VLM" e as contribuições (i)/(ii) viram infraestrutura + diagnóstico, ou (b) os autores executam a segunda campanha e mantêm as contribuições atuais. Hoje o título afirma "Closed-Loop" (nenhum replanejamento exercitado, Results l. 51–54) e "Person Search" (nenhum deslocamento, nenhuma pessoa identificada). — Seções: título, Abstract, I, VI — Gate: campanha c02 (protocolo-c01 revisado) ou G6 com reenquadramento.
2. **Validar a reprojeção ou substituí-la por associação verdadeira** — o Isaac Sim fornece anotadores de instância (`bounding_box_2d_tight`/segmentação por instância) que dizem exatamente qual prim humano está em cada caixa; sem isso, calibrar o projetor em ≥ 10 quadros com pose e alvo conhecidos e reportar o erro (média, p95) antes de usar 3 m como raio. Sem essa etapa, Table III e o "1/24" devem sair do abstract e da Intro. — Seções: III-E, IV (Table III), Abstract — Gate: campanha c02.
3. **Eliminar ou declarar o confundimento semântico entre condições** — Hybrid/VLM-only confirmam "pessoa deitada conforme descrição"; YOLO-only/varredura confirmam "qualquer pessoa ≥ 0,5" (Discussion l. 40–43). Os contrastes de TTD e tempo (Results l. 46–50) comparam tarefas diferentes. Ou igualar o critério (YOLO-only com classificador de postura, ou todos com o mesmo verificador final) ou retirar os contrastes entre grupos de semântica distinta da Table II/texto, mantendo-os como descritivos com aviso no caption. — Seções: III-C, III-D, IV — Gate: protocolo c02.
4. **Reprodutibilidade mínima para conferência** — URL pública (ou anonimizada) do repositório com o nó `v2_vlm_agent`, `campanha.sh`, `run_manifest.py`, scripts que regeneram `resumo.csv`/`contrastes.csv`/Table II–III, os 50 manifests, a string de versão do modelo Gemini com data, temperatura/top-p/seed quando configuráveis, e os pesos YOLO usados. — Seções: rodapé 1, III-B, III-C — Gate: G6/submissão.
5. **Redesenhar o critério de sucesso antes de qualquer campanha nova e dizê-lo como regra, não como "path"** — vítimas fora do raio inicial, alvo por instância, veredito estruturado amarrado a uma caixa (já listado em Discussion l. 27–33), pedestres com trajetória determinística por seed (hoje "not matched across conditions", III-B l. 57–58), e pose 6-DoF sincronizada. Deve constar no protocolo como pré-registro, não como sugestão. — Seções: III-C, V — Gate: protocolo c02 (`experimentos/references/protocolo-c01.md` revisado).

## Should-fix

- Abstract: começar por uma frase-tese ("Under a distance-based criterion all 48 missions succeed, but the criterion cannot distinguish victims from bystanders; we show why and what a valid criterion needs") e cortar metade dos números.
- Table I: a linha "MissionAgent (ours)" marca CL ✓^e — a nota "no replanning was exercised" merece estar na própria célula como ○, por consistência com o rigor aplicado a WareFly-VLA (○^b).
- Fig. 1: ou reduzir a 3 cm ou acrescentar o fluxo de dados real (frame → YOLO → VLM → verdict → scorer); hoje não ajuda a entender nada que o texto não diga.
- Acrescentar uma figura do cenário com posição de takeoff, vítimas, raio de 15 m e poses de confirmação das 48 missões: tornaria o argumento de saturação visual e imediato.
- Results l. 54–58: a única diferença significativa (caminho +2,90 m) é atribuída a "a different takeoff and scan profile"; se é artefato de desenho, dizer isso explicitamente ou remover do destaque.
- Latência: reportar a mediana/p95 a partir de script versionado (não aparecem nos CSVs entregues).
- Related Work: a frase "the only published cascade is Patrol Agent" (l. 52–53) é falsa à luz de CloudTrack (ver tabela abaixo).
- III-F: adicionar "a confirmação ocorreu sem deslocamento horizontal em todas as missões" como ameaça à validade, em vez de deixá-lo implícito em Results l. 41–43.
- Uniformizar "attempts"/"calls" (H1 define call = HTTP attempt; Table II usa "Att.").

## Pontos fortes

- Protocolo pré-registrado com hipóteses explícitas, regra de invalidade, família de testes declarada e correção de Holm; raro em artigos de agentes LLM para robótica.
- Honestidade: o artigo declara que SR saturou, que H1–H3 não foram avaliadas, que o 1/24 cobre um pedestre e que o replanejamento não foi exercitado. Isso é mais do que a maioria dos trabalhos da Table I faz.
- Table I com 16 sistemas e critérios operacionais (CL, tools, memória, guarda, percepção, N) é uma contribuição de posicionamento em si.
- Pipeline completo e funcional (Isaac 6.2 + Pegasus + PX4 SITL + MAVROS + agente com 14 tools + scorer por manifest + reexecução por falha de infraestrutura) — 50 missões com apenas 2 falhas de infraestrutura é um sinal de maturidade de engenharia.
- Números do texto consistentes com os CSVs em todas as entradas verificáveis.

## Trabalhos relacionados ausentes ou mal posicionados

| Trabalho (ano, venue) | Por que importa | Como o artigo se diferencia (ou não) |
| --- | --- | --- |
| CloudTrack: Scalable UAV Tracking with Cloud Semantics (Blei et al., arXiv 2409.16111, 2024, rev. 2025; código público) | Detector open-vocabulary + VLM confirmando a descrição textual do operador, para UAV, em SAR; é exatamente a cascata "detector → VLM sob demanda" com verdict amarrado ao objeto rastreado. Contradiz "the only published cascade is Patrol Agent" (Related Work l. 52–53). | MissionAgent acrescenta tool-calling e guardas, mas CloudTrack já resolve a associação caixa–veredito que o artigo lista como trabalho futuro. Precisa entrar na Table I. |
| FlySearch: Exploring how vision-language models explore (Pardyl et al., NeurIPS 2025 Datasets & Benchmarks; código público) | Benchmark de VLM controlando drone simulado para encontrar objetos descritos em LN, incluindo pessoas perdidas; mede sucesso de busca com ground truth por instância e mostra que VLMs atuais falham em estratégia de exploração. | É o benchmark que o artigo deveria ter usado ou ao menos discutido para o critério de sucesso; também explica por que a c01 "não exercitou busca". Ausente. |
| Shrinking POMCP: A Framework for Real-Time UAV Search and Rescue (arXiv 2411.12967, 2024) | Pipeline em dois estágios (detector genérico → VLM para atributos/relações) para SAR com UAV, com argumento explícito sobre limites de YOLO-World em atributos novos. | Mesma motivação da condição Hybrid; o artigo não cita. |
| QuadAgent (arXiv 2604.02786, 2026) | Agente VLM training-free para quadrotor que ataca o bloqueio do laço ReAct quando a tool de voo só retorna ao fim da trajetória — problema que `search_for_target` tem (uma tool longa que decide tudo). | Relevante para explicar por que o agente usou sempre os mesmos 5 tool calls. Ausente. |
| Agentic UAVs [18] e PEACE [19] (já citados) | Bem posicionados; mas PEACE reporta 108 prompts e Agentic UAVs reporta 91 % vs 75 % de detecção — o artigo deveria dizer que, ao contrário deles, não consegue reportar um número de detecção de pessoa. | Posicionamento ok; diferença hoje é desfavorável e deveria ser dita. |

## Perguntas ao autor

1. Em quantas das 48 missões o drone se deslocou horizontalmente > 1 m antes da confirmação? (Results l. 41–43 sugere zero.) Se zero, em que sentido o estudo é de "search"?
2. Qual é o erro do projetor (III-E) num quadro em que a pessoa detectada é uma vítima estática de pose conhecida? Foi medido?
3. Por que as vítimas foram colocadas a 6,5–12,3 m do takeoff em todas as seeds com um raio de sucesso de 15 m? Isso estava no protocolo congelado antes da campanha?
4. Na condição Hybrid, a VLM recebe a caixa YOLO ou o quadro inteiro? Se o quadro inteiro, em que a condição difere de VLM-only além do gatilho?
5. O que acontece se a instrução pede "pessoa deitada" e o VLM confirma um pedestre em pé? Há algum caso em que o VLM recusou um candidato YOLO? Quantos (seria o único dado sobre "verificação" no artigo)?
6. Gemini 2.5 Flash: versão datada, temperatura, e os 503 foram do mesmo endpoint? Os manifests das duas missões descartadas serão publicados?
7. A guarda de raio (15 m) e altitude (0,5–10 m) foi acionada alguma vez? Se não, por que aparece como contribuição (i)?

## Experimentos que mudariam a nota

Ligar ao `experimentos/references/protocolo-c01.md` revisado para c02; cada item indica a métrica que produz e o critério afetado.

1. **Associação por instância via simulador** (muda Resultados 5→7, Rigor 5→7): habilitar o anotador de instância/bbox 2D do Isaac Sim no mesmo frame da confirmação; para cada uma das 48 confirmações existentes (se os frames foram salvos com pose) ou de todas na c02, registrar `prim` da pessoa coberta pela caixa. Métricas: taxa de identificação de vítima por condição (k/12, Wilson), taxa de confirmação de pedestre, por condição. N: 12 seeds × 4 condições, mínimo; 20 seeds se quiser detectar diferença de 30 pp com poder razoável.
2. **Calibração do projetor** (muda Rigor +1): 10–20 quadros com vítima estática e pose 6-DoF sincronizada; reportar erro de projeção (média, p95) e só então justificar o raio de 3 m.
3. **Vítimas fora do raio inicial + deslocamento obrigatório** (muda Relevância e Rigor): vítima mais próxima a ≥ 25 m do takeoff, raio de sucesso 5 m à vítima identificada; métricas: SR, TTD, caminho, número de tool calls distintos, número de replanejamentos (tool result → decisão diferente). Esse é o experimento que valida "closed-loop".
4. **Mesmo critério de confirmação em todas as condições** (remove o confundimento): YOLO-only passa a exigir verificação de postura por um classificador leve, ou todas as condições passam pelo mesmo verificador final cego. Então os contrastes de TTD/custo voltam a ser interpretáveis.
5. **Cenário com pedestres vs. sem pedestres** (reabilita H2): 2 × 4 condições × 12 seeds; a diferença de falsos positivos entre condições só é mensurável no braço com não-alvos e associação por instância.
6. **Contagem de interceptações das guardas** (sustenta contribuição (i)): instrumentar `_safe_xyz`/`land`/`safe_abort` e reportar interceptações por missão; se forem zero, remover "safety" do título de contribuição ou provocar a guarda com um cenário adversarial (instrução pedindo altitude 20 m).
7. **Dois VLMs** (reprodutibilidade/robustez): repetir a c02 com um VLM local (há Inkling-2-Mini no projeto) para mostrar que o resultado não depende de um endpoint hospedado.

## Decisão e venue

- **Decisão:** revisão maior (média 6,0; dois critérios em 5). Em ICRA/IROS isso equivale a rejeição com convite a ressubmeter após a c02.
- **Venue hoje, sem nova campanha:** workshop (ex.: workshop de LLM/VLM para robótica em ICRA/IROS, ou workshop de robótica para SAR), reenquadrado como "lições de avaliação / resultado negativo" com Table I e protocolo como contribuições.
- **Venue após a c02 (itens 1, 3, 4 acima):** ICUAS como alvo realista; IROS se o braço com/sem pedestres e a contagem de guardas entrarem.
- **ICIT:** fora do perfil (o artigo é de robótica/percepção, não de tecnologia industrial).
