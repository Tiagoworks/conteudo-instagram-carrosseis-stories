---
name: conteudo-instagram-carrosseis-stories
description: "Skill Agent Conteúdo Instagram (Carrosséis, Stories e Posts): planeja, estrutura e escreve carrosséis de alta retenção, sequências narrativas de Stories, posts estáticos, memes, photo dumps, legendas com SEO (janela de 125 chars, teto de 5 hashtags, Alt Text), séries editoriais, funil 3:2:1 e diagnóstico de métricas 2025-2026 em PT-BR, com linter Python determinístico. Acione para criar ou revisar carrosséis, capas, slide 2, Stories diários ou de venda para DM, caixinhas, enquetes, legendas, calendários de pilares ou auditar alcance e retenção no Instagram. Não use para design gráfico/direção de arte (design-grafico-e-direcao-de-arte), roteiros de Reels/TikTok/Shorts (roteiros-de-video-curto), copy comercial avulsa (copy-de-vendas-e-conversao) nem humanização pura de texto fora do Instagram (escrita-humana-sem-ia-ptbr). Otimizada para economia de janela de contexto (carregamento progressivo)."
---

# Conteúdo Instagram: Carrosséis, Stories e Posts

Produza peças prontas para publicar no Instagram em PT-BR (sinais e benchmarks 2025-2026), carregando referências sob demanda e validando legendas/carrosséis em `scripts/ig_lint.py`.

## Execução em Etapas com Gates e Loops

Execute todo pedido (carrossel, sequência de Stories, post estático, legenda SEO, calendário `3:2:1` ou auditoria de métricas) nas **3 etapas obrigatórias abaixo**, calibrando a profundidade ao formato pedido, com **gate binário (`PASS`/`CORRIGIR`)** por etapa e **loop cirúrgico só na etapa reprovada** (até **2 rodadas** por etapa). Abra apenas as referências exigidas pela etapa na tabela abaixo e puxe sub-referências autonomamente sempre que surgir necessidade técnica (conformidade de IA, originalidade, automação de DM ou diagnóstico).

1. **Etapa 1 (Pauta, Sinal Único, Specs e Abertura):** defina formato, **1 único sinal principal** (`Sends per Reach`, `Saves`, `Watch/Dwell Time`, `Likes per Reach` ou `DM Keyword`), specs e safe zones (Feed vertical `3:4` `1080 x 1440 px` ou `4:5` `1080 x 1350 px`, margem lateral `>= 60 px`; Stories `9:16` `1080 x 1920 px`, área segura `950 x 979 px` e legendas em vídeos falados, conforme `references/algoritmo-metricas-e-specs-2026.md`), capa editorial limpa `<= 8` palavras e **Slide 2 como segunda capa** (ou gancho do Frame 1 nos Stories).
   - **Gate 1 (`PASS`/`CORRIGIR`):** sinal único travado, capa limpa sem cara de anúncio e Slide 2 (ou abertura) entregando a promessa de imediato.
2. **Etapa 2 (Corpo/Frames, Ritmo, CTA Único e Gate Anti-Óbvio):** redija o corpo em `templates/` com `{{seu dado}}` para métricas ausentes, respeitando faixa de carrossel (mín. 4 slides; 7-10 ideal; 20 app / 10 API), `10-20 palavras` para slides de impacto/transição e **`20-35 palavras`** quando necessário para encaixar cena real, mecanismo ou exemplo prático em carrosséis educativos de `Saves`, re-gancho no meio e **1 CTA único** (`references/carrosseis-de-alta-retencao.md`).
   - **Gate 2 (`PASS`/`CORRIGIR` + Gate Anti-Óbvio / Teste do Especialista):** todo slide educativo/de salvamento deve trazer ao menos **1 mecanismo real, cena cotidiana específica (horário/situação/comportamento) ou teste/ação concreta**, reprovando com `CORRIGIR` se alguém de fora do nicho escreveria igual sem estudar o tema; confirme ritmo, voz humana PT-BR e 1 CTA único.
3. **Etapa 3 (Legenda SEO, Alt Text, Hashtags e Validação `ig_lint.py`):** feche gancho + frase-chave nos **125 chars** iniciais, legenda de carrossel **< 60 palavras**, **3-5 hashtags** somando legenda + comentários e **Alt Text** manual (`references/posts-legendas-series-e-funil.md`). Em legendas/carrosséis, salve em `.json` ou `.txt` (`[SLIDE 1]`, `[LEGENDA]`, `[COMENTÁRIOS]`) e rode `python3 scripts/ig_lint.py <arquivo>` (`--json` ou `--strict`). Sem Python no ambiente, faça revisão manual visível dos 5 itens críticos. Em Stories, estáticos ou diagnóstico, feche com checklist `PASS`.
   - **Gate 3 (`PASS`/`CORRIGIR`):** zero erros bloqueantes no `ig_lint.py` (ou checklist completo aprovado). Se der `CORRIGIR`, execute loop cirúrgico só na etapa reprovada até fechar `PASS`.

## Mapa de Roteamento Progressivo

Carregue quantos arquivos forem necessários. Use **Quando abrir** para acionar cada referência pela necessidade técnica real.

| Arquivo | Quando abrir | O que você encontra lá dentro |
| :--- | :--- | :--- |
| `references/algoritmo-metricas-e-specs-2026.md` | Validar algoritmo, 5 sinais, specs (`3:4`/`4:5`/`9:16`), safe zones, benchmarks ou checklist de publicação. | Sinais de Mosseri, Connected vs. Unconnected, 4 princípios set/2026, recursos 2024-2026 (originalidade abr/2026, teto 5 hashtags, rótulo IA dez/2026), benchmarks (Buffer, Socialinsider, Metricool, mLabs BR, Stories), dimensões, safe zones, regra 3-4s, fórmulas e checklist positivo de alcance. |
| `references/carrosseis-de-alta-retencao.md` | Criar, revisar ou auditar carrossel (swipe, capa, Slide 2, ritmo, re-gancho, CTA). | Swipe Investment, capa editorial `<= 8` palavras, Slide 2 (*re-serving*), faixa 4-20 slides, alternância visual, payoff cedo, tabela rápida de formatos, CTA único e `{{seu dado}}`. |
| `references/stories-e-sequencias-narrativas.md` | Planejar Stories diários, retenção inicial, vídeos no mudo, stickers, sequências ou funil DM. | Mix 40-30-20-10, volume (1-5 densos / 6-13 narrativos), estética nativa, arco narrativo, escada de fricção de stickers, *Follow-Through* 24h, Link Sticker, Destaques (5-7), 5 sequências e funil DM. |
| `references/posts-legendas-series-e-funil.md` | Produzir estáticos, infográficos, memes, Photo Dumps, legendas SEO, funil `3:2:1` ou voz anti-IA. | Matriz de estáticos/memes/Photo Dumps, regra 125 chars, tamanho de legenda (<60 carrossel), SEO + 3-5 hashtags + Alt Text + local, `3:2:1`, 4-1-1, últimos 9 posts, séries e higiene anti-slop PT-BR. |
| `references/sub/psicologia-da-atencao-e-copy-de-capa.md` | Capa genérica/anúncio, Slide 2 fraco, gerar 10 variações ou melhorar abertura de 125 chars. | Gatilhos éticos, 10 estruturas sintáticas `<= 8` palavras, 3 eixos, moldes de Slide 2, tabela Antes/Depois e checklist de clareza. |
| `references/sub/formatos-de-carrossel-e-blueprints.md` | Escolher entre os 9 frameworks, usar Estrutura Pixar ou montar carrossel slide a slide. | 9 frameworks completos, Estrutura Pixar (7 batidas) e 6 blueprints slide a slide com função, visual e micro-loops. |
| `references/sub/roteiros-de-stories-de-conversao-e-caixinhas.md` | Venda no Direct sem tom de anúncio, aquecimento 3 dias, caixinhas, URL nativa ou automação oficial de DM. | Sequência 6 frames para DM, aquecimento 3 dias, 4 tipos de caixinha, 5 scripts naturais de DM, Link Sticker nativo, conformidade API Meta (24h/7d, limites/h) e checklist anti-anúncio. |
| `references/sub/diagnostico-de-metricas-e-arvores-de-decisao.md` | Analisar Insights, queda de alcance/retenção, revisão semanal, testes A/B ou conformidade IA/originalidade. | Árvores de decisão ("se X caiu e Y subiu, faça Z") para carrosséis e Stories, protocolo semanal 15 min, testes A/B de variável única e conformidade (IA dez/2026, originalidade abr/2026, orgânico, Arquivar). |
| `templates/briefing-post-instagram.md` | Planejar peça nova sem formato, público, tema ou sinal fechados. | Ficha executável: formato, funil, pilar, série, sinal único, SEO, proporção, áudio, `{{seu dado}}`, CTA e Alt Text. |
| `templates/roteiro-carrossel-slide-a-slide.md` | Entregar roteiro completo de carrossel pronto para Canva/Figma. | 10 opções de capa `<= 8` palavras, tabela slide a slide, legenda SEO (<60 palavras, 125 chars), Alt Text, hashtags e checklist. |
| `templates/sequencia-stories-diaria.md` | Entregar sequência frame a frame de Stories diários, aquecimento ou conversão. | Tabela frame a frame (6-13 frames), mix 40-30-20-10, escada de fricção, DM, *Follow-Through* 24h e checklist. |
| `scripts/ig_lint.py` | Auditoria final de legendas, hashtags, slides, AI slop PT-BR e Unicode invisível. | Linter Python 3 stdlib (`--help`, `.json`/`.txt`/`.md`, `--json`, `--strict`): prévia 125 chars, teto 5 hashtags, capa >8 palavras, densidade/slide, anti-slop PT-BR e Unicode invisível. |

## Regras de Qualidade

1. **CTA único:** feche toda peça com exatamente 1 ação clara (salvar, enviar para pessoa específica, comentar número ou palavra-chave no Direct).
2. **Capa editorial + Slide 2 independente:** Slide 1 limpo (sem logo grande nem visual de banner) e Slide 2 entregando a promessa de imediato.
3. **Gate Anti-Óbvio (Teste do Especialista):** todo slide educativo/de salvamento deve trazer ao menos **1 mecanismo real, cena cotidiana específica (horário/situação/comportamento) ou teste/ação concreta**. Se alguém de fora do nicho escreveria igual sem estudar o tema, marque `CORRIGIR` e reescreva.
4. **Dados reais obrigatórios:** use só números/provas fornecidos ou citados; marque métricas pessoais ausentes com `{{seu dado}}`.
5. **Voz humana PT-BR:** siga `references/posts-legendas-series-e-funil.md`, sem travessões, meias-riscas nem clichês de IA.
6. **Fronteiras:** design/layout -> `design-grafico-e-direcao-de-arte`; roteiros Reels/TikTok/Shorts -> `roteiros-de-video-curto`; copy comercial fora do Instagram -> `copy-de-vendas-e-conversao`.
