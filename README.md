# conteudo-instagram-carrosseis-stories

Skill Agent multi-arquivo em PT-BR para planejar, estruturar, escrever e auditar **carrosséis de alta retenção, sequências narrativas de Stories, posts estáticos, infográficos, memes, legendas SEO e funil editorial** no Instagram (padrões 2025-2026). Otimizada para economia de janela de contexto (carregamento progressivo).

**Tipo:** Skill Agent (opera em etapas obrigatórias com gates de validação e carregamento progressivo de referências para economizar janela de contexto).

**Idioma:** Português do Brasil (PT-BR).

## Estrutura da Skill

**4 referências principais**, **4 sub-referências** (`references/sub/`), **3 templates** e **1 linter Python** (total: 16 arquivos, incluindo SKILL.md, README.md, LICENSE e .gitignore):

```text
conteudo-instagram-carrosseis-stories/
├── SKILL.md
├── README.md
├── LICENSE
├── .gitignore
├── references/
│   ├── algoritmo-metricas-e-specs-2026.md
│   ├── carrosseis-de-alta-retencao.md
│   ├── stories-e-sequencias-narrativas.md
│   ├── posts-legendas-series-e-funil.md
│   └── sub/
│       ├── psicologia-da-atencao-e-copy-de-capa.md
│       ├── formatos-de-carrossel-e-blueprints.md
│       ├── roteiros-de-stories-de-conversao-e-caixinhas.md
│       └── diagnostico-de-metricas-e-arvores-de-decisao.md
├── templates/
│   ├── briefing-post-instagram.md
│   ├── roteiro-carrossel-slide-a-slide.md
│   └── sequencia-stories-diaria.md
└── scripts/
    └── ig_lint.py
```

## Como Usar

1. **Acionamento direto:** peça carrossel, sequência de Stories, post estático, legenda SEO, série editorial ou diagnóstico de métricas.
2. **Carregamento progressivo:** o agente lê `SKILL.md`, abre apenas as `references/` necessárias (aprofundando em `references/sub/` sob demanda) e entrega no formato de `templates/`.
3. **Gate Anti-Óbvio (Teste do Especialista):** todo conteúdo passa pelo filtro que corta platitudes e conselhos genéricos antes da entrega, respeitando o orçamento de palavras por tipo de slide (`10-20 palavras` em slides de impacto; `20-35 palavras` em cards educativos de `Saves`; capa `<= 8` palavras).
4. **Validação local (`scripts/ig_lint.py`, Python 3 stdlib, zero dependências):**

```bash
python3 scripts/ig_lint.py --help
python3 scripts/ig_lint.py meu-post.json
python3 scripts/ig_lint.py meu-post.txt --json
python3 scripts/ig_lint.py meu-post.json --strict
```

Verifica janela dos **125 chars** (`... mais`), teto de **5 hashtags** (legenda + comentários), orçamento de palavras (`10-20 palavras` em impacto; `20-35 palavras` em cards educativos de `Saves`; capa `<= 8`), **AI slop PT-BR** (incluindo antítese clichê de IA e abstrações vazias de coach), **Unicode invisível** e placeholders `{{seu dado}}`.

## Fronteiras com Skills Irmãs (Suíte Tiagoworks)

- **`design-grafico-e-direcao-de-arte`:** identidade visual, paleta, tipografia, composição gráfica e direção de arte.
- **`roteiros-de-video-curto`:** roteiros falados de Reels, TikTok e YouTube Shorts.
- **`copy-de-vendas-e-conversao`:** copy comercial avulsa, páginas de venda, anúncios e propostas fora do Instagram.

## Licença e Créditos

Licença **MIT** (`LICENSE`), `Copyright (c) 2026 Tiagoworks`. Inspirada estruturalmente (sem cópia literal) nos projetos MIT `coreyhaines31/marketingskills`, `Jakeschincariol/instagram-agent-skill`, `social-media-skills/instagram-carousel-skill` e `social-media-skills/instagram-skill`.
