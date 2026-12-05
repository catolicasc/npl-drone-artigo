# Review simulado IEEE/ICUAS — manuscrito em 2026-12-05 (8 páginas, commit `e765391`)

Agente: `revisor-par`. Rubrica IEEE fixa. O parecer foi formado antes da
leitura do parecer anterior (`antigravity-manuscrito-128-2026-12-04.md`), e
cruzado contra `results/c02_deslizamento/resumo.csv`, `plano_c02.csv`,
`reescoragem_y.csv` e o `protocolo.md` da campanha.

**Nota global hoje: 5,3/10 — revisão maior. Risco estimado de rejeição ou
revisão maior no ICUAS: 80–85 %.**

**Nota da versão honesta sem nenhum experimento novo: 7,2/10 — revisão menor,
candidata legítima. Risco estimado: 35–45 %.**

---

## 0. Achado que domina o parecer: a Emenda 2 existe, está coletada, refuta a H3, e o manuscrito não a menciona

Verificado de forma independente nos CSVs e no manuscrito.

| Braço | SR | Pontos da grade | TTD verdadeira | Missão | FP/missão |
| --- | --- | --- | --- | --- | --- |
| `varredura_fixa` (pré-emenda, **é o que está no artigo**) | 0/12 | 3,9 de 24 | — | 22,2 s | 1,00 |
| `varredura_fixa[emenda2]` (**não está no artigo**) | **12/12** | 24 de 24 | 31,8 s | 52,9 s | 11,00 ± 2,63 |
| `hibrido` | 12/12 | — | 25,9 s | 36,4 s | 0,00 |

`plano_c02.csv`, última linha:

```
H3e2,confirmatoria_emenda2,H3e2 (Emenda 2): SR(hibrido) > SR(varredura_fixa[emenda2]),
sr,hibrido,varredura_fixa[emenda2],maior,,12,,1.0000,...,McNemar exato (maior),True,1.0000,1.0000,1
```

H3e2 é **confirmatória e pré-registrada** em família própria (k=1), declarada
antes da primeira missão pós-emenda justamente para não retroajustar a família
congelada. Resultado: **p = 1,0000, não demonstrada.**

O `protocolo.md` §8 já contém a frase que o artigo deveria conter: *"Por isso
SR(`varredura_fixa`) = 0/12 mede essa regra de parada, não que uma varredura
fixa não ache a vítima."* As 12 runs pré-emenda pararam todas no primeiro anel
a 3 m, confirmando um pedestre, 11 das 12 sem vítima no quadro.

Estado do manuscrito, verificado por grep:

- `grep -rinE 'emenda2|H3e2|Amendment~?2|Amendments' root.tex sections/` → **nenhuma ocorrência**
- `sections/appendix.tex:92` → `\caption{Errata 1--7 and Amendment 1 ...}`
- `sections/methodology.tex:120-121` → *"Seven dated errata and one amendment followed"*
- `root.tex:101-102`, `introduction.tex:57`, Tabela II, Tabela III,
  `results.tex:96-97`, `discussion.tex`, `conclusion.tex:11` → varredura fixa
  em 0/12, H3 suportada com p_Holm = 0,0010

As duas linhas do apêndice não são omissão: são **afirmações positivamente
falsas** num apêndice de reprodutibilidade que declara uma emenda onde há duas,
e a segunda é a que contraria o resultado reportado.

A pergunta que expõe isso é trivial e qualquer revisor atento a faz: *"mesmo
detector, mesma política 'any person' — por que a varredura fixa tira 0/12 se o
`yolo_only` tirou 4/12?"*

**Contrapartida importante: o resultado da Emenda 2 é melhor do que o que ele
substitui.** "O agente não é melhor em achar; é melhor em não errar" — 12/12 vs
12/12 em SR, 0 vs 11 FP por missão, 36 s vs 53 s, 5 tool calls vs 24 waypoints.
Essa afirmação é imune ao ataque de homem de palha, mede carga do operador (o
que importa em SAR) e é mais interessante que 12/12 vs 0/12.

---

## 1. Demonstrado vs. prometido

| Demonstrado (com dado, tabela, N) | Prometido (sem dado, ou com dado que não sustenta) |
| --- | --- |
| **Redução de 4× nas chamadas de visão**: 2,92 vs 11,83, pareado por seed, exato, p_Holm = 0,0039 (H1b). Imune às três questões abertas. | **"Closed-Loop"** (título, abstract, contribuição i): 12/12 missões Hybrid com as mesmas cinco tool calls; replanejamento nunca exercitado. Admitido no corpo, não no título nem no abstract. |
| **Hybrid 12/12 com 0 FP**, IoU por instância ≥ 0,5 contra a bbox do anotador, Wilson [76, 100]. | **"UAV Person Search"**: busca espacial não ocorreu; decolagem, yaw, pouso. Os 160×120 m e o raio de 40 m não foram percorridos. |
| **Diagnóstico do critério do piloto**: 48/48 saturado; reprojeção pontuou 24/48 e só 1/24 caixa a ≤ 3 m de vítima, cobrindo um pedestre. Resultado negativo publicado. | **Mecanismo ("o VLM veta caixas erradas")**: contestado por `reescoragem_y.csv` e contradito pela própria legenda da Fig. 3. Sobrevive em `introduction.tex:58` (contribuição iii), `discussion.tex:21-22`, `conclusion.tex:12-13`. |
| **Detector**: recall 91,5 % [89,0; 93,5] em seeds held-out vs 1,2 % do piloto, 0,019 FP/quadro, com a ressalva sim→sim declarada. | **Eficácia das guardas** (contribuição i): 0 clamps e 0 recusas em 48/48. |
| **Governança do processo**: congelamento com commit, duas famílias, Holm k=4, testes exatos, 7 erratas datadas, lista fechada de identidade por run. | **H3 (12/12 vs 0/12)**: refutada por H3e2 (12/12 vs 12/12, p = 1,0000), não reportada. |
| **Fidelidade aritmética**: Tabela II confere 100 % contra `resumo.csv`, inclusive dp e Wilson. | **H2 (0,00 vs 0,67 FP)**: correta, mas quase definicional — `yolo_only` confirma qualquer pessoa por política, com 10 pedestres e vítimas a 18–35 m. |
| **Fig. 3**: caixas do anotador casam com as do detector em 1–2 px nas cinco. Validade de medição. | **H1a (12/12 vs 3/12)**: `reescoragem_y.csv` mostra 10 confirmações do `vlm_only`, 3 como veio, **5 passando com y/10**, fator 9,0–10,4 em 6 de 7; limite superior 8/12. O 3/12 é provável artefato de serialização de coordenada no nosso harness. |

---

## 2. Notas por dimensão (estado de hoje)

| Critério | Nota | Justificativa |
| --- | :---: | --- |
| **Originalidade** | **5** | Lacuna explícita e Tabela I de 14 sistemas 2025–2026 valeriam 7–8. O artigo não alega que a cascata é nova (disclaima em `related_work.tex:66-70`). Mas o diferenciador declarado — "medição pré-registrada em malha fechada" — não foi entregue: a malha não fechou de forma adaptativa e a medição é a parte sob ataque. |
| **Relevância** | **8** | Pergunta certa para o venue: vale a pena o passo de confirmação por VLM, e quanto custa. Plataforma e tarefa são do público do ICUAS. Perde 2 porque a tarefa executada (hover + yaw, sem obstáculos, sem voo real) estreita a transferência. |
| **Rigor metodológico** | **4** | A governança isolada valeria 9. Mas: política "any person" torna H2 e H3 comparações contra baselines que não avaliam postura; o baseline para na primeira detecção (não dito no artigo); 0/48 guardas acionadas; `methodology.tex:112` afirma "a seed shares one simulator boot" e a mesma seção, 6 linhas abaixo, descreve 26 reexecuções. |
| **Resultados** | **3** | Métricas definidas, dispersão, Wilson, bootstrap, censura tratada, resultado negativo discutido valeriam 8–9. Cai para 3 por um motivo: **H3 é reportada como suportada enquanto a H3e2 pré-registrada, com dados em mão, dá p = 1,0000 e não aparece**; e H1a é vendida como achado de SR quando o denominador do baseline é provável artefato de formatação. Dos quatro testes confirmatórios, **um** (H1b) é limpo. |
| **Reprodutibilidade** | **6** | Apêndice acima da média: sha256 dos pesos, versões exatas, comandos que regeneram as tabelas, as 26 exclusões íntegras, seeds, base de tempo. Penalizado por: nenhuma URL pública (`introduction.tex:26` promete "the project repository" sem link, em venue sem double-blind); caminhos para repos privados; VLM hospedado não determinístico; apêndice incompleto e incorreto sobre as emendas. |
| **Apresentação** | **6** | 8 páginas exatas, 0 erros, 0 citações indefinidas, 4 figuras, 5 tabelas legíveis, limitações honestas. Penalizado por: título e abstract prometendo "Closed-Loop"; **o artigo contradiz a si mesmo sobre o mecanismo** (removido do abstract, vivo em três lugares); a legenda da Fig. 3 derruba a tese do próprio artigo e o texto não resolve. |

**Média: 5,3/10. Recomendação: revisão maior. Na janela atual, não submeter.**

---

## 3. Hoje vs. versão honesta máxima (zero voo novo)

| Critério | Hoje | Honesta | O que move |
| --- | :---: | :---: | --- |
| Originalidade | 5 | **6** | Título e contribuições alinhados ao medido; precisão-a-SR-igual é mais original que 12/12 vs 0/12. |
| Relevância | 8 | **8** | Não muda. |
| Rigor | 4 | **6** | Reportar Emenda 2, regra de parada e artefato y/10 converte três confundimentos escondidos em três limitações declaradas e quantificadas. |
| Resultados | 3 | **7** | A Emenda 2 já está coletada. Reportá-la não é experimento novo, é abrir o CSV. |
| Reprodutibilidade | 6 | **8** | Emenda 2 no apêndice, URL pública, corrigir "one boot per seed". |
| Apresentação | 6 | **8** | Consistência do mecanismo (custo zero de linha), título sem "Closed-Loop", w/h como limitação nomeada. |
| **Média** | **5,3** | **7,2** | |

Toda a diferença está em reportar dados que já existem. **O problema não é de
experimento; é de redação sobre experimentos já feitos.**

---

## 4. Must-fix, ordenados por quanto movem a nota

A folga é **zero linha** (o artigo está exatamente no teto). Cada item vem com
de onde tirar o espaço.

**Reservatórios de espaço identificados:**
- Material do piloto c01 (`methodology.tex:128-137` + `results.tex:8-16` +
  `discussion.tex:4-15`) = ~30 linhas para uma lição metodológica. Comprimido a
  8–10 linhas libera **~20 linhas ≈ 2/3 de coluna**, que paga MF-A, MF-B e MF-E
  juntos.
- Tabela I: 4 linhas (SELP, Safety Chip, LLM code judge, Maletić) + 2 notas.
- `related_work.tex:58-66`: 9 linhas em endoscopia e placas; vale 5.
- Tabela VI do apêndice (26 exclusões, 27 linhas) → 2 linhas + remissão ao repo.
- `conclusion.tex:9-13` repete números de Resultados e Discussão: 4–5 linhas.

### MF-A. Reportar a Emenda 2 e a H3e2 — Δ ≈ +1,3 na média. Custo ≈ 10 linhas. BLOQUEANTE ABSOLUTO.

Uma linha em Tabela II (`varredura_fixa[emenda2]`: 12/12 [76, 100], FP 11,00 ±
2,63, TTD 31,8 ± 7,4, missão 52,9 ± 1,1, 24/24 pontos), uma linha em Tabela III
(H3e2, 12/12 vs 12/12, p = 1,0000, família k=1), 4–5 linhas em Resultados, 3 em
Discussão. Corrigir `methodology.tex:120` e a Tabela V do apêndice para
"Errata 1–7 and Amendments 1–2".

O texto a escrever é o do próprio protocolo: o 0/12 mede a regra de parada, não
a varredura. Nova tese: **com a grade inteira a varredura acha a vítima em
12/12, 6 s mais devagar, ao preço de 11 confirmações falsas por missão; o
Hybrid empata em sucesso e faz 0.**

É integridade de reporte, não ênfase.

### MF-B. Reportar o artefato y/10 do `vlm_only` — Δ ≈ +0,5. Custo ≈ 8–10 linhas.

`reescoragem_y.csv` já traz tudo. O resultado pré-registrado continua sendo o
"como veio" (e a não inferioridade H1a sobrevive literalmente a 8/12), mas a
frase *"VLM-only errs in deciding what it found"* (`discussion.tex:17-18`) é
factualmente falsa: o VLM acertou a pessoa e errou a serialização da coordenada.

### MF-C. Mecanismo consistente — e na direção certa — Δ ≈ +0,3. Custo ≈ 0 linha.

A remoção do abstract esqueceu três lugares, e o pior não é nenhum dos dois
óbvios: é **`introduction.tex:58`, a contribuição (iii)**.

Mais grave: **a direção está invertida.** O contraste com salto grande é Hybrid
vs VLM-only, que isola a contribuição do **detector**, não a do VLM. O que os
dados sugerem é que *o detector ancora a referência espacial do VLM* — YOLO
entrega a geometria da caixa, o VLM só escolhe `box_id`, e é por isso que o
Hybrid é imune ao erro de coordenada. Mecanismo mais crível, mais útil e
consistente com as três questões abertas.

### MF-D. Título e abstract honestos quanto a "Closed-Loop" — Δ ≈ +0,3. Custo = 0 linha.

Sugestão: *"Detector-to-VLM Confirmation for UAV Victim Search in a Simulated
Landslide: A Pre-Registered Comparison of Four Perception Conditions"*.

### MF-E. Confundimento w/h como limitação nomeada — Δ ≈ +0,2. Custo ≈ 3 linhas.

A legenda da Fig. 3 diz que ali uma regra geométrica separaria as classes
(3,03/4,12 vs 0,37/0,54/0,82); `methodology.tex:90-91` diz que a regra
geométrica deu 55,3 % de recall. Como está, **a figura escolhida para ilustrar
a seleção pelo VLM é o melhor argumento contra a necessidade do VLM.** Declare
que um filtro `w/h` ou um YOLO de 2 classes é o baseline de custo ~0 ms que
falta, e que estes dados não o descartam.

### MF-F. "One boot per seed" e URL pública — Δ ≈ +0,2. Custo ≈ 2 linhas.

A contradição do boot é detectável **só pelo texto**, sem dados — custa
confiança desproporcional ao tamanho.

---

## 5. Onde o artigo é mais forte do que o autor parece achar

1. **H1b é o resultado de verdade e está enterrado.** 2,92 vs 11,83 chamadas de
   visão, pareado, exato, p_Holm = 0,0039, pré-registrado — e **imune às três
   questões abertas**: o bug y/10 não toca contagem de chamadas, a política
   "any person" não toca, a ausência de busca espacial não toca. "A cascata
   corta 4× as consultas ao VLM sem custo de sucesso" é a resposta de
   engenharia que a comunidade quer, e hoje aparece como "H1b" entre dois
   testes contaminados. Devia ser a manchete do abstract.

2. **O resultado negativo do c01 é contribuição, e está tratado como vergonha.**
   48 missões em que o critério saturou, repontuadas offline mostrando que o
   critério creditava a pessoa errada, com diagnóstico e correção — mais raro e
   mais útil que a maioria dos resultados positivos desta literatura. Papers de
   critério de medição são bem recebidos no ICUAS.

3. **A governança do processo é de primeira linha e está no apêndice como
   mobília.** O detalhe mais impressionante: família k=1 pré-declarada para a
   Emenda 2 justamente para não retroajustar a família congelada depois de ver
   o resultado. A ironia é que esse aparato foi construído para proteger a H3e2
   e ela foi omitida.

4. **A Emenda 2, reportada, é um resultado melhor do que o que ela derruba.**
   Está-se trocando um resultado robusto por um frágil.

5. **O design estacionário é um controle, não só um defeito.** Para um estudo de
   *confirmação*, manter hover em standoff fixo mantém a geometria de vista
   constante entre condições, isolando o fator percepção. O problema é o
   enquadramento, não o experimento. Reenquadrado como "confirmação
   detector→VLM sob ponto de vista pareado", o desenho estacionário vira
   virtude — bem mais barato de consertar do que o parecer anterior sugere.

6. **A Fig. 3 carrega evidência de validade de medição** mencionada de passagem:
   as caixas do anotador casam com as do detector em 1–2 px nas cinco. Sustenta
   o critério por instância contra a objeção óbvia.

---

## 6. Concordâncias e discordâncias com o parecer anterior

**Concorda, com verificação independente:**
- **MF-1 (y/10)**: confirmado em `reescoragem_y.csv`. Decisivo. Chegou nisso
  antes de ler o parecer.
- **MF-2 (baselines espantalho)**: concorda e **escala** — deixou de ser
  hipótese, foi medido e refuta a H3. Mas **o diagnóstico de altitude está
  parcialmente errado**: "3 m contra 5 m" não é o confundimento principal,
  porque a grade inteira passa por 3, 6 **e** 9 m e enquadra os 5 m dos
  agentes. A assimetria real é a **regra de parada**, e o próprio protocolo já
  diz isso.
- **MF-5 (boot por seed)** e **MF-7 (URL ausente)**: concorda, ambos baratos.

**Discorda ou considera exagerado:**
- **Originalidade 4/10 é injusta.** O artigo não reivindica a cascata como
  nova; disclaima explicitamente citando CloudTrack e Shrinking POMCP.
  Penalizar por uma alegação que o texto não faz é cobrar duas vezes. 5–6.
- **MF-4 está obsoleto.** A frase sobre "a única cascata publicada" não existe
  mais. Não gastar linha reconsertando.
- **MF-6 (Fig. 1 arquiteturalmente errada) é should-fix, não must-fix.** A
  legenda atual já descreve as guardas como pré-condições por ferramenta. YOLO
  dentro da caixa do Isaac Sim é imprecisão de rótulo.
- **MF-3 (busca estacionária): diagnóstico certo, severidade dramática.** Defeito
  de framing, não de desenho.
- **MF-8**: discrepância a conferir na fonte — o texto atual
  (`related_work.tex:61`) diz precisão de **−0,7** a +1,7 pp; a auditoria
  anterior registrou **−3,6** a +1,7 contra a Tabela 2 de arXiv:2512.12492. Um
  dos dois é erro de transcrição. (Nota do orquestrador: o valor −0,7 foi
  aplicado em 2026-12-05 pelo agente `bibliotecario` após checagem na fonte,
  que considerou −3,6 incorreto. Vale uma terceira leitura.)
- **MF-9**: concorda que contar os vetos é a melhor evidência positiva
  disponível (35 chamadas de visão = 12 confirmações + 19 abstenções + 4
  rejeições explícitas), mas **não enfraquecer** `discussion.tex:23-24` — "o
  veto é inferido da precisão, não contado" é das coisas mais honestas do
  manuscrito. Adicionar a contagem, manter a ressalva.

---

## 7. Risco de rejeição

**Como está: 80–85 % de rejeição ou revisão maior.** Dois tiros independentes:

1. **A pergunta sobre o baseline é inevitável e letal.** A resposta honesta
   está no protocolo, não no artigo. Quando aparecer na rebuttal, o revisor lê
   como baseline desenhado para perder — e o Comitê não tem como verificar que
   não foi.
2. **Título e abstract prometem o que o corpo nega duas vezes.** Não lê como
   overclaim deliberado; lê como artigo que não sabe o que mediu.

Terceiro risco, menor em probabilidade e maior em consequência: se um revisor
achar o repositório e encontrar `varredura_fixa[emenda2]` com 12/12 e H3e2 com
p = 1,0000 ao lado de um artigo que declara "Amendment 1" no singular, o
problema deixa de ser científico.

**Com MF-A a MF-D feitos: 35–45 % de rejeição — candidato legítimo.**

---

## 8. Should-fix

1. `results.tex:109-110`: 8,17 e 5,08 chamadas com exatamente 5 passos em 12/12
   missões pede uma frase sobre retries HTTP; sem ela o leitor tropeça nos
   decimais.
2. Tabela I, linha MissionAgent: `CL: \checkmark^{e}` ao lado de `\circ` para
   PEACE e WareFly-VLA é padrão duplo quando a própria nota (e) diz que o
   replanejamento não foi exercitado. Usar `\circ^{e}`. E "96 sim. missions"
   soma 48 missões de um piloto declarado saturado — reportar "48 + 48".
3. Reportar o deslocamento horizontal máximo por condição (≤ 0,14 m em 47/48).
   1 linha, compra credibilidade desproporcional.
4. `methodology.tex:77-79`: a instrução é citada em inglês; os manifests a têm
   em português. Uma oração resolve, e comportamento de VLM varia com idioma.
5. Apêndice: declarar que os 12 manifests da `varredura_fixa` carregam prosa
   legada incorreta em `resumo_agente` (#127) e que nenhum campo de prosa entra
   em SR/FP/TTD.
6. `conclusion.tex` repete números de Resultados e Discussão: 4–5 linhas de
   redundância — mais espaço para MF-A.

---

## 9. Trabalhos relacionados ausentes

| Trabalho | Por que importa | Posicionamento |
| --- | --- | --- |
| **FlySearch** (Pardyl et al., NeurIPS 2025 D&B) | Benchmark público de busca aérea ativa com VLM em UE5, com o achado de que VLMs **falham em formar estratégias de exploração**, mesmo após fine-tune GRPO. Ausente do `ref.bib`. | Dupla serventia, nenhuma opcional: justifica por que a exploração espacial não foi exercitada (o SOTA também não consegue), e é a alternativa pública ao cenário próprio. **Maior retorno bibliográfico do manuscrito** — transforma a questão 3 de fraqueza em posicionamento. |
| **CloudTrack** (Blei et al., ICRA 2025) | Cascata detector→crop→verificador VLM contra descrição textual de vítima, em UAV SAR, embarcado. | Já citado. Promover a uma linha da Tabela I: é o mais próximo em tarefa+cascata, e sua ausência da tabela estando no texto parece seletiva. |
| **QuadAgent** (arXiv 2026) | Ataca o bloqueio de tools síncronas em laço ReAct de quadrotor — exatamente a limitação do `search_for_target`, que encapsula a varredura inteira numa chamada síncrona. | Ausente. Explica por que a malha não fechou de forma adaptativa: não é falta de inteligência do VLM, é granularidade da tool. Converte defeito em observação de projeto. |

---

## 10. Perguntas ao autor

1. Por que a Emenda 2 e a H3e2 não estão no manuscrito, se a reagregação com o
   braço foi comitada antes da versão atual? Escopo, espaço, ou escapou?
2. Como "one amendment" / "Errata 1–7 and Amendment 1" se mantém com a Emenda 2
   vigente desde 2026-12-05T00:00?
3. Com `varredura_fixa[emenda2]` em 12/12, qual é a afirmação central? Se é
   precisão a sucesso igual (0 vs 11 FP/missão), ela está mais forte que a
   atual — por que não é a tese?
4. Em `reescoragem_y.csv`, 6 de 7 falhas do `vlm_only` têm fator y de 9,0–10,4.
   Isso é padrão, não ruído. O `vlm_only` é baseline do método ou do formato de
   prompt?
5. A legenda da Fig. 3 diz que w/h separaria as classes; `methodology.tex:90`
   diz 55,3 % de recall para a regra geométrica. Qual é a reconciliação, e por
   que não há braço com filtro w/h ou YOLO de 2 classes?
6. "A seed shares one simulator boot" sobrevive às 26 reexecuções descritas 6
   linhas abaixo?
7. Haverá URL pública antes da submissão? Sem ela o apêndice é inauditável e o
   venue não é anonimizado.

---

## 11. Experimentos que mudariam a nota

Os três primeiros não são experimentos — são leituras de arquivo.

1. **[custo zero, já coletado] Reportar `varredura_fixa[emenda2]`** e a H3e2
   como família k=1. Move Resultados de 3 para ~7.
   Fonte: `results/c02_deslizamento/resumo.csv`, `plano_c02.csv`.
2. **[custo zero, já coletado] Reportar a reescoragem y/10** como análise
   exploratória secundária declarada, com o limite superior de 8/12 e a
   sensibilidade de H1a. Fonte: `reescoragem_y.csv`.
3. **[custo zero, quadros já capturados] Contar os vetos do Hybrid**: chamadas
   de visão por desfecho (confirmação / abstenção / rejeição explícita por
   postura) e, nos quadros de confirmação, `n_cand` e o `box_id` escolhido.
   Converte "o veto é inferido" em "o veto é contado". Exige extrair os campos
   no agregador para manter a regra de proveniência.
4. **[~2 h] Braço `yolo_only` + filtro `w/h`**, 12 seeds, mesmo detector, mesma
   grade, mesmo critério. É **o** baseline que falta: fecha a questão de o VLM
   ser necessário para a decisão de postura. Família própria k=1,
   pré-declarada. Sem ele a H2 fica permanentemente atacável.
5. **[~2 h] Braço `vlm_only` com escala inteira `[0,1000]`** no prompt, 12
   seeds. Torna a H1a um resultado sobre percepção em vez de sobre serialização.
6. **[~4 h] Braço de perturbação** que force replanejamento: vítima fora do FOV
   inicial, ou vento/falha de setpoint que acione clamp. É o único que compra
   de volta a palavra "Closed-Loop" no título, e o único opcional para esta
   submissão desde que o título mude.
7. **[zero voo] Ablação do salto c01→c02**: repontuar o c01 com o critério por
   instância usando o GT que existir. Não isola o detector, mas separa critério
   de cenário; hoje `discussion.tex:12-13` admite que três coisas mudaram
   juntas.

Itens 1–3 levam a média de 5,3 para ~7,2 sem ligar o simulador. Itens 4–5
levariam para ~7,8 com meio dia de campanha.

---

## Verificação independente feita pelo orquestrador

Confirmado antes de repassar o parecer:

```
results/c02_deslizamento/resumo.csv
  varredura_fixa[emenda2]  n=12 sucessos=12 sr=1.0000 [0.7575, 1.0000]
  grade_pontos_percorridos 24.0000 ± 0.0000
  falsos_positivos         11.0000 ± 2.6285
  t_missao_s               52.9258 ± 1.1397
  ttd_verdadeira_s         31.8242 ± 7.4234
  varredura_fixa (no artigo) n=12 sucessos=0 sr=0.0000 passos 3.9167

plano_c02.csv
  H3e2  confirmatoria_emenda2  McNemar exato (maior)  p=1.0000  p_aj=1.0000  k=1

grep -rinE 'emenda2|H3e2|Amendment~?2|Amendments' root.tex sections/  ->  nenhuma ocorrência
sections/appendix.tex:92   \caption{Errata 1--7 and Amendment 1 ...}
sections/methodology.tex:120  "Seven dated errata and one amendment followed"
```
