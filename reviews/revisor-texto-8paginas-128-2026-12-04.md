# Parecer do revisor-texto — rodada de 8 páginas (#128), 2026-12-04

Sobre `a8c3a8a` (artigo, branch `exec/sonnet-8-paginas-128`). Veredito: pronto com ajustes menores; sem bloqueantes. 8 páginas, sem `Overfull \hbox`.

Aplicado (commit seguinte): ordem e verbos do parágrafo de cascata; "percentage points"; métrica de similaridade nomeada (Levenshtein, conforme a ficha); "78 ms" como latência do pipeline completo (a ficha dá o pipeline, não só o verificador, então a sugestão "the verifier adds 78 ms" não foi adotada); "action level"; escopo da Introdução; "merely a detected person"; E5 reescrito; verbos nas frases de Commands; frase de abertura da subseção de versões; "Section~4", "exclusions", "HTTP~429", "manifest", "exactly", "run identifier".

Não aplicado, com motivo:
- `\cite` de HERIDAL: não há entrada no `ref.bib` (bibliotecário, #90).
- Fonte de 6 pt nos comandos, `\texttt` nos IDs de run e `\label` do apêndice: margem de espaço/ieeeconf; `\ref` de apêndice único não numera em `ieeeconf`.
- "the judge still only proposes a verdict" (generating2025robot): mantida a redação original, já verificada em rodadas anteriores.
- Conferência de mérito dos números novos (adaptive2025detector, blpr2026robust, what2026guard, generating2025robot) e de "41.3 %" de OT-SAR: bibliotecário/revisar-artigo.
