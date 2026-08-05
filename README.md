# NPL Drone — Artigo

Artigo científico em LaTeX, formatado de acordo com o padrão IEEE.

```mermaid
flowchart LR
    S["Seções LaTeX"] --> M["main.tex"]
    B["Referências BibTeX"] --> M
    F["Figuras e tabelas"] --> M
    M --> V["Validação"]
    V --> P["Artigo IEEE em PDF"]
```

Este repositório mantém o texto publicável. Código, configurações e
evidências experimentais pertencem ao repositório `npl-drone-tracking`.
