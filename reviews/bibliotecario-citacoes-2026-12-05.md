# Relatório de referências — validação dedicada das citações (#90) — 2026-12-05

- **Alvo:** `npl-drone-artigo` na `main`, commit `dde8b4f` (submódulo) / `5477d93` (repo pai).
- **Arquivos auditados:** `ref.bib` (49 entradas), `root.tex`, `sections/*.tex`,
  `referencias/` do repo pai, `referencias/triagem.csv`.
- **Alvo editorial:** ICUAS (IEEE, `ieeeconf`, 8 páginas, sem anonimização).
- **Método:** uma consulta por entrada à fonte primária — `doi` → Crossref
  (`api.crossref.org/works/<doi>`); `eprint` → arXiv (`export.arxiv.org/api`);
  sem DOI nem eprint → índice oficial do venue (`proceedings.mlr.press/v202`,
  `v205`, `v229`, `v305`; `iclr.cc/virtual/2023`). Nada foi inferido: todo campo
  em "Correção" veio do registro consultado.
- **Papel:** revisor. **Nenhum arquivo foi editado** além deste relatório.

---

## 0. Resumo executivo

| Métrica | Valor |
| --- | --- |
| Entradas em `ref.bib` | **49** (48 bibliográficas + 1 `@IEEEtranBSTCTL` de controle) |
| **Confirmadas** contra fonte primária | **48/48** (100%) |
| **Campos incorretos** | **2** citadas (`generating2025robot`, `vemprala2024chatgpt`) + 1 não citada (`wu2025survey`) |
| **Incompletas / normalização IEEE** | **10** (traço de página em 2, DOI em caixa baixa em 8) |
| **Não localizadas** | **0** |
| **FABRICADAS** | **0** |
| Chaves citadas (`\cite`) | 37 bibliográficas + `\bstctlcite{IEEEexample:BSTcontrol}` |
| Chaves órfãs (citadas sem entrada) | **0** |
| Chaves duplicadas | **0** |
| Entradas não citadas | **11** (sobras do estado da arte #9; não é erro) |
| BibTeX (`root.blg`) | 38 entradas usadas, 37 `\bibitem`, **0 warnings** |

**Nenhuma citação fabricada.** Os dois problemas de alta gravidade não estão
dentro do `.bib`, e sim no **Related Work**: (a) a afirmação de unicidade da
cascata em UAVs (`related_work.tex:66`) é **falsa** — confirmo a refutação do
parecer do Antigravity (MF-4); (b) faltam **5 entradas** no `.bib`
(CloudTrack, Shrinking POMCP, HERIDAL, FlySearch, QuadAgent), todas verificadas
contra fonte primária e com BibTeX pronto na secao 4.

---

## 1. O que mudou desde `bibliotecario-precheck-2026-12-03.md`

O manuscrito passou de 6 para 8 páginas no commit `46ec17f`. Mudou o seguinte:

### 1.1 As correções do relatório anterior FORAM aplicadas (reverificadas uma a uma)

| Correção pedida em 2026-12-03 | Estado em `ref.bib` hoje | Reverificação |
| --- | --- | --- |
| `liang2023code` → `@inproceedings` ICRA 2023, pp. 9493–9500 | aplicada | CR `10.1109/ICRA48891.2023.10160591` confere |
| `vemprala2024chatgpt` → `@article` IEEE Access 12:55682–55696 | aplicada | CR `10.1109/ACCESS.2024.3387941` confere (ver ressalva de autor na tabela) |
| `blpr2026robust` → `@inproceedings` MICAI 2026, Springer LNCS, `year=2026` | aplicada, U+00A0 removido | CR `10.1007/978-3-032-44179-9_28` confere (`book-chapter`, pp. 458–484) |
| `saycan`/`react`/`palme`/`rt2` → venue publicado | aplicadas | PMLR v205:287–318, ICLR 2023, PMLR v202:8469–8488, PMLR v229:2165–2183 — todas conferidas |
| `see2025point` → remover `eprint`, somar `publisher={PMLR}` | aplicada | PMLR v305:4697–4708 confere |
| `grade2023generating` → `number={2}` | aplicada | CR confere (45(2):204–232) |
| `liu2026natural` → `number={16}` | aplicada | CR confere (240(16):2375–2385) |
| `publisher={IEEE}` em entradas IEEE (guia do projeto) | **não aplicada** (escolhida a variante mínima por espaço) | continua divergente do `estilo-ieee.md:18` — ver alerta A-8 |

### 1.2 Cresceu a superfície citada: 32 → 37 chaves

As 5 chaves **recém-citadas** no commit de 8 páginas **não tinham sido
verificadas** na rodada anterior (estavam declaradas fora do escopo):

`visa2026enhanced`, `look2026then`, `multiuav2026plat`, `what2026guard`,
`generating2025robot`.

As cinco foram verificadas agora. **Quatro passam; `generating2025robot`
falha** (venue errado — é CoRL 2025, não preprint). Ou seja: o crescimento para
8 páginas introduziu o único erro de campo relevante do `.bib`.

Entradas não citadas caíram de 16 para 11.

### 1.3 Reversão explícita do Alerta 4 do relatório anterior

O relatório de 2026-12-03 concluiu, no Alerta 4, que a afirmação
*"for UAVs, the only published cascade is Patrol Agent"* **"se sustenta com os
dados verificados"**. **Essa conclusão está errada e fica aqui revogada.** Ela
foi tirada apenas do conjunto de chaves já presentes no `.bib`, sem busca por
contraexemplos fora dele. Com busca própria confirmei dois contraexemplos
publicados (secao 3.1). A afirmação em `related_work.tex:66` é **falsa**.

### 1.4 Correção de um erro do relatório anterior sobre `referencias/`

- O relatório anterior afirmou *"Não há `triagem.csv`"*. **Existe**:
  `C:\projs\msc\npl-drone-mestrado\referencias\triagem.csv`, 287 linhas, com as
  colunas do padrão (`arquivo, chave_bib, doi, status, incluido, motivo`) mais
  `arxiv, titulo, ano, venue, eixo, resumo, relacao, query, url`.
- O relatório anterior listou 4 PDFs; há **6**.
- O relatório anterior supôs que `rs_stvlm_survey.pdf` "provavelmente
  corresponde a `wu2025survey`". **Errado** — ver secao 6: `rs_stvlm_survey.pdf`
  é outro trabalho (IEEE GRSM 2026) e quem corresponde a `wu2025survey` é
  `wang2025lvlm.pdf`.

---

## 2. Tabela de status por entrada (49/49)

Legenda de status: **confirmada** | **campos incorretos** | **incompleta** |
**não localizada** | **FABRICADA**.
Fonte: CR = Crossref pelo DOI; AX = API arXiv pelo eprint; PMLR/ICLR = índice
oficial do venue. Todas as consultas foram feitas em 2026-12-05.

| # | Chave | Status | Problema | Correção (campo → valor) | Fonte verificada |
| --- | --- | --- | --- | --- | --- |
| 1 | `IEEEexample:BSTcontrol` | confirmada (n/a) | entrada de controle `@IEEEtranBSTCTL`, não é obra | — | `root.blg`: *"IEEEtran BST control entry detected"* |
| 2 | `zhang2024vlm` | confirmada | — | — | CR `10.1109/TPAMI.2024.3369699` — TPAMI 46(8):5625–5644, 2024, 4 autores na ordem |
| 3 | `sapkota2025vla` | confirmada (preprint) | sem versão publicada localizada | — | AX `2505.04769` (2025-05-07), 4 autores idênticos |
| 4 | `sautenkov2025uavvla` | confirmada | — | falta `publisher={IEEE}` (A-8) | CR `10.1109/HRI61500.2025.10974117` — HRI 2025, pp. 1588–1592, 10 autores na ordem |
| 5 | `selp2024generating` | confirmada | chave diz 2024, venue é 2025 (cosmético) | — | CR `10.1109/ICRA55743.2025.11128420` — ICRA 2025, pp. 2599–2605 |
| 6 | `explorevlm2025closed` | confirmada | — | — | CR `10.1109/ROBIO66223.2025.11377225` — ROBIO 2025, pp. 116–122 |
| 7 | `versualrl2026closed` (não citada) | confirmada | — | — | CR `10.1109/IROS61738.2026.11775920` — IROS 2026, pp. 14916–14923, 12 autores |
| 8 | `saro2024space` (não citada) | confirmada | chave diz 2024, venue 2025 (cosmético) | — | CR `10.1109/ICRA55743.2025.11128428` — ICRA 2025, pp. 14820–14827 |
| 9 | `cl2025cotnav` (não citada) | confirmada (preprint) | — | — | AX `2504.09000` (2025-04-11) |
| 10 | `closed2024loop` | confirmada | chave diz 2024, venue 2025 (cosmético) | — | CR `10.1109/ICRA55743.2025.11127975` — ICRA 2025, pp. 4761–4767, 9 autores |
| 11 | `simple2026yet` | confirmada (preprint) | — | — | AX `2611.34115` (2026-11-25); nome do sistema **SimpleUAV** confere com o abstract |
| 12 | `see2025point` | confirmada | — | — | **PMLR v305**: *Proc. of The 9th CoRL*, PMLR 305:4697-4708; 10 autores na mesma ordem |
| 13 | `visa2026enhanced` | confirmada | DOI em caixa baixa | `doi` → `10.1109/IROS61738.2026.11776708` | CR — IROS 2026, pp. 5815–5822, 6 autores |
| 14 | `look2026then` | confirmada | DOI em caixa baixa | `doi` → `10.1109/BigDIA71496.2026.11684616` | CR — BigDIA 2026 (12th), pp. 1427–1434, 7 autores |
| 15 | `onfly2026onboard` | confirmada | DOI em caixa baixa | `doi` → `10.1109/IROS61738.2026.11776719` | CR — IROS 2026, pp. 3649–3656, 5 autores |
| 16 | `spatial2026semantic` | confirmada | chave diz 2026, venue 2025 (cosmético) | — | CR `10.1109/ECMR65884.2025.11163229` — ECMR 2025, pp. 1–8, 4 autores |
| 17 | `agentic2025uavs` | confirmada (preprint) | arXiv informa *SmartTech 2025*, sem registro Crossref | manter arXiv; opcional `note={Presented at SmartTech 2025}` | AX `2509.13352`, `journal_ref` = SmartTech 2025 |
| 18 | `patrol2024agent` | confirmada | DOI em caixa baixa | `doi` → `10.1109/ICRCV62709.2024.10758606` | CR — ICRCV 2024 (6th), pp. 237–242, 3 autores |
| 19 | `wi2026fi` | confirmada | DOI em caixa baixa | `doi` → `10.1109/CROS69211.2026.11565682` | CR — CROS 2026, pp. 286–291, 4 autores |
| 20 | `automatic2021person` | confirmada | DOI em caixa baixa | `doi` → `10.1109/ACCESS.2021.3063681` | CR — IEEE Access 9:37905–37922 |
| 21 | `autonomous2026unmanned` (não citada) | confirmada (preprint) | — | — | AX `2604.18088` (2026-04-20), 4 autores |
| 22 | `comparative2025analysis` | confirmada | DOI em caixa baixa | `doi` → `10.1109/ICITRI67507.2025.11232628` | CR — ICITRI 2025, pp. 1–6, 5 autores |
| 23 | `autonomous2026search` (não citada) | **incompleta** | `pages` com hífen simples | `pages` → `116--125` | CR `10.31489/2026n3/116-125` — Eurasian Phys. Tech. J. 23(3):116–125 |
| 24 | `evidence2026fusion` | confirmada | DOI em caixa baixa; autores entre chaves seguem a listagem do Xplore | `doi` → `10.1109/ICSSIT69151.2026.11656614` | CR — ICSSIT 2026 (7th), pp. 481–488. **Ver A-6: o nome "OT-SAR" usado no texto não aparece no título nem nos metadados** |
| 25 | `pegasus2023simulator` | confirmada | chave diz 2023, venue 2024 (cosmético) | — | CR `10.1109/ICUAS60882.2024.10556959` — ICUAS 2024, pp. 917–922, 7 autores |
| 26 | `grade2023generating` | confirmada (ressalva) | Crossref `issued`/online = **2025-06-16**; `published-print` = **2026-02** | manter `year=2026` (coerente com vol. 45(2), pp. 204–232, fascículo impresso); alternativa aceita: `year=2025` + `note={Online first}` | CR `10.1177/02783649251346211` |
| 27 | `omnidrones2023efficient` (não citada) | confirmada (preprint) | — | — | AX `2309.12825` (2023-09-22) |
| 28 | `warefly2026vla` | confirmada (preprint) | — | — | AX `2610.08526` (2026-10-06), 6 autores |
| 29 | `uav2026flow` (não citada) | confirmada (preprint) | — | — | AX `2611.17163` (2026-11-12) |
| 30 | `multiuav2026plat` | confirmada (preprint) | — | — | AX `2606.31073` (2026-06-30), 6 autores |
| 31 | `what2026guard` | confirmada (preprint) | arXiv: *aceito no SPAIS Workshop @ CoRL 2026* | opcional `note={SPAIS Workshop at CoRL 2026}` | AX `2610.05818` (2026-10-05) |
| 32 | `how2024can` | confirmada (preprint) | — | — | AX `2412.11387` (2024-12-16), 7 autores |
| 33 | `plug2023safety` | confirmada | chave diz 2023, venue 2024 (cosmético) | — | CR `10.1109/ICRA57147.2024.10611447` — ICRA 2024, pp. 14435–14442 |
| 34 | `generating2025robot` | **CAMPOS INCORRETOS** | citado como preprint arXiv; **está publicado no CoRL 2025** | `@misc` → `@inproceedings`; `booktitle` → `Proc. Conf. Robot Learn. (CoRL)`; `series` → `Proceedings of Machine Learning Research`; `volume` → `305`; `pages` → `4767--4823`; `publisher` → `PMLR`; remover `howpublished`/`eprint` | **PMLR v305**: *Proc. of The 9th CoRL*, PMLR 305:4767-4823, 5 autores idênticos |
| 35 | `authguard2026r` | confirmada (preprint) | — | — | AX `2609.31110` (2026-09-25) |
| 36 | `adaptive2025detector` | confirmada (preprint) | versão não fixada (v2 vigente); o abstract da v2 diverge do número citado no texto | opcional `note={arXiv:2512.12492v2}` | AX `2512.12492` (2025-12-13). **Ver A-5** |
| 37 | `light2024weight` (não citada) | confirmada | chave diz 2024, venue 2025 (cosmético) | — | CR `10.1109/ICRA55743.2025.11127317` — ICRA 2025, pp. 13590–13596 |
| 38 | `blpr2026robust` | confirmada | Crossref dá `container-title` = `[Lecture Notes in Computer Science, Advances in Soft Computing]`, `type=book-chapter`; "MICAI" vem do registro do livro, não do capítulo | nenhuma (campos atuais corretos e mais informativos) | CR `10.1007/978-3-032-44179-9_28`, pp. 458–484, Springer Nature Switzerland, 2026; AX `2604.09927` (mesma obra). **Ver A-4** |
| 39 | `peace2026planner` | confirmada (preprint) | arXiv: *aceito em workshop do ICRA 2026*, sem DOI | opcional `note={ICRA 2026 Workshop on Semantics for Reliable Robot Autonomy}` | AX `2606.00104` (2026-05-26) |
| 40 | `uni2024yolo` (não citada) | **incompleta** | `pages` com hífen simples | `pages` → `1991--2000` | CR `10.1145/3664647.3681212` — ACM MM '24, pp. 1991–2000, 6 autores |
| 41 | `palme` | confirmada | — | — | **PMLR v202**: *Proc. 40th ICML*, PMLR 202:8469-8488; 22 autores na mesma ordem |
| 42 | `react` | confirmada | sem DOI (ICLR não registra) | — | **ICLR 2023**, `iclr.cc/virtual/2023/poster/11003`, 7 autores na mesma ordem (notable top-5%) |
| 43 | `rt2` | confirmada (ressalva de ordem) | PMLR lista B. Zitkovich como 1º autor; o `.bib` mantém A. Brohan (ordem do PDF/arXiv) | manter (decisão da rodada anterior) | **PMLR v229**: *Proc. 7th CoRL*, PMLR 229:2165-2183 |
| 44 | `saycan` | confirmada (ressalva de ordem) | PMLR lista brian ichter como 1º autor; o `.bib` mantém M. Ahn (ordem do PDF/arXiv) | manter (decisão da rodada anterior) | **PMLR v205**: *Proc. 6th CoRL*, PMLR 205:287-318 |
| 45 | `vemprala2024chatgpt` | **CAMPOS INCORRETOS** (menor) | primeiro autor sem inicial do meio: renderiza "S. Vemprala" em vez de "S. H. Vemprala" | `author` → `Vemprala, Sai H. and Bonatti, Rogerio and Bucker, Arthur and Kapoor, Ashish` | CR `10.1109/ACCESS.2024.3387941` |
| 46 | `liang2023code` | confirmada | — | — | CR `10.1109/ICRA48891.2023.10160591` — ICRA 2023, pp. 9493–9500, 8 autores na ordem |
| 47 | `liu2025attacks` (não citada) | confirmada (preprint) | chave diz 2025, `year=2024` (cosmético) | — | AX `2407.07403` (2024-07-10) |
| 48 | `wu2025survey` (não citada) | **CAMPOS INCORRETOS** | citado como preprint; **está publicado no CVPRW 2025**; a chave sugere "Wu" quando o 1º autor é **Zongxia Li** | `@misc` → `@inproceedings`; `booktitle` → `Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. Workshops (CVPRW)`; `pages` → `1578--1597`; `doi` → `10.1109/CVPRW67362.2025.00147`; `publisher` → `IEEE` | CR `10.1109/CVPRW67362.2025.00147` + PDF local `referencias/wang2025lvlm.pdf` |
| 49 | `liu2026natural` | confirmada | — | — | CR `10.1177/09544100261455960` — Proc. IMechE Part G 240(16):2375–2385 |

**Não localizadas: 0. Fabricadas: 0.** Todas as 48 obras existem, com autores
(sobrenomes e ordem), título, ano e venue conferindo com o registro primário,
salvo as divergências listadas acima.

---

## 3. Os dois itens de alta prioridade (MF-4) e os demais apontamentos do parecer

### 3.1 MF-4: a afirmação de `related_work.tex:66` é FALSA — **o apontamento PROCEDE**

Texto auditado (`sections/related_work.tex`, linhas 66–68, verbatim):

> `frame~\cite{blpr2026robust}. For UAVs, the only published cascade we found is`
> `Patrol Agent; our study measures the same two quantities, the gain from the`
> `verifier and its cost, in closed-loop missions.`

#### CloudTrack — **existe; metadados do parecer corretos; FALTA no `ref.bib`**

| Campo | Valor confirmado | Fonte |
| --- | --- | --- |
| Título | **CloudTrack: Scalable UAV Tracking with Cloud Semantics** | Crossref + arXiv |
| Autores | Blei, Yannik; Krawez, Michael; Nilavadi, Nisarga; Kaiser, Tanja Katharina; Burgard, Wolfram | Crossref (ordem confirmada) |
| Venue | 2025 IEEE Int. Conf. on Robotics and Automation (ICRA), IEEE | Crossref |
| Páginas / data | **15893–15899**, 2025-05-19 | Crossref |
| DOI | **`10.1109/ICRA55743.2025.11128514`** | Crossref (`type: proceedings-article`) |
| Preprint | arXiv **2409.16111v3**, com `arxiv:doi` apontando para o mesmo DOI | API arXiv |

Veredito: **os metadados do parecer do Antigravity estão exatamente certos**
(Blei et al., ICRA 2025, aquele DOI). Não está em `ref.bib` (busca por título e
por DOI: 0 ocorrências). BibTeX pronto na secao 4.1.

#### Shrinking POMCP — **existe; metadados do parecer certos mas INCOMPLETOS; FALTA no `ref.bib`**

| Campo | Valor confirmado | Fonte |
| --- | --- | --- |
| Título | **Shrinking POMCP: A Framework for Real-Time UAV Search and Rescue** | Crossref + arXiv |
| Autores | Zhang, Yunuo; Luo, Baiting; Mukhopadhyay, Ayan; Stojcsics, Daniel; Elenius, Daniel; Roy, Anirban; Jha, Susmit; Maroti, Miklos; Koutsoukos, Xenofon; Karsai, Gabor; Dubey, Abhishek (11 autores) | Crossref (ordem confirmada) |
| Venue | **2024 International Conference on Assured Autonomy (ICAA)**, IEEE | Crossref |
| Páginas / data | **48–57**, 2024-10-10 | Crossref |
| DOI | **`10.1109/ICAA64256.2024.00016`** | Crossref (`type: proceedings-article`) |
| Preprint | arXiv **2411.12967v1**, comentário: *"Accepted to the 3rd International Conference on Assured Autonomy"* | API arXiv |

**Correção ao próprio parecer:** o Antigravity citou este trabalho como
*"Zhang et al., ICAA / arXiv:2411.12967"*, isto é, como preprint. Ele **tem
versão publicada IEEE com DOI** (ICAA 2024, pp. 48–57). Deve entrar no `.bib`
como `@inproceedings` com DOI, não como arXiv — caso contrário o manuscrito
enfraquece a própria refutação ("é só um preprint"). O "3rd" do comentário do
arXiv e o "2024" do título dos anais são consistentes (3ª edição = 2024).

**Conclusão de MF-4:** a frase *"the only published cascade we found is Patrol
Agent"* é **factualmente falsa** — há pelo menos duas cascatas detector→VLM
publicadas em UAV, uma delas em conferência IEEE de primeira linha. É risco de
rejeição real no ICUAS e deve ser corrigido antes da submissão.

**Limite de escopo:** confirmei existência, autoria, venue, páginas e DOI de
ambos; **não li os PDFs completos**, portanto a descrição interna da cascata
(secao III-B do CloudTrack, secao III-A do Shrinking POMCP) permanece como
afirmação do parecer do Antigravity, não reverificada por mim.

#### Lacunas bibliográficas adicionais do MF-4 — **as três PROCEDEM**

| Obra | Status | Metadados confirmados | Uso no manuscrito |
| --- | --- | --- | --- |
| **HERIDAL** | existe; **falta no `.bib`** | Božić-Štulić, Dunja; Marušić, Željko; Gotovac, Sven. *Deep Learning Approach in Aerial Imagery for Supporting Land Search and Rescue Missions*, **IJCV 127(9):1256–1278, 2019**, DOI `10.1007/s11263-019-01177-1` | `methodology.tex:89` e `appendix.tex:48` usam o dataset **sem `\cite{}`**. Em IEEE, usar dataset de terceiros sem citar é falha de atribuição. **Atenção:** o artigo **não se chama "HERIDAL"**; HERIDAL é o nome do dataset introduzido nele |
| **FlySearch** | existe; falta no `.bib` | Pardyl, Adam; Matuszek, Dominik; Przebieracz, Mateusz; Cygan, Marek; Zieliński, Bartosz; Wołczyk, Maciej. *FlySearch: Exploring how vision-language models explore*, **NeurIPS 2025 Datasets & Benchmarks**, arXiv `2506.02896v3` | opcional; fortaleceria a justificativa de cenário próprio |
| **QuadAgent** | existe; falta no `.bib` | Zhuang, Ao; Yu, Feng; Zhang, Tianbao; Zhang, Linzuo; Zou, Danping. *QuadAgent: A Responsive Agent System for Vision-Language Guided Quadrotor Agile Flight*, arXiv `2604.02786v1` (2026-04-03) | opcional; preprint, sem venue |

### 3.2 MF-8 — **os três subitens PROCEDEM** (com um achado novo)

1. **`adaptive2025detector` (`related_work.tex:59-62`) — PROCEDE.** O abstract
   do arXiv 2512.12492 diz literalmente: *"The detector adaptively adjusts
   per-frame confidence thresholds under VLM guidance, while the verifier is
   fine-tuned with Group Relative Policy Optimization (GRPO)"*. Logo, o ganho de
   recall **não** vem de um verificador sobre candidatos fixos, e a frase atual
   do manuscrito é matematicamente implausível. A reescrita proposta pelo
   parecer está correta.
   **Achado novo (A-5):** o abstract da versão corrente (v2) afirma *"improves
   recall by 14 to 22 percentage points"* e *"precision remains within 0.7
   points below to 1.7 points above the baseline"*. O manuscrito escreve `-3.6`
   a `+1.7` pp. O `+1.7` bate; o `-3.6` **não bate com o abstract da v2** (que
   diz `-0.7`). Isso só se reconcilia se forem versões/tabelas diferentes.
   **Ação:** fixar a versão no `.bib` e reconferir o par (-3,6 / -0,7) contra a
   tabela daquela versão antes de submeter.
2. **`blpr2026robust` (`related_work.tex:63-66`) — PROCEDE.** O abstract
   confirma a arquitetura: *"Detected plates are processed by a YOLO-based
   character recognizer, while a lightweight vision-language model (Gemma3 4B)
   is selectively triggered in ambiguous cases"*. Logo "the detector alone" é
   impreciso (é o **reconhecedor de caracteres**, não o detector de placa) e "on
   every frame" deveria ser "on every plate". **Achado adicional (A-4):** o
   abstract chama 89,6% de *"character-level recognition accuracy"*; o
   manuscrito chama de *"Levenshtein similarity"*. São métricas frequentemente
   equivalentes, mas o rótulo deve seguir o da Tabela 9 — reconferir.
3. **`generating2025robot` — PROCEDE e está confirmado na fonte primária.**
   O índice oficial `proceedings.mlr.press/v305/` lista: *"Generating Robot
   Constitutions & Benchmarks for Semantic Safety — Pierre Sermanet, Anirudha
   Majumdar, Alex Irpan, Dmitry Kalashnikov, Vikas Sindhwani; Proceedings of
   The 9th Conference on Robot Learning, PMLR 305:4767-4823"*. Citar como
   preprint é erro de campo. Correção completa na secao 4.3.

### 3.3 Outros apontamentos do parecer que tocam `ref.bib` / Related Work

| Apontamento | Veredito | Observação do bibliotecário |
| --- | --- | --- |
| MF-3: Table I dá marca plena em CL a MissionAgent e marca parcial a PEACE/WareFly-VLA (duplo padrão) | **procede quanto aos fatos bibliográficos** | `peace2026planner` é **preprint de workshop ICRA 2026 sem DOI** e `agentic2025uavs` é **preprint sem registro Crossref**: colocá-los na mesma tabela comparativa que artigos de ICRA/IROS/CoRL exige nota de status de publicação, ou um revisor acusará comparação com literatura não arbitrada |
| MF-4: "adicionar CloudTrack à Table I" | procede | CloudTrack é `det→VLM`, UAV SAR, publicado em ICRA 2025 — é exatamente a linha que falta na Table I |
| Parecer secao 4, item 5: *"ignoram CloudTrack (ICRA 2025) e FlySearch (NeurIPS 2025)"* | procede | ambos confirmados; ver 3.1 |
| `publisher={IEEE}` do `estilo-ieee.md` | pendente desde 2026-12-03 | `escrever-artigo/references/estilo-ieee.md:18` pede `publisher={IEEE}` em entradas IEEE. **20 entradas IEEE não o têm.** Custo medido na rodada anterior: cerca de +600 B no `.bbl`. Com 8 páginas há folga maior que na versão de 6; decisão do autor, não é exigência do IEEE |

---

## 4. Entradas a adicionar / corrigir (BibTeX pronto para colar)

> Não editei `ref.bib`. Os blocos abaixo estão prontos; a skill chamadora
> aplica com aprovação. Conferi a ausência em 2026-12-05 (busca por título e
> por DOI): nenhum dos cinco novos existe no arquivo.

### 4.1 Adições obrigatórias para sustentar o Related Work corrigido

```bibtex
@inproceedings{blei2025cloudtrack,
  author       = {Blei, Yannik and Krawez, Michael and Nilavadi, Nisarga and Kaiser, Tanja Katharina and Burgard, Wolfram},
  title        = {{CloudTrack}: Scalable {UAV} Tracking with Cloud Semantics},
  booktitle    = {Proc. IEEE Int. Conf. Robot. Autom. (ICRA)},
  year         = {2025},
  pages        = {15893--15899},
  publisher    = {IEEE},
  doi          = {10.1109/ICRA55743.2025.11128514}
}

@inproceedings{zhang2024shrinking,
  author       = {Zhang, Yunuo and Luo, Baiting and Mukhopadhyay, Ayan and Stojcsics, Daniel and Elenius, Daniel and Roy, Anirban and Jha, Susmit and Maroti, Miklos and Koutsoukos, Xenofon and Karsai, Gabor and Dubey, Abhishek},
  title        = {Shrinking {POMCP}: A Framework for Real-Time {UAV} Search and Rescue},
  booktitle    = {Proc. Int. Conf. Assured Auton. (ICAA)},
  year         = {2024},
  pages        = {48--57},
  publisher    = {IEEE},
  doi          = {10.1109/ICAA64256.2024.00016}
}

@article{bozic2019heridal,
  author       = {Bo\v{z}i\'{c}-\v{S}tuli\'{c}, Dunja and Maru\v{s}i\'{c}, \v{Z}eljko and Gotovac, Sven},
  title        = {Deep Learning Approach in Aerial Imagery for Supporting Land Search and Rescue Missions},
  journal      = {International Journal of Computer Vision},
  year         = {2019},
  volume       = {127},
  number       = {9},
  pages        = {1256--1278},
  publisher    = {Springer},
  doi          = {10.1007/s11263-019-01177-1}
}
```

### 4.2 Adições recomendadas (opcionais, só se houver espaço)

```bibtex
@inproceedings{pardyl2025flysearch,
  author        = {Pardyl, Adam and Matuszek, Dominik and Przebieracz, Mateusz and Cygan, Marek and Zieli\'{n}ski, Bartosz and Wo{\l}czyk, Maciej},
  title         = {{FlySearch}: Exploring How Vision-Language Models Explore},
  booktitle     = {Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), Datasets and Benchmarks Track},
  year          = {2025},
  eprint        = {2506.02896},
  archivePrefix = {arXiv}
}

@misc{zhuang2026quadagent,
  author        = {Ao Zhuang and Feng Yu and Tianbao Zhang and Linzuo Zhang and Danping Zou},
  title         = {{QuadAgent}: A Responsive Agent System for Vision-Language Guided Quadrotor Agile Flight},
  howpublished  = {arXiv preprint arXiv:2604.02786},
  year          = {2026},
  eprint        = {2604.02786},
  archivePrefix = {arXiv}
}
```

### 4.3 Substituições de entradas existentes (chaves preservadas; nenhum `.tex` muda)

```bibtex
% SUBSTITUI ref.bib:313-320 (@misc generating2025robot)
@inproceedings{generating2025robot,
  author       = {Sermanet, Pierre and Majumdar, Anirudha and Irpan, Alex and Kalashnikov, Dmitry and Sindhwani, Vikas},
  title        = {Generating Robot Constitutions \& Benchmarks for Semantic Safety},
  booktitle    = {Proc. Conf. Robot Learn. (CoRL)},
  series       = {Proceedings of Machine Learning Research},
  volume       = {305},
  pages        = {4767--4823},
  year         = {2025},
  publisher    = {PMLR}
}

% SUBSTITUI apenas o campo author de ref.bib:418-426 (vemprala2024chatgpt)
%   antes: author = {Vemprala, Sai and Bonatti, Rogerio and Bucker, Arthur and Kapoor, Ashish}
%   depois:
  author       = {Vemprala, Sai H. and Bonatti, Rogerio and Bucker, Arthur and Kapoor, Ashish},

% SUBSTITUI ref.bib:443-450 (@misc wu2025survey) -- entrada NAO citada hoje;
% corrigir so se voltar a ser citada
@inproceedings{wu2025survey,
  author       = {Li, Zongxia and Wu, Xiyang and Du, Hongyang and Liu, Fuxiao and Nghiem, Huy and Shi, Guangyao},
  title        = {A Survey of State of the Art Large Vision Language Models: Alignment, Benchmark, Evaluations and Challenges},
  booktitle    = {Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. Workshops (CVPRW)},
  year         = {2025},
  pages        = {1578--1597},
  publisher    = {IEEE},
  doi          = {10.1109/CVPRW67362.2025.00147}
}
```

### 4.4 Normalização mecânica (não altera conteúdo)

```
autonomous2026search   pages = {116-125}   -> {116--125}
uni2024yolo            pages = {1991-2000} -> {1991--2000}

DOIs em caixa baixa -> caixa do registro IEEE (cosmetico; DOI e case-insensitive):
  visa2026enhanced        10.1109/iros61738.2026.11776708   -> 10.1109/IROS61738.2026.11776708
  look2026then            10.1109/bigdia71496.2026.11684616 -> 10.1109/BigDIA71496.2026.11684616
  onfly2026onboard        10.1109/iros61738.2026.11776719   -> 10.1109/IROS61738.2026.11776719
  patrol2024agent         10.1109/icrcv62709.2024.10758606  -> 10.1109/ICRCV62709.2024.10758606
  wi2026fi                10.1109/cros69211.2026.11565682   -> 10.1109/CROS69211.2026.11565682
  automatic2021person     10.1109/access.2021.3063681       -> 10.1109/ACCESS.2021.3063681
  comparative2025analysis 10.1109/icitri67507.2025.11232628 -> 10.1109/ICITRI67507.2025.11232628
  evidence2026fusion      10.1109/icssit69151.2026.11656614 -> 10.1109/ICSSIT69151.2026.11656614

publisher={IEEE} ausente em 20 entradas IEEE (exigencia do estilo-ieee.md:18,
  nao do IEEE) -- decisao de espaco, pendente desde 2026-12-03.
```

---

## 5. Higiene de ligação texto↔bib

| Verificação | Resultado |
| --- | --- |
| Chaves em `\cite{}` sem entrada no `.bib` | **0**. O único "falso positivo" da varredura é a definição de `\bstctlcite` em `root.tex:49`, que não é citação |
| Chaves duplicadas no `.bib` | **0** (49 entradas, 49 chaves distintas) |
| BibTeX | `root.blg`: *"You've used 38 entries"*, `warning$ -- 0`; `root.bbl` com **37** `\bibitem`; nenhum `Citation undefined` em `root.log` |
| Entradas não citadas (não é erro) | **11**: `autonomous2026search`, `autonomous2026unmanned`, `cl2025cotnav`, `light2024weight`, `liu2025attacks`, `omnidrones2023efficient`, `saro2024space`, `uav2026flow`, `uni2024yolo`, `versualrl2026closed`, `wu2025survey` |
| Distribuição das citações | `related_work.tex`: 44 linhas com `\cite` (28 chaves distintas no corpo + Table I); `introduction.tex`: 4 (`zhang2024vlm`, `sapkota2025vla`, `sautenkov2025uavvla`, `saycan,react,palme,rt2`); `root.tex`: 1 (`\bstctlcite`). **`methodology.tex`, `results.tex`, `discussion.tex`, `conclusion.tex` e `appendix.tex` não citam nada** |

**Alerta de ligação (A-2):** `methodology.tex` e `appendix.tex` usam HERIDAL e o
detector YOLOv8 sem nenhuma citação. Zero citações na Metodologia inteira é
anômalo para IEEE e será notado — além de HERIDAL, convém citar YOLOv8 /
Ultralytics, PX4 e ROS 2, ou declarar explicitamente que são ferramentas, com
nota de rodapé e URL.

---

## 6. PDFs sem chave / chaves sem PDF

Pasta: `C:\projs\msc\npl-drone-mestrado\referencias\` (repo pai).
Mapeamento: `C:\projs\msc\npl-drone-mestrado\referencias\triagem.csv` (287 linhas).

| Arquivo PDF | Chave em `ref.bib` | Situação |
| --- | --- | --- |
| `zhang2024vlm.pdf` | `zhang2024vlm` | ok (citada) |
| `sapkota2025vla.pdf` | `sapkota2025vla` | ok (citada) |
| `sautenkov2025uavvla.pdf` | `sautenkov2025uavvla` | ok (citada) |
| `liu2025attacks.pdf` | `liu2025attacks` | chave existe, **não é citada** |
| `wang2025lvlm.pdf` | — (não há chave `wang2025lvlm`) | **PDF sem chave homônima.** Verifiquei a capa: é *"A Survey of State of the Art Large Vision Language Models..."*, Li, Wu, Du, Liu, Nghiem, Shi, **CVPRW 2025, p. 1578, DOI 10.1109/CVPRW67362.2025.00147** → corresponde à entrada **`wu2025survey`**. Registrar o mapeamento em `triagem.csv` |
| `rs_stvlm_survey.pdf` | — | **PDF sem chave.** Verifiquei a capa: *"Remote Sensing Spatiotemporal Vision–Language Models: A comprehensive survey"*, **Liu, Chenyang; Zhang, Jiafan; Chen, Keyan; Wang, Man; Zou, Zhengxia; Shi, Zhenwei**, IEEE Geoscience and Remote Sensing Magazine **14(1):383–423, fev/2026**, DOI `10.1109/MGRS.2025.3598283`. **Não** é `wu2025survey` (o relatório de 2026-12-03 errou nessa suposição). Não tem entrada no `.bib` e não é citado — registrar em `triagem.csv` como excluído, ou criar `liu2026rsvlm` se for citar |

Chaves sem PDF: **44 de 48**. Não é erro (as fichas em `referencias/fichas/`
cobrem 31 chaves do estado da arte; as demais vieram de Crossref/arXiv).

**Sobre `triagem.csv`:** existe e tem as colunas do padrão mais extras. Porém a
coluna `arquivo` está preenchida em apenas 30 das 287 linhas e aponta para
`fichas/*.md`, **não para PDFs** — ou seja, hoje ela não serve como mapeamento
PDF→chave. Há 36 linhas com `incluido=sim`, e as 36 chaves correspondentes
existem em `ref.bib`; as outras 13 entradas (fundacionais, recuperadas do PDF
inicial e a de controle) estão fora da triagem, o que é coerente com a história
do arquivo. Distribuição de `status`: 173 excluído, 70 fundamentação,
30 lido+incluído, 8 verificar, 6 incluído.

---

## 7. Alertas

- **A-1 [ALTO] — Afirmação de unicidade falsa em `related_work.tex:66`.**
  *"For UAVs, the only published cascade we found is Patrol Agent"* é refutada
  por **CloudTrack** (ICRA 2025, DOI `10.1109/ICRA55743.2025.11128514`) e por
  **Shrinking POMCP** (ICAA 2024, DOI `10.1109/ICAA64256.2024.00016`), ambos
  confirmados contra Crossref hoje. Risco de perda imediata de credibilidade
  num venue de UAV. **Revoga o Alerta 4 do relatório de 2026-12-03.**
- **A-2 [ALTO] — Dataset usado sem citação.** HERIDAL (`methodology.tex:89`,
  `appendix.tex:48`) não tem entrada nem `\cite{}`. Em IEEE isso é falha de
  atribuição, não só de estilo.
- **A-3 [MÉDIO] — Preprint citado como publicado.** `generating2025robot` está
  publicado no **CoRL 2025 (PMLR 305:4767-4823)** e aparece como arXiv. É o
  único erro de venue remanescente no `.bib` — e foi introduzido justamente na
  rodada de 8 páginas, que não passou por bibliotecário.
- **A-4 [MÉDIO] — Rótulo de métrica em `blpr2026robust`.** O abstract do
  arXiv 2604.09927 chama 89,6% de *"character-level recognition accuracy"*; o
  manuscrito chama de *"Levenshtein similarity"*, e descreve o baseline de
  0,725 como *"the detector alone"* quando é o **reconhecedor de caracteres**,
  com latências **por placa**, não por quadro. Reconferir contra a Tabela 9.
- **A-5 [MÉDIO] — Divergência numérica em `adaptive2025detector`.** O abstract
  da versão corrente (v2) diz precisão *"0.7 points below to 1.7 points above"*
  e recall *"14 to 22 pp"*; o manuscrito escreve `-3.6` a `+1.7` pp e `+19,1`
  pp médios. O `-3.6` não aparece no abstract da v2. Fixar a versão citada e
  reconferir a tabela antes de submeter.
- **A-6 [BAIXO] — Nome de sistema não confirmado.** `related_work.tex:55`
  chama `evidence2026fusion` de **"OT-SAR"**; o título e os metadados Crossref
  não contêm esse acrônimo e o PDF é fechado (não lido). Se o acrônimo não
  estiver no artigo, é atribuição de nome inventada. Verificar no PDF ou
  remover. Em contraste, **"SimpleUAV"** (`simple2026yet`) **está confirmado**
  no abstract do arXiv, e ExploreVLM, OnFly, ViSA, PEACE, WareFly-VLA,
  Patrol Agent, SELP e Safety Chip aparecem nos próprios títulos.
- **A-7 [BAIXO] — Comparação com literatura não arbitrada na Table I.**
  `peace2026planner` (workshop do ICRA 2026, sem DOI) e `agentic2025uavs`
  (arXiv; SmartTech 2025 sem registro Crossref) aparecem lado a lado com
  ICRA/IROS/CoRL sem indicação de status. Adicionar nota de status.
- **A-8 [BAIXO] — `publisher={IEEE}` ausente em 20 entradas IEEE**, contra
  `escrever-artigo/references/estilo-ieee.md:18`. Decisão de espaço tomada em
  2026-12-03 para o limite de 6 páginas; com 8 páginas, reavaliar.
- **A-9 [INFO] — Chaves com ano divergente do venue** (cosmético; o estilo
  IEEE numérico não expõe a chave): `selp2024generating`→2025,
  `closed2024loop`→2025, `saro2024space`→2025, `light2024weight`→2025,
  `spatial2026semantic`→2025, `pegasus2023simulator`→2024,
  `plug2023safety`→2024, `grade2023generating`→2026, `liu2025attacks`→2024,
  e `wu2025survey` (1º autor é Li, não Wu). Renomear exigiria tocar os `.tex`;
  **não recomendado nesta rodada**.
- **A-10 [INFO] — Zero fabricações.** As 48 obras existem. Os 15 preprints
  (`sapkota2025vla`, `cl2025cotnav`, `simple2026yet`, `agentic2025uavs`,
  `autonomous2026unmanned`, `omnidrones2023efficient`, `warefly2026vla`,
  `uav2026flow`, `multiuav2026plat`, `what2026guard`, `how2024can`,
  `authguard2026r`, `adaptive2025detector`, `peace2026planner`,
  `liu2025attacks`) foram todos resolvidos pela API do arXiv, com título e
  lista de autores idênticos ao `.bib`.

---

## 8. Lista de ações, em ordem de gravidade

| # | Gravidade | Ação | Arquivo | Quem aplica |
| --- | :---: | --- | --- | --- |
| 1 | **ALTA** | Reescrever `related_work.tex:66-68` removendo a afirmação de unicidade e citando CloudTrack e Shrinking POMCP; adicionar a linha de CloudTrack na Table I | `sections/related_work.tex` | redator (#90/#128) |
| 2 | **ALTA** | Adicionar `blei2025cloudtrack` e `zhang2024shrinking` (4.1) | `ref.bib` | skill chamadora |
| 3 | **ALTA** | Adicionar `bozic2019heridal` (4.1) e inserir a citação em `methodology.tex:89` e `appendix.tex:48` | `ref.bib` + `sections/` | skill chamadora + redator |
| 4 | **MÉDIA** | Substituir `generating2025robot` pela versão CoRL 2025 (4.3) | `ref.bib` | skill chamadora |
| 5 | **MÉDIA** | Corrigir `author` de `vemprala2024chatgpt` para `Vemprala, Sai H.` (4.3) | `ref.bib` | skill chamadora |
| 6 | **MÉDIA** | Reconferir e reescrever os números de `adaptive2025detector` (A-5) e os rótulos de `blpr2026robust` (A-4) | `sections/related_work.tex` | redator |
| 7 | **MÉDIA** | Confirmar ou remover o acrônimo "OT-SAR" (A-6) | `sections/related_work.tex` | redator |
| 8 | BAIXA | Normalização mecânica: `pages` com traço duplo em 2 entradas; DOIs na caixa do registro em 8 (4.4) | `ref.bib` | skill chamadora |
| 9 | BAIXA | Decidir sobre `publisher={IEEE}` nas 20 entradas IEEE (A-8) | `ref.bib` | autor |
| 10 | BAIXA | Nota de status de publicação para PEACE e Agentic UAVs na Table I (A-7) | `sections/related_work.tex` | redator |
| 11 | BAIXA | Registrar em `triagem.csv` o mapeamento `wang2025lvlm.pdf → wu2025survey` e `rs_stvlm_survey.pdf → (sem chave; DOI 10.1109/MGRS.2025.3598283)`; passar a preencher `arquivo` com o PDF | `referencias/triagem.csv` | bibliotecário |
| 12 | OPCIONAL | Adicionar FlySearch e QuadAgent (4.2) se houver espaço | `ref.bib` | skill chamadora |
| 13 | OPCIONAL | Corrigir `wu2025survey` para CVPRW 2025 (4.3), somente se voltar a ser citada | `ref.bib` | skill chamadora |

---

### Nota de escopo e limites

- Verifiquei **existência, autoria, ordem dos autores, título, ano, venue,
  páginas, volume e número** contra o registro primário. **Não li os PDFs
  completos** das obras citadas (exceto a capa de `wang2025lvlm.pdf` e de
  `rs_stvlm_survey.pdf`), portanto afirmações do manuscrito sobre o **conteúdo
  interno** dessas obras (números, descrição de arquitetura) estão fora do que
  pude certificar, salvo onde o abstract permitiu (A-4, A-5 e "SimpleUAV").
- Uma consulta por entrada, com intervalo, respeitando os limites de uso de
  Crossref e arXiv. Nenhuma consulta incluiu dados pessoais ou do projeto.
- Nada em `ref.bib`, `root.tex` ou `sections/` foi editado.
