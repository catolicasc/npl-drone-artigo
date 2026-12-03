# Parecer do revisor-texto — corte para 6 páginas (#29), 2026-12-03

- **Revisor:** agente `revisor-texto` (Claude), acionado pelo orquestrador (Fable) após o corte.
- **Alvo:** branch `exec/corte-6-paginas-29` do `npl-drone-artigo` (base `52cd895`), `root.pdf` com 6 páginas.
- **Veredito:** pronto com ajustes menores; LaTeX limpo (sem `\ref`/`\cite` quebrados).

## O que o corte fez (orquestrador)

| Item do #29 / plano do parecer #25 | Estado |
| --- | --- |
| Fundir Tables III–IV (outcomes + custo VLM) | feito (Table II); coluna SR omitida (12/12 em todas, dito na legenda) |
| Fundir Results + Discussion | feito (`sections/results.tex`, "Results and Discussion"; `discussion.tex` removida) |
| Remover Table II (parâmetros) | feito; VLM, fallback, detector e limiar foram para a prosa do protocolo |
| IEEEtran + `@IEEEtranBSTCTL` (et al. > 3 autores) | feito; `\bstctlcite` definido no preâmbulo (ieeeconf não o tem); arXiv IDs em `howpublished`; nomes de conferência abreviados; `publisher = {IEEE}` redundante removido; siglas/nomes próprios protegidos com chaves; autores de `evidence2026fusion` como nomes literais |
| Higiene ieeeconf | `fancyhdr`, `color`, `adjustbox`, `times`, `amsmath` removidos; `fontenc` T1; `caption` com `labelsep=period` e tabela em versalete para devolver o formato da classe (o `subcaption` o sobrescrevia) |
| Table I ancorada | fica no topo da página 3, logo após o fim da Related Work |
| Enxugar Intro / Related Work / Limitations / Conclusion | feito; Related Work em parágrafos temáticos sem `\subsection`; Metodologia fundiu arquitetura + limites de segurança |
| Figura de resultados (SR / TTD / passos) | removida: SR constante e passos constantes não acrescentavam à Table II |
| Fig. 1 e Fig. 3 (decisão #31) | mantidas; Fig. 1 passou de `figure*` para largura de coluna (legibilidade reduzida: ver pendências) |

Referências citadas: 37 (eram 40; saíram ViSA, Look-then-Guide e OmniDrones com as frases cortadas; Uni-YOLO já não era citada).

## Itens do parecer aplicados

1, 2, 3, 4, 5, 6, 7, 8, 9, 10 (macro `\tool` com `\allowbreak` após `_`), 11, 12 (sem `\resizebox`; "Mission (s)" → "Time (s)"; SR fora da tabela), 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 (título de `saycan`; "Liu" sem et al.).

## Itens não aplicados / encaminhados

- 25: `evidence2026fusion` — autores indianos com inicial como sobrenome; mantidos como nomes literais entre chaves (renderiza "Mohamed Rafee M et al."), conforme IEEE Xplore → bibliotecário confirma.
- 25: `blpr2026robust` renderiza ano 2027 (LNCS) → bibliotecário verifica.
- Fora do escopo do revisor (encaminhar a `revisar-artigo`): "deterministic collision check … is decisive" sem número; fixed sweep "stopped after 4.2 ± 3.2 points" vs 24 pontos (interrompe ao detectar: dizer explicitamente); células "?" da Table I.

## Pendências de decisão do pesquisador

- **Fig. 1** em largura de coluna ficou pequena (rótulos pouco legíveis). Opções: (a) remover (recomendação do parecer Antigravity #25, ~0,2 página livre); (b) voltar a `figure*` e cortar ~0,2 página em outro lugar; (c) redesenhar a figura em layout vertical. Decisão em #31.
- **Fig. 3** mantida; se o PDF precisar de folga, é a reserva (~0,2 página).
