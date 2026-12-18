# Algoritmo, Métricas e Especificações Técnicas do Instagram (2025-2026)

**Quando usar esta referência:** ao validar distribuição algorítmica, diferenciar os 5 sinais de alcance, conferir specs (`3:4`, `4:5`, `9:16`), safe zones, benchmarks ou rodar o checklist positivo antes de publicar.
**Status de atualização:** `verify-quarterly` (revisar specs voláteis trimestralmente nas publicações oficiais de Adam Mosseri e Meta Business/Ads Guide).

## 1. Arquitetura de Distribuição: Conectado vs. Não Conectado

Modelos distintos para **Feed, Stories, Explore, Reels e Busca**, sob dois regimes:
- **Alcance Conectado (Connected Reach):** seguidores atuais (Feed e Stories); responde a proximidade, histórico e `Likes per Reach`.
- **Alcance Não Conectado (Unconnected Reach):** recomendações para não seguidores (Explore, Reels, sugestões no Feed); motor de crescimento orgânico, puxado por `Sends per Reach` e tempo de consumo.

### 3 Sinais Principais (Adam Mosseri, 2025-2026)

Avalie **taxas (ratios)** sobre o alcance, não absolutos. Maximize envios por DM e tempo de tela; trate curtidas como sinal secundário da base conectada:
1. **Average Watch Time:** soma dwell time (deslize/leitura em carrosséis) e replays/loops em vídeo.
2. **Likes per Reach:** pesa ligeiramente mais em **Alcance Conectado**.
3. **Sends per Reach (DM):** pesa ligeiramente mais em **Alcance Não Conectado**; principal alavanca para novos públicos.

*Calibração:* a Meta diz apenas "ligeiramente mais importante"; compare taxas reais à sua baseline, sem multiplicadores inventados.

### Os 5 Sinais Operacionais de Planejamento

Os 3 primeiros são os sinais globais de Mosseri; `Saves` e `DM Keyword` orientam objetivo prático por peça:

| Sinal | Onde Ajuda Mais | Leitura | Melhor Formato |
| :--- | :--- | :--- | :--- |
| **Watch / Dwell Time** | Retenção em Reels, Feed e Explore | Leu/assistiu até o fim ou voltou para reler. | Carrossel 7-10 slides, vídeo curto retentivo. |
| **Likes per Reach** | **Alcance Conectado** | Validação rápida de seguidores atuais. | Opinião, prova real, bastidor, meme de nicho. |
| **Sends per Reach** | **Alcance Não Conectado** | Útil/verdadeiro a ponto de enviar no DM. | Comparativo, Mito vs. Verdade, infográfico, dado forte. |
| **Saves** | Consulta futura (MOFU; estabiliza após **72h**) | Quer voltar depois para aplicar. | Checklist, tutorial passo a passo, lista/recurso. |
| **DM Keyword / Respostas** | Proximidade em Stories e conversão | Saiu do consumo passivo para conversa 1:1. | Stories enquete + caixinha, carrossel com palavra-chave DM. |

### 4 Princípios de Ranqueamento (set/2026)

1. **Originalidade:** prioridade ao criador original. Desde abr/2024 (Reels) e **30 de abril de 2026 (fotos e carrosséis)**, reposts sem transformação material perdem recomendações. Use **Collab Post** ou botão nativo **Repost** (`references/sub/diagnostico-de-metricas-e-arvores-de-decisao.md`).
2. **Recência:** parcela crescente das impressões vai para posts < 24h. Responda comentários nas **primeiras 1 a 2 horas**.
3. **Contas Pequenas (Auditioning / Breaking Content):** posts públicos testam micro-audiências de não seguidores e escalam se as taxas se sustentarem.
4. **Modelos de IA Maiores:** classificação semântica de texto na tela, áudio, legenda e histórico. Clareza em 3-5 pilares vence truques.

### Recursos e Regras Oficiais (2024-2026)

- **Re-serving (segunda chance):** quem vê o Slide 1 e não desliza pode rever o carrossel depois começando pelo **Slide 2** (ou 1º slide não visto).
- **Carrossel na aba Reels (fev/2025):** fotos/carrosséis com áudio anexado **podem** aparecer na aba Reels (elegibilidade, não garantia); vídeos no carrossel sem áudio unificado não viram Reels.
- **Reordenar e Edits:** desde mar/2026 é possível reordenar/remover slides após publicar (sem adicionar); em out/2026 o app *Edits* passou a criar carrosséis.
- **`Your Algorithm` (dez/2025-2026):** painel de tópicos do público; nomeie o tema na tela e na 1ª linha da legenda.
- **Teto oficial de 5 hashtags (dez/2025):** **3 a 5 hashtags** específicas por post/Reel, somando **legenda + comentários** (1º comentário não dá slots extras).
- **Rótulo de IA realista (dez/2026):** desde **2 de dezembro de 2026**, fotos, vídeos ou áudios realistas gerados por IA exigem marcação oficial da Meta (`references/sub/diagnostico-de-metricas-e-arvores-de-decisao.md`).
- **Métrica `Views` (ago/2024):** métrica primária unificada entre Reels, Carrosséis, Fotos e Stories.
- **Trial Reels:** testa Reels só para não seguidores antes de publicar no feed.

## 2. Benchmarks de Mercado (2025-2026)

Calibre sempre contra a baseline própria da conta:

| Fonte / Escopo | Carrosséis | Reels | Estáticos | Destaque |
| :--- | :--- | :--- | :--- | :--- |
| **Buffer (2026, 52M+ posts)** | 6,9% ER/alcance; +109% engaj. vs. Reels | 3,3% ER/alcance; +36% alcance histórico vs. carrossel | +34% engaj./alcance vs. Reels | Responder comentários ligado a **+21% engajamento**. |
| **Socialinsider (Q3 2026, 67,5M)** | **0,50% ER** seguidores; **4,50% reach rate**; 35.370 views médias; 98 saves/post (100K-1M) | 0,48% ER; 4,10% reach rate (lidera <50K: até 9,78% em 1K-5K) | 0,35% ER (-17% YoY); 4,00% reach rate | Gap de alcance Carrossel vs. Reels praticamente fechou. |
| **Metricool (2026)** | Salvos **9x mais** que outros formatos | Alto alcance TOFU | Menor retenção | Principal motor de salvamento. |
| **mLabs / Rafael Kiso (BR, jun/2025)** | **134 saves/post** (100K+) | 112 saves/post (100K+) | 68 saves/post (100K+) | Engajamento médio BR: **0,36%**. |
| **Mixed-Media / Memes (2026)** | Mixed-media (+1-2 vídeos): **2,33% ER** (só 7% usam); Meme Carousels (Rival IQ): **1,8% ER** | Base | Média Rival IQ: 0,43% ER | BR (GWI 2026): **85%+** (16-29 anos) consomem memes diariamente. |

### Benchmarks de Stories (Socialinsider 161.180 Stories, Dash Social, JMIR nov/2025)

- **Zona crítica (Slides 1-3):** exit médio **23,8% (slide 1)**, **20,5% (slide 2)**, **18,5% (slide 3)**.
- **Janela estável (Slides 4-9):** exit cai de **15,7% (slide 4)** para **13,3% (slide 9)**.
- **Pico diário:** **6 a 13 Stories/dia**, pico no **slide 13** (**37,8% reach rate**, **40,0% impressions rate**); cai no slide 14 (**31,4%**).
- **Completion saudável:** **60% a 70%** (média Dash Social: 70%).
- **Tap-Forward vs. Tap-Back:** tap-forward maior em imagens (**56,8%-66,0%**) que em vídeos (**50,5%-62,0%**); tap-back mediano **4,6%** (quartil superior **6,5%**).
- **Stickers (JMIR nov/2025):** Enquete **56,8%**, Quiz **56,6%**, Slider **51,2%**, Caixinha **20,6%**.

## 3. Especificações Técnicas e Safe Zones (Fonte Canônica)

Priorize **`3:4`** ou **`4:5`** no Feed/carrosséis (~1/3 a mais de tela mobile que `1:1`):

| Formato | Dimensão | Proporção | Limites | Grid 3:4 |
| :--- | :--- | :---: | :--- | :--- |
| **Feed Retrato Padrão 2026** | `1080 x 1440 px` (export até `1440 x 1920 px`) | **3:4** | Largura 320-1440 px, cap 8 MB, JPEG, sRGB. | **Zero corte.** |
| **Feed Retrato Clássico** | `1080 x 1350 px` | **4:5** | Amplo suporte em agendadores API. | Corte lateral **~34 px/lado**; margem lateral **>= 60 px**. |
| **Feed Quadrado (secundário)** | `1080 x 1080 px` | **1:1** | Só se multiplataforma exigir; perde ~1/3 da tela. | Corte lateral pesado. |
| **Carrossel** | Todos slides na mesma vertical (`3:4` ou `4:5`) | 3:4 ou 4:5 | Até **20 slides no app** / **10 via API**; misturar força crop no Slide 1. | Slide 1 é a capa; manter margem lateral. |
| **Stories e Reels** | `1080 x 1920 px` (Ads até `1440 x 2560 px`) | **9:16** | Reels recomendados a não seguidores até 3 min. | Capa de Reels corta para 3:4 central. |

### Safe Zones Oficiais Meta (`9:16`, `1080 x 1920 px`)

- **Topo (14%):** `269 px` (barra, foto, @).
- **Base (35%):** `672 px` (resposta, curtir, enviar, CTA/Link).
- **Laterais (6% cada):** `65 px` esquerda e `65 px` direita.
- **Área segura central:** **`950 x 979 px`** (`X: 65-1015 px`, `Y: 269-1248 px`, ~45% da área total (~51% da altura útil)).
- **Extra Reels:** mesma base + coluna direita de ícones (**21%** da direita, **40%** da base).

### Regra dos 3-4s e Legibilidade Mobile-First

- **Leitura 3-4s:** 1 ideia central por slide; se passar, corte metade do texto antes de reduzir a fonte.
- **Densidade:** **10-20 palavras/slide** em impacto/transição e **20-35 palavras** em cards educativos de `Saves` (máx. 3-4 linhas).
- **Fontes (base 1080 px):** corpo **30-36 px** (piso rígido **28 px**), subtítulos **48-64 px**, capa **72-112 px** (alinhado a `design-grafico-e-direcao-de-arte`). Margens `4:5`: topo `80 px`, base `120 px`, laterais `>= 60 px` (`94 px` para preservar `60 px` visuais após recorte de `34 px` do grid `3:4`).
- **Contraste e fotos:** mínimo **4.5:1 (WCAG AA)**; overlay escuro **40%-60%** sob texto em fotos.
- **Economia visual:** até 2 famílias/pesos de fonte, 1 cor accent e 1 tratamento de imagem.

## 4. Fórmulas Essenciais

- **Carousel Completion Rate:** `(Alcance Último Slide / Alcance Slide 1) x 100` (compare à média dos últimos 8-10 carrosséis).
- **Swipe-Through (`Slide 1 -> 2`):** saudável **60%-75%**; **< 50%** = falha de capa/hook.
- **Sends per Reach:** `Compartilhamentos / Contas Alcançadas` (motor não conectado).
- **Save Rate (após 72h):** `Salvamentos / Contas Alcançadas`.
- **Stories Completion:** saudável **60%-70%**; exit pós-slide 3 ideal **< 10%-13%**.

Diagnóstico completo (`Sintoma -> Causa -> Correção`, árvores e A/B) em `references/sub/diagnostico-de-metricas-e-arvores-de-decisao.md`.

### Reenquadramento na Leitura do Algoritmo (Antes / Depois)

- **Antes (mito):** "Pouca curtida na 1ª hora, vou apagar e repostar amanhã."
  **Depois (prática):** "Avalio carrossel após 72h por `Saves / Reach`, `Sends / Reach` e `Slide 1 -> 2` contra meus últimos 8-10 posts; para ocultar post antigo, uso Arquivar."
- **Antes (mito):** "5 hashtags na legenda e 10 no 1º comentário para burlar o limite."
  **Depois (prática):** "3-5 hashtags específicas no total (legenda + comentários) e palavra-chave na tela e na 1ª linha."

## 5. Checklist Positivo de Conformidade e Alcance Diário

1. **Sinal prioritário único:** projete para `Sends per Reach` ou `Watch/Dwell Time` com 1 CTA alinhado.
2. **Export limpo:** editar fora não penaliza (Mosseri), mas exporte sem marca d'água externa, em `3:4`/`4:5` e legenda nativa.
3. **Resposta na 1ª-2ª hora:** responda comentários nos primeiros 60-120 min para sustentar a janela inicial.
4. **Arquivar em vez de apagar:** preserve o grafo histórico arquivando posts antigos sem deleção em massa.
5. **Higiene editorial:** legenda de carrossel **< 60 palavras**, máx. **5 hashtags** somadas e intervalo de horas entre posts no Feed.
6. **Interação genuína:** perguntas concretas e promessas transparentes.
7. **Originalidade e rótulo de IA:** criação autoral + marcação oficial da Meta em mídia realista de IA.

## Sub-referências (aprofundamento)

| Arquivo | O que você encontra lá dentro | Quando abrir |
| :--- | :--- | :--- |
| `references/sub/diagnostico-de-metricas-e-arvores-de-decisao.md` | Árvores de decisão ("se X caiu e Y subiu, faça Z") para carrosséis e Stories, protocolo semanal 15 min, testes A/B e conformidade (originalidade abr/2026, rótulo IA dez/2026, orgânico limpo). | Ao analisar Insights, diagnosticar queda de alcance/retenção, rodar revisão semanal, definir testes A/B ou validar conformidade IA/originalidade. |
