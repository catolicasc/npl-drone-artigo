# Parecer do revisor-texto sobre a rodada 3 da #133 (2026-12-05)

Veredito: pronto com ajustes menores (sem erro de LaTeX, sem citacao indefinida).

Aplicado no commit seguinte: `--protocolo` com dois tracos (`-{}-`); limitacao (iv) enxuta e com
"YOLO-only"; media e desvio da grade (52,93 s, SD 1,14 s) e definicao de "projection"; fallback do
VLM sem aposto ambiguo; datas com `\mbox`; quebras em `\texttt`; Amendments 1--2 ligadas a A1--A2;
redundancia do PEACE no Related Work; "UAV SAR" -> "UAV" na Table I.

Nao aplicado / decisao do pesquisador:
- Altura minima (0,31 m) retirada do texto: lida ao lado de z = -0,022 m parece contraditoria
  (a aeronave no solo teria altura <= 0). Conferir o significado de `agl_min_m` antes de restaurar.
- O parecer sugeria cortar o recap do Positioning; mantido (posicionamento e a fraqueza apontada pelos revisores).
- Conferencia de numeros e de celulas da Table I contra as fontes: fora do escopo (bibliotecario / revisar-artigo).
