# Parecer do revisor-texto sobre a rodada #133 (2026-12-05)

Veredito: pronto com ajustes menores; Abstract acima do limite IEEE (~300 palavras).

Aplicado no commit seguinte a este arquivo (texto apenas, nenhum numero novo):
- rotulos dos bracos do sweep unificados ("Sweep (first hit)" / "Sweep (full grid)", como na figura); "variants" no texto corrido; "full grid" sem "whole grid";
- ordem das tres ameacas igual na Introduction, Discussion e Conclusion (coordenada do VLM-only, regra de parada, geometria);
- "hypotheses" -> "tests" para a familia k=4; "the sweep" qualificado como "full-grid sweep" onde ambiguo;
- Methodology: "two conditions without VLM" -> YOLO-only e sweeps; "none alters the pre-registered hypotheses (Amendment 2 adds one contrast)"; 60 missoes na c02; "we declared";
- Limitacao (ii) reescrita para nao contradizer o empate em SR; casas decimais de TTD alinhadas com a Table II;
- frases longas ou ambiguas reescritas (Intro, Results, Discussion, Conclusion); `\texttt{c01}`/`\texttt{c02}`; "Both facts stand" removido; "SAR" sem sigla;
- Appendix: erratas ligadas a "Amendment 1/2" do corpo.

Nao aplicado:
- Abstract continua acima de 250 palavras (~285): cortar mais custaria resultado ou limite; decisao do pesquisador.
- `\texttt` -> `\tool` nos caminhos longos do Appendix (nao gera Overfull hoje).
- Padronizar "11.0"/"11.00"/"11" (aceitavel; tabela com duas casas).
- Itens fora do escopo do revisor, ja reportados na rodada: boots por seed (MF-5), Positioning "evaluated in closed loop" contra o titulo, tabela.tex do agregador com rotulos antigos.

Erro do parecer: estimou 30 a 35 linhas de folga na ultima pagina; a folga real e de ~4 linhas (medida na renderizacao).
