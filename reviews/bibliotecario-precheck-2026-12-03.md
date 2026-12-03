# Relatório de referências — pré-check de submissão (#90) — 2026-12-03

Escopo: as 32 chaves citadas (`\cite`) nos `.tex` da `main` de `npl-drone-artigo`
(`root.tex`, `sections/*.tex`), verificadas uma a uma contra a fonte primária:
DOI → Crossref (`api.crossref.org/works/<doi>`); arXiv → `export.arxiv.org/api`;
versões publicadas de preprints → Crossref (busca bibliográfica), PMLR
(`proceedings.mlr.press`) e ICLR (`iclr.cc/virtual/2023`). Nenhum campo foi
inferido: tudo o que está em "Correção proposta" veio do registro consultado.

## Resumo

| Status | Qtde | Chaves |
| --- | --- | --- |
| ok (verificada, sem alteração de conteúdo) | 23 | ver tabela |
| corrigir — venue/tipo errado ou incompleto | 3 | `liang2023code`, `vemprala2024chatgpt`, `blpr2026robust` |
| corrigir — preprint com versão publicada (citar o venue) | 4 | `saycan`, `react`, `palme`, `rt2` |
| corrigir — campo menor faltando (`number`) | 2 | `grade2023generating`, `liu2026natural` |
| não encontrada | 0 | — |
| fabricada | 0 | — |

Todas as 32 existem, com autores, título e páginas conferindo com a fonte.
Chaves duplicadas no `.bib`: nenhuma (49 entradas, 49 chaves distintas).
`ref_corrigido.bib` compila com `bibtex` + `IEEEtran.bst` sem avisos (32 `\bibitem`).

## Tabela por chave

Legenda: CR = Crossref pelo DOI; AX = API arXiv pelo eprint; PMLR/ICLR = página oficial do venue.

| Chave | Status | Campo divergente | Correção proposta | Fonte verificada |
| --- | --- | --- | --- | --- |
| `zhang2024vlm` | ok | — | — | CR 10.1109/TPAMI.2024.3369699 (TPAMI 46(8):5625–5644, 2024) |
| `sapkota2025vla` | ok (preprint) | — | nenhuma versão publicada encontrada no Crossref | AX 2505.04769 (v. 2026-01-29) |
| `sautenkov2025uavvla` | ok | — | — | CR 10.1109/HRI61500.2025.10974117 (HRI 2025, pp. 1588–1592) |
| `selp2024generating` | ok | — | (chave diz 2024; ICRA 2025 — cosmético) | CR 10.1109/ICRA55743.2025.11128420 |
| `explorevlm2025closed` | ok | — | — | CR 10.1109/ROBIO66223.2025.11377225 (ROBIO 2025, pp. 116–122) |
| `closed2024loop` | ok | — | (chave diz 2024; ICRA 2025 — cosmético) | CR 10.1109/ICRA55743.2025.11127975 |
| `simple2026yet` | ok (preprint) | — | — | AX 2611.34115 (2026-11-25) |
| `see2025point` | ok | `eprint`/`archivePrefix` em entrada `@inproceedings` | remover `eprint`; adicionar `publisher={PMLR}` | AX 2509.22653, `journal_ref` = "Proc. 9th CoRL, PMLR 305:4697-4708, 2025" |
| `onfly2026onboard` | ok | — | — | CR 10.1109/iros61738.2026.11776719 (IROS 2026, pp. 3649–3656) |
| `spatial2026semantic` | ok | — | (chave diz 2026; ECMR 2025 — cosmético) | CR 10.1109/ECMR65884.2025.11163229 |
| `agentic2025uavs` | ok (preprint) | — | arXiv informa apresentação em SmartTech 2025, mas sem DOI no Crossref → manter arXiv | AX 2509.13352 (v. 2025-12-02) |
| `patrol2024agent` | ok | — | — | CR 10.1109/icrcv62709.2024.10758606 (ICRCV 2024, pp. 237–242) |
| `wi2026fi` | ok | — | — | CR 10.1109/cros69211.2026.11565682 (CROS 2026, pp. 286–291) |
| `automatic2021person` | ok | — | — | CR 10.1109/access.2021.3063681 (IEEE Access 9:37905–37922) |
| `comparative2025analysis` | ok | — | — | CR 10.1109/icitri67507.2025.11232628 (ICITRI 2025, pp. 1–6) |
| `evidence2026fusion` | ok | — | autores em chaves `{Nome I}` seguem a listagem do IEEE Xplore (nomes indianos com inicial) — manter | CR 10.1109/icssit69151.2026.11656614 (ICSSIT 2026, pp. 481–488) |
| `pegasus2023simulator` | ok | — | (chave diz 2023; ICUAS 2024 — cosmético) | CR 10.1109/ICUAS60882.2024.10556959 |
| `grade2023generating` | corrigir (menor) | `number` ausente | `number` → `2` (IJRR 45(2):204–232, impresso fev/2026; online 2025-06-16) | CR 10.1177/02783649251346211 |
| `warefly2026vla` | ok (preprint) | — | — | AX 2610.08526 |
| `how2024can` | ok (preprint) | — | nenhuma versão publicada no Crossref | AX 2412.11387 |
| `plug2023safety` | ok | — | (chave diz 2023; ICRA 2024 — cosmético) | CR 10.1109/ICRA57147.2024.10611447 (pp. 14435–14442) |
| `authguard2026r` | ok (preprint) | — | — | AX 2609.31110 |
| `adaptive2025detector` | ok (preprint) | — | — | AX 2512.12492 |
| `blpr2026robust` | **corrigir** | tipo `@misc`; `howpublished={LNCS}` sem conferência; `year=2027`; título com 2 espaços não separáveis (U+00A0) | `@inproceedings`; `booktitle` → "Advances in Soft Computing: Proc. Mexican Int. Conf. Artif. Intell. (MICAI)"; `series` → LNCS; `year` → 2026 (online 2026-11-04; MICAI 2026, Chihuahua, 2–6 nov 2026; ©impresso 2027); `publisher` → Springer; remover U+00A0 | CR 10.1007/978-3-032-44179-9_28 e registro do livro 10.1007/978-3-032-44179-9 |
| `peace2026planner` | ok (preprint) | — | arXiv: "Accepted to ICRA 2026 Workshop on Semantics for Reliable Robot Autonomy" — é workshop, sem DOI; manter arXiv | AX 2606.00104 |
| `palme` | corrigir (preprint→publicado) | venue | ICML 2023, PMLR vol. 202, pp. 8469–8488 | PMLR v202/driess23a |
| `react` | corrigir (preprint→publicado) | venue, `year` 2022→2023 | ICLR 2023 (sem DOI) | iclr.cc/virtual/2023/poster/11003; arXiv v3 = camera-ready ICLR |
| `rt2` | corrigir (preprint→publicado) | venue | CoRL 2023, PMLR vol. 229, pp. 2165–2183 | PMLR v229/zitkovich23a |
| `saycan` | corrigir (preprint→publicado) | venue, `year` 2022→2023 | CoRL 2022 (publicado em PMLR vol. 205, pp. 287–318, 2023) | PMLR v205/ichter23a |
| `vemprala2024chatgpt` | **corrigir** | citado como arXiv 2023; publicado | `@article`, IEEE Access, vol. 12, pp. 55682–55696, 2024, DOI 10.1109/ACCESS.2024.3387941 | CR (busca bibliográfica → DOI acima) |
| `liang2023code` | **corrigir** | citado como arXiv 2022; publicado | `@inproceedings`, ICRA 2023, pp. 9493–9500, DOI 10.1109/ICRA48891.2023.10160591 | CR (busca bibliográfica → DOI acima) |
| `liu2026natural` | corrigir (menor) | `number` ausente | `number` → `16` (Proc. IMechE Part G 240(16):2375–2385, dez/2026) | CR 10.1177/09544100261455960 |

Observação sobre `saycan` e `rt2`: o PMLR registra B. Ichter (SayCan) e B. Zitkovich
(RT-2) como primeiros autores nos metadados (IDs `ichter23a`, `zitkovich23a`),
enquanto o PDF dos próprios artigos e o arXiv listam M. Ahn e A. Brohan. O
`ref_corrigido.bib` mantém a ordem do PDF/arXiv (renderiza "M. Ahn et al." e
"A. Brohan et al.", forma pela qual os trabalhos são conhecidos). Se o revisor
preferir fidelidade estrita aos metadados do PMLR, troque a ordem.

## Arquivos entregues

- `.bib` completo corrigido (normalização total: tipos/venues acima, `pages` com
  `--`, `publisher={IEEE}` em todas as entradas IEEE conforme `estilo-ieee.md`):
  `C:\Users\LUIZAL~1\AppData\Local\Temp\claude\9cac948ea93e9e8e\5b49711e-78c3-45ae-8b3a-fe3f96fa0cd6\scratchpad\ref_corrigido.bib`
- Variante mínima (mesmas correções de conteúdo, **sem** inserir `publisher={IEEE}`):
  `C:\Users\LUIZAL~1\AppData\Local\Temp\claude\9cac948ea93e9e8e\5b49711e-78c3-45ae-8b3a-fe3f96fa0cd6\scratchpad\ref_corrigido_min.bib`
- Diff unificado (`ref.bib` da main → `ref_corrigido.bib`):
  `C:\Users\LUIZAL~1\AppData\Local\Temp\claude\9cac948ea93e9e8e\5b49711e-78c3-45ae-8b3a-fe3f96fa0cd6\scratchpad\ref.diff`

Custo em espaço (`.bbl` gerado por IEEEtran para as 32 citadas): original 7 801 B;
variante mínima 8 492 B (+9%, só pelas 4 entradas que ganharam venue/vol./pp.);
normalização total 9 104 B (+17%; `publisher={IEEE}` renderiza como ". IEEE, 2025"
em 20 entradas). Para o teto de 6 páginas, recomendo a variante mínima; o
`publisher` é exigência do guia interno, não do IEEE.

### Diff resumido (conteúdo; ignora `-`→`--` e `publisher={IEEE}`)

```
liang2023code        @misc arXiv:2209.07753 (2022) -> @inproceedings ICRA 2023, pp. 9493--9500, doi 10.1109/ICRA48891.2023.10160591
vemprala2024chatgpt  @misc arXiv:2306.17582 (2023) -> @article IEEE Access 12:55682--55696 (2024), doi 10.1109/ACCESS.2024.3387941
blpr2026robust       @misc howpublished=LNCS, year 2027 -> @inproceedings MICAI 2026 (Advances in Soft Computing, LNCS), Springer, year 2026; remove U+00A0 no título
saycan               @misc arXiv (2022) -> @inproceedings CoRL, PMLR 205:287--318 (2023)
react                @misc arXiv (2022) -> @inproceedings ICLR 2023
palme                @misc arXiv (2023) -> @inproceedings ICML, PMLR 202:8469--8488 (2023)
rt2                  @misc arXiv (2023) -> @inproceedings CoRL, PMLR 229:2165--2183 (2023)
see2025point         remove eprint/archivePrefix; + publisher={PMLR}
grade2023generating  + number={2}
liu2026natural       + number={16}
```

Chaves preservadas (nenhum `.tex` precisa mudar). As chaves cujo ano não bate com
o venue (`pegasus2023simulator`→2024, `closed2024loop`→2025,
`selp2024generating`→2025, `grade2023generating`→2026, `spatial2026semantic`→2025,
`plug2023safety`→2024) são cosméticas — IEEE numérico não expõe a chave; renomear
exigiria tocar os `.tex`, não recomendado nesta rodada.

## Entradas removidas na rodada final e demais não citadas

`liu2025attacks`, `wu2025survey`, `what2026guard`, `generating2025robot` continuam
no `.bib` e não são citadas em nenhum `.tex` da main — ok deixar. Outras 13 não
citadas (sobras do estado da arte #9): `autonomous2026search`,
`autonomous2026unmanned`, `cl2025cotnav`, `light2024weight`, `look2026then`,
`multiuav2026plat`, `omnidrones2023efficient`, `saro2024space`, `uav2026flow`,
`uni2024yolo`, `versualrl2026closed`, `visa2026enhanced`, e a entrada de controle
`IEEEexample:BSTcontrol` (usada via `\bstctlcite`). Nenhuma delas foi
reverificada nesta rodada (fora do escopo das 32 citadas); as com DOI 10.1109
receberam apenas a normalização mecânica (`--`, `publisher`).

## PDFs sem chave / chaves sem PDF

A pasta `referencias/` fica no repo pai (`C:\projs\msc\npl-drone-mestrado\referencias`),
não em `npl-drone-artigo`. Não há `triagem.csv`.

| Arquivo | Chave no `.bib` | Situação |
| --- | --- | --- |
| `sapkota2025vla.pdf` | `sapkota2025vla` | ok |
| `sautenkov2025uavvla.pdf` | `sautenkov2025uavvla` | ok |
| `liu2025attacks.pdf` | `liu2025attacks` | chave existe, mas não é mais citada |
| `rs_stvlm_survey.pdf` | — | **PDF sem chave** pela convenção `<arquivo>` = chave; provavelmente corresponde a `wu2025survey` (survey de VLMs), mas não há mapeamento registrado |

Chaves citadas sem PDF: 29 das 32 (apenas os três PDFs acima casam). Não é erro;
as fichas em `referencias/fichas/*.md` cobrem 31 chaves do estado da arte.

## Alertas

1. **Dois clássicos citados como preprint quando há versão publicada em venue IEEE**
   (`liang2023code` → ICRA 2023; `vemprala2024chatgpt` → IEEE Access 2024). Em
   artigo IEEE isso costuma ser apontado por revisor; correção direta, sem
   impacto no texto.
2. **`blpr2026robust` com venue incompleto e ano errado**: `@misc` com
   `howpublished={Lecture Notes in Computer Science}` e `year={2027}` renderiza
   "Lecture Notes in Computer Science, 2027" sem conferência — parece
   referência "do futuro". É MICAI 2026 (Springer LNCS, online 2026-11-04).
   Também havia U+00A0 no título.
3. **Quatro fundacionais citados como arXiv** (`saycan`, `react`, `palme`, `rt2`)
   com venues de primeira linha (CoRL/ICLR/ICML) — não é erro factual, mas é
   fraqueza evitável em submissão.
4. **Afirmação textual dependente de status de publicação**: `related_work.tex`
   l. 52 diz "for UAVs, the only published cascade is Patrol Agent" — Patrol
   Agent é de fato publicado (ICRCV 2024, IEEE); PEACE (`peace2026planner`) é
   workshop ICRA 2026 sem DOI e Agentic UAVs (`agentic2025uavs`) consta apenas
   no arXiv (indica SmartTech 2025, sem registro Crossref). A afirmação se
   sustenta com os dados verificados.
5. **`see2025point`** carregava `eprint`/`archivePrefix` numa `@inproceedings`
   (resíduo); IEEEtran ignora, mas é inconsistente. Removido na correção.
6. Preprints sem versão publicada (8): `sapkota2025vla`, `simple2026yet`,
   `agentic2025uavs`, `warefly2026vla`, `how2024can`, `authguard2026r`,
   `adaptive2025detector`, `peace2026planner`. Todos existem no arXiv com
   autores/título idênticos ao `.bib`. Nenhuma fabricação detectada.
7. Sem duplicatas de chave; sem citação a chave inexistente
   (`\bstctlcite{IEEEexample:BSTcontrol}` resolve para a entrada de controle).
