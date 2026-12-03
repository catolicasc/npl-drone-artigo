# Comparação: manuscrito atual vs. PDF inicial (`missionagent_uav_search.pdf`)

Issue #22. Data: 2026-12-03. Fontes: `missionagent_uav_search.pdf` (gerado em
27/10/2026, 6 páginas, 12 referências) e `root.pdf` atual (commit `e8d4d10`,
6 páginas, 36 referências).

## 1. Resumo executivo

O parecer externo está certo: **o manuscrito atual é um rascunho e o PDF
inicial era um artigo completo**. Na reescrita feita entre 27/10 e 02/12 o
repositório git ficou só com Introduction + Methodology (a fonte LaTeX das
demais seções nunca foi commitada; saiu do Overleaf), e as seções de
resultados foram perdidas. O trabalho desde então (Related Work com 36
referências, Table I, figuras vetoriais, matriz de evidências) **somou**, mas
não repôs o que faltava. Hoje o artigo termina no protocolo experimental, sem
Results, Discussion e Conclusion, com autores placeholder ("Albert Author")
e com um cabeçalho vazio "E. Referencia".

A boa notícia: tudo o que falta está no PDF inicial e pode ser recuperado por
transcrição (texto extraído com `pdftotext`, legível e completo). A decisão
difícil é o que fazer com os **números** de outubro, porque os dados brutos
(Postgres `experiment_events`, 9 + 5 missões) estavam no ambiente Linux antigo
e não existem nesta máquina (sem `docker`, sem volume `pgdata`, só 8 pastas de
`runs/search_evidence/` de agosto–setembro).

## 2. Seção a seção

| Seção | PDF inicial (27/10) | Atual (03/12) | Veredito |
| --- | --- | --- | --- |
| Título | "…Autonomous UAV **Search** Missions…" | "…**Search-and-Rescue** Missions…" | decidir (ver §4.4) |
| Autores | Luiz Almeida Júnior¹, Marco A. S. Teixeira² (PUCPR, e-mails) | "Albert Author / Bernard D. Researcher" (template ieeeconf) | **perdido; corrigir já** |
| Abstract | com resultado: 9 missões, 100% auto-reportado vs. 44% com evidência, baseline 1/3 | só promessa ("We evaluate…") | perdido (depende de §4.1) |
| Index Terms | 6 termos | ausentes | perdido; recuperar |
| I. Introduction | 5 contribuições; rodapé com URL do repositório | igual, rodapé sem URL | ok (URL: repo privado, #20) |
| II. Related Work | 4 subseções curtas, 12 refs, Table I com 6 sistemas | 7 subseções, 36 refs, Table I com 16 sistemas | **melhorou**; manter o atual |
| III-A Arquitetura, tools | 12 tools + parágrafo "division of labor" (VLM decide, tools executam; clamp; landing policy pode recusar) | 12 tools, sem o parágrafo | parágrafo perdido; recuperar (é o que explica as guardas) |
| III-B Safety limits | clamp + "landing policy can additionally refuse a request based on mission state" | "rejected with a diagnostic" (errado, ver matriz #16) | o **PDF inicial estava certo** sobre o código; recuperar texto |
| III-C Ambiente | Isaac 6.0.1, PX4 1.14.4, Fast DDS, 10 pessoas animadas em 40×40 m, câmera 960×540 15 Hz 25°, 18 mm | sem versões, "flat scenario" | regressão; recuperar e atualizar (Isaac 6.2, cenário deslizamento, sensores) |
| Fig. 3 | drone no sim + frame da câmera com detecção YOLO (conf. 0,81) | drone + pessoa (renders antigos) | regressão; refazer com D455 + frame real de detecção |
| III-D Protocolo | 2 condições (MissionAgent n=9; fixed pipeline n=5, 2 excluídas), budget 25, densidade 10, eventos no Postgres | só o prompt e o critério | perdido |
| III-E Métricas | self-reported vs. detection-evidenced; actions; duration; time to first detection; Wilson 95% | ausente | perdido |
| Table II | parâmetros (VLM GLM-4.5V, YOLOv8n 0,35, versões) | ausente | perdido |
| III-F Limitations | 1 parágrafo honesto (sim, 1 densidade, sem ablação, sem ground truth, VLM terceiro, sem replanejamento testado, sampling não logado) | ausente | perdido; recuperar (revisores valorizam) |
| IV. Results | Tables III–IV + 3 observações + worked example | ausente | perdido |
| V. Discussion | 3 claims (self-report não é evidência; onde a detecção acontece; custo do raciocínio) | ausente | perdido |
| VI. Conclusion | + future work (ablação de percepção, densidades, plataforma real, obstáculos, multi-UAV) | ausente | perdido |
| "E. Referencia" | — | cabeçalho vazio antes das referências | lixo; remover |
| Referências | 12 (SayCan, ReAct, PaLM-E, RT-2, UAV-VLA, ChatGPT for robotics, Code as Policies, Liu 2026, surveys) | 36 verificadas | melhorou; faltam 4 do inicial (ver §3) |

Contagem: 4 partes melhoraram (Related Work, Table I, Figs. 1–2, bibliografia);
**11 partes perdidas**; 2 regressões (ambiente, Fig. 3); 2 erros novos
(autores placeholder, "E. Referencia").

## 3. O que o PDF inicial tinha e o atual não cita

Referências do inicial ausentes no `ref.bib` atual: Wu et al. 2025 (survey
LVLM, CVPRW), Vemprala et al. 2024 (ChatGPT for Robotics, RA-L), Liang et al.
2023 (Code as Policies, ICRA), Liu et al. 2026 (NL control of UAVs, Proc.
IMechE G), Liu et al. 2025 (survey de ataques a LVLMs, TNNLS). As três do
meio são canônicas para "API-library / code-generating policies" e devem
voltar à subseção de agentes.

## 4. Decisões do pesquisador

### 4.1 Os números de outubro (a decisão que define o artigo)
Os resultados do PDF (9 missões MissionAgent, 3 baseline, GLM-4.5V hospedado,
Isaac 6.0.1, cenário plano) foram medidos com o `v2_experiment_recorder` em
Postgres, no ambiente antigo. Nesta máquina não há banco, volume nem export
CSV; `experiments/outputs/` está vazio. Opções:
- **(a) Recuperar os dados.** Se o volume `pgdata` ou um dump existir em outro
  lugar (backup do Linux, Overleaf com CSV, notebook `analyze.ipynb`
  executado), os números voltam com rastreabilidade e o artigo volta a ser
  completo hoje. **Pergunta: existe esse backup?**
- **(b) Manter como piloto declarado.** Repor as seções IV–VI com os números
  de outubro rotulados "preliminary evaluation (October 2026, hosted
  GLM-4.5V, flat scenario)", mantendo a descoberta central (auto-relato
  infla 2×), e substituir pela campanha c01 quando ela rodar. Risco: um
  revisor pede os logs e não temos.
- **(c) Reescrever só como protocolo** (estado atual) e esperar a c01. É o
  que o parecer externo chamou de rascunho; só vale se a c01 sair antes do
  prazo de submissão.

Recomendação: **(b) agora, migrando para dados da c01 assim que existirem**,
porque a descoberta "self-report vs. evidence" é a contribuição empírica mais
forte que temos e o PDF inicial já a formulou bem; a c01 vai reproduzi-la com
ground truth e os três modos de percepção.

O que sobrou localmente: 8 pastas em `npl-drone-tracking/runs/search_evidence/`
(15/08 a 01/09/2026), cada uma com o frame PNG e o JSON da detecção (pose,
yaw, confiança). A de 01/09 tem confiança 0,8107 e é exatamente a Fig. 3(b)
do PDF. Isso sustenta a existência das detecções, mas não reconstrói as 9
missões (não há os eventos `started/finished` nem os `complete_task`).

### 4.2 Fonte LaTeX das seções perdidas
Se o projeto Overleaf ainda existir, exportar o `.zip` e commitar
`sections/experiments.tex`, `results.tex`, `discussion.tex`, `conclusion.tex`
e as tabelas. Se não, eu transcrevo do PDF (texto já extraído, 1 h de
trabalho) e marco cada número com `% fonte: missionagent_uav_search.pdf`.

### 4.3 Safety limits: o PDF inicial estava certo
O texto de outubro descreve o clamp e a política de pouso que recusa sem alvo
confirmado, exatamente o que o código faz (matriz #16/#18). A versão atual
regrediu para "rejected with a diagnostic". Recuperar o texto do PDF resolve
dois itens da #20 de graça.

### 4.4 Título e SAR
O inicial dizia "Search Missions" e, nas limitações, "motivated by SAR but not
a SAR system". O atual diz "Search-and-Rescue" no título e o código agora tem
vítimas por zona e cenário de deslizamento. Ou o título volta a "Search
Missions" (honesto para os dados de outubro) ou o artigo assume SAR e a
avaliação passa a ser a c01 no deslizamento. Combina com a decisão 4.1.

## 5. Plano de recuperação (depois das decisões)
1. Corrigir autores/afiliações, Index Terms, remover "E. Referencia" (10 min).
2. Recuperar III-A (division of labor), III-B (texto correto), III-C
   (versões; atualizar para Isaac 6.2 + cenário + sensores), III-D/E/F,
   Table II (30 min de transcrição + atualização).
3. Recuperar IV–VI com os números de outubro rotulados como piloto, ou com
   placeholders `% TODO(c01)` se a decisão for (c).
4. Refazer Fig. 3 com a D455 e um frame real de detecção.
5. Trazer de volta as 4 referências canônicas e citá-las em II-A/II-B.
6. `revisar-texto` em tudo; `revisar-artigo` para cruzar com o código atual
   (o ambiente mudou desde outubro).
