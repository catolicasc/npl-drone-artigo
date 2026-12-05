# Parecer de texto — aplicação dos seis must-fix (2026-12-05)

Agente: `revisor-texto`, sobre o diff não-commitado dos must-fix MF-A a MF-F.
Veredito: **pronto com ajustes menores** — 23 achados, todos aplicados exceto
os encaminhados a outros agentes.

Estado após aplicação: **8 páginas**, 0 erros LaTeX, 0 `Overfull`, 0 referência
ou citação indefinida, 40 `\bibitem` casados com 40 `\cite`, 0 aviso de BibTeX.

## Achados importantes aplicados

1. **Contribuição (ii) autocontraditória.** A oração relativa "in which" sobrou
   da versão anterior e passou a afirmar que o piloto não achou ganho *dentro
   da medição pré-registrada*. Reescrita como "run after a pilot whose
   criterion saturated and found no gain".
2. **Métrica com dois nomes.** "false confirmations" nos trechos novos contra
   "false positives (FP)", que é o termo definido em `methodology.tex` e o
   rótulo da coluna da Tabela II. Uniformizado em 4 lugares (abstract,
   introduction, results, conclusion). Mantida a única ocorrência que descreve
   o *evento*, não a métrica: "a false confirmation ends the sweep".
3. **TTD com duas precisões.** `19.60`/`25.89`/`31.24` contra 1 decimal na
   Tabela II. Padronizado em 1 decimal (a 2ª casa não é defensável com s.d. de
   9.4 s).
4. **Legenda da Tabela II** com tempo verbal misto ("stops … and covered").
5. **Legenda da Tabela III**: "H3e2 is Amendment 2's own family" era erro de
   categoria (H3e2 é hipótese) → "forms".
6. **Conclusão**: "What the cascade buys is … VLM cost" dizia literalmente que
   a cascata compra custo; "its successes" ambíguo; o braço emendado aparecia
   sem antecedente. Reescrita.
7. **Parágrafo "What the sweep's 0/12 measured"**: "first ring at 3 m" sugeria
   raio horizontal quando 3/6/9 m são **altitudes** (e a frase seguinte diz
   "not the altitude"); "6 s slower" não dizia *em quê* (é TTD, não tempo de
   missão, que difere 16,5 s); vírgula serial; `\emph{not}` removido.
8. **Parágrafo do artefato y/10**: era o único da Seção IV sem run-in head;
   `$y$` usado sem definição. Ganhou `\textbf{A caveat on VLM-only.}` e
   reestruturação.
9. **Discussion**: "artefact" era a única grafia britânica do artigo;
   "the cascade is two contributions" colidia com a lista de contribuições da
   Introdução → "helps in two ways".
10. **Referência cruzada imprimindo "Section D".** `\ref` a uma subseção do
    apêndice resolvia para a letra D, e o leitor procurava uma Seção D
    inexistente (as do corpo são I–VI). Ponteiro e `\label` órfão removidos.
11. **Sete linhas frouxas (`badness 10000`) no parágrafo de comandos**, criadas
    por mim ao trocar os dois blocos `verbatim` por prosa: tokens `\texttt` de
    35–45 caracteres sem ponto de quebra. Resolvido com `\allowbreak` após cada
    `-` e `_` mais `\raggedright` no parágrafo. Também corrigida a prosa, que
    dizia que *um* comando "valida e depois roda" quando são duas invocações.

## Menores aplicados

`subcaption` carregado e nunca usado (removido); `\bottomfraction` e
`bottomnumber` eram no-op (todos os floats são `[t]`); "n/a: not applicable" na
legenda da Tabela I ficou órfão após a saída de SELP, Safety Chip e LLM code
judge; "evaluated in closed loop" no Positioning contradizia o `$\circ^{e}$`
que eu mesmo pusera na linha da tabela; `Sec.~` isolado contra 21 "Section~";
`p=1.00` no abstract contra `1.0000` na tabela; `run\_` impresso solto;
vírgula serial; pontuação do IoU no abstract; "it" ambíguo ("with tool results
returned to it" → "to the VLM"); "turning an objective … remains open" →
"how to turn"; abstract de 254 palavras reduzido.

## Compressões minhas que atropelaram informação — restauradas

1. **"24 of 48 confirmations" sem explicação.** Eu havia cortado o motivo de
   metade não ser pontuável tanto da Methodology quanto dos Results.
   Restaurado como "the 24 of 48 confirmations with one unambiguous box".
2. **"within 15 m" perdeu "(horizontal)"**, deixando o critério do piloto
   ambíguo em 3-D — e é justamente o critério que o artigo critica.
3. **BLPR perdeu o número que fazia o argumento.** Sem "0.881 at 1 205 ms for
   the VLM on every plate", a cascata parecia apenas mais lenta, quando o ponto
   é ser mais barata que VLM-sempre. Restaurado.
4. Financiado por: remoção do ponteiro "Section D" (−40 caracteres) e da
   repetição tripla de "declared before its first mission" em
   `methodology.tex` (−38).

## Terminologia: decisão

"person search" × "victim search" **não** foi uniformizado em bloco, seguindo a
recomendação: "person search" é o termo da literatura e descreve o que os
*outros* fazem. Trocado apenas onde a frase descreve a tarefa **deste** artigo
(`related_work.tex`, Positioning). Mantido em: a crítica a COME-robot/ExploreVLM,
a coluna `Person` e a legenda da Tabela I, e o título do bloco "Person detection
and hybrid perception". O glossário do projeto
(`.zcode/skills/_shared/glossario.md`) foi atualizado para registrar a decisão
em vez de reverter o artigo.

"Amendment~2" em prosa, `[A2]` só como rótulo de tabela, e "the amended sweep"
como forma fixa na prosa.

## Encaminhado (não aplicado)

- **`bibliotecario`**: 11 entradas sem `\cite` no `ref.bib`
  (`autonomous2026search`, `autonomous2026unmanned`, `cl2025cotnav`,
  `light2024weight`, `liu2025attacks`, `omnidrones2023efficient`,
  `saro2024space`, `uav2026flow`, `uni2024yolo`, `versualrl2026closed`,
  `wu2025survey`) — não imprimem nada, só higiene; e confirmar
  `blpr2026robust` (MICAI/LNCS) sem `series`/`publisher`.
- **`revisor-par`**: se "executed perception" no abstract deve virar "mission
  execution" (muda o escopo da afirmação, não a redação); a escolha de a
  Conclusão omitir o 0/12 pré-registrado e citar só o braço emendado; a
  remoção das 4 linhas da Tabela I; e o fato de `methodology.tex:166` dar
  $p=0.28$ para 12/12 contra 12/12 na não-inferioridade enquanto a Tabela III
  dá $p=1.0000$ para H3e2 (testes diferentes, mas o leitor cruza os dois
  números na mesma página).

## Métricas finais

```
paginas: 8 (teto ICUAS: 8)
erros LaTeX: 0 | Overfull: 0 | undefined ref/cite: 0
bibitem: 40 | \cite distintas: 40 | orfas em qualquer direcao: 0
Underfull hbox badness 10000: 7 (eram 14; as 7 do paragrafo de comandos sairam)
floats: 7 | figuras: 3 (arquitetura, cenario, quadro confirmado)
```
