# Diagnóstico de Métricas, Árvores de Decisão e Conformidade de Conta

**Quando acionar:** ao analisar números/prints do Insights, diagnosticar queda de alcance, retenção ou salvamentos, rodar revisão semanal, desenhar testes A/B ou validar conformidade (originalidade abr/2026, rótulo oficial de IA realista dez/2026 e crescimento orgânico).
**Referência principal:** `references/algoritmo-metricas-e-specs-2026.md`

## 1. Regras Antes de Diagnosticar

1. **Taxas, não absolutos:** avalie `Sends per Reach`, `Save Rate`, `Swipe-Through` e `Likes per Reach` sobre o alcance da peça.
2. **Janela de 72 horas:** a distribuição acelera em 24h (recência), mas **salvamentos de carrosséis estabilizam após 72h**; espere 72h antes de concluir.
3. **Baseline própria:** compare contra a média dos últimos **8 a 10 posts** no mesmo formato (benchmarks externos servem só de calibração inicial).
4. **Sem multiplicadores inventados:** Mosseri indica apenas "ligeiramente mais importante" (envios para não seguidores; curtidas para seguidores). Leia cada taxa separadamente.

## 2. Árvore de Decisão: Carrosséis ("Se X caiu e Y subiu, faça Z")

### Ramo A: Alcance (`Reach`) baixo
- **Se `Reach` caiu e `Save Rate` subiu/manteve alto:**
  - *Causa:* quem abriu gostou, mas poucos pararam no Slide 1 (hook fraco ou cara de anúncio).
  - *Correção:* mantenha o miolo e reescreva a capa editorial limpa (sem logo grande, `<= 8` palavras, número/dor específica, pista de deslize).
- **Se `Reach` caiu e `Sends per Reach` também caiu:**
  - *Causa:* tema pouco compartilhável para terceiros.
  - *Correção:* converta o próximo post em comparativo, mito vs. verdade ou erro comum + CTA de envio para pessoa específica.
- **Se `Reach` caiu em vários posts seguidos sem queda de qualidade:**
  - *Causa:* perda de elegibilidade em recomendações (repost sem transformação `>= 10` em 30 dias, mídia realista de IA sem rótulo oficial, watermark, exclusão em massa ou posts colados).
  - *Correção:* cheque **Status da Conta** no app, aplique Seção 6 (Conformidade), espace publicações e use **Arquivar**.

### Ramo B: Retenção e Leitura (`Swipe` / `Completion`)
- **Se `Slide 1 -> 2` < `50%`** *(saudável: `60%-75%`)*:
  - *Causa:* falha de hook na capa ou desconexão com o Slide 2.
  - *Correção:* teste nova capa (`references/sub/psicologia-da-atencao-e-copy-de-capa.md`) e valide tensão imediata no Slide 2.
- **Se `Slide 1 -> 2` >= `60%`, mas queda brusca entre Slides 2 e 3:**
  - *Causa:* Slide 2 "escolar"/introdutório ("vamos lá!", "contexto...") ou gap com a promessa da capa.
  - *Correção:* reescreva o Slide 2 como segunda capa (dado de impacto, quebra de crença ou mapa visual).
- **Se queda gradual do Slide 3 ao último:**
  - *Causa:* ritmo visual monótono, excesso de texto (> 3-4s) ou falta de re-gancho nos 60% centrais.
  - *Correção:* corte para 10-20 palavras/slide, alterne layout a cada 1-2 slides, insira re-gancho no Slide 6-7 e teste 1 slide curto de vídeo/print (*Mixed-Media*).

### Ramo C: Engajamento e Conversão
- **Se `Reach` subiu e `Save Rate` caiu:**
  - *Causa:* capa prometeu demais e miolo ficou genérico.
  - *Correção:* corte enchimento e adicione passos acionáveis, checklist, print ou exemplo literal salvável.
- **Se `Completion` alto e `CTA` (DM/comentário/link) baixo:**
  - *Causa:* último slide sem CTA ou com múltiplos pedidos concorrentes.
  - *Correção:* deixe **exatamente 1 CTA** ligado ao benefício (ex.: palavra-chave no DM).
- **Se comentários subiram, mas alcance travou rápido (heurística):**
  - *Causa:* demora nas respostas iniciais ou debate fora do nicho.
  - *Correção:* responda nos primeiros **60-120 min** (Buffer 2026 aponta associação de **+21% de engajamento**).

## 3. Árvore de Decisão: Stories

- **Se `Exit Rate` no Slide 1 > `25%`** *(benchmark: `23,8%`)*:
  - *Causa:* abertura lenta ("bom dia") ou repost seco do Feed.
  - *Correção:* abra com `<= 8` palavras em alto contraste ou cena em movimento com arco narrativo.
- **Se `Completion Rate` < `60%`** *(saudável: `60%-70%`)*:
  - *Causa:* sequência longa demais (> 13 frames) ou sem arco narrativo.
  - *Correção:* use **1-5 frames densos** (dias leves) ou **6-13 Stories** (narrativos) com 4-Part ou PAS.
- **Se pico de `Tap-Forward` em 1 frame** *(benchmark: imagens `56,8%-66,0%`, vídeos `50,5%-62,0%`)*:
  - *Causa:* bloco denso de texto, fala arrastada ou vídeo falado sem legenda no mudo.
  - *Correção:* legende vídeos falados, divida em 2 frames curtos ou troque por 2-3 bullets.
- **Se `Tap-Back` > `6,5%`** *(quartil superior)*:
  - *Sinal positivo:* alta densidade útil (checklist, print, dado). Repita o formato e salve em Destaque.
- **Se Enquete engaja (`56,8%`), mas Caixinha (`20,6%`) fica vazia:**
  - *Causa:* salto de fricção na escada de stickers.
  - *Correção:* aqueça com enquete/quiz antes, faça pergunta recortada e responda em até 24h (*Follow-Through*).

## 4. Protocolo Semanal de Revisão (15 Minutos)

Rode semanalmente apenas em posts com **>= 72h:**
1. **Coleta mínima:** registre `Formato`, `Pilar`, `Reach`, `Saves/Reach`, `Sends/Reach`, `Likes/Reach` e `CTA` (use `{{seu dado}}` se faltar).
2. **Separe por funil:** compare TOFU com TOFU, MOFU com MOFU, BOFU com BOFU.
3. **Top 1 e Pior 1:** identifique **1 padrão vencedor** para repetir e **1 gargalo** pela árvore acima com **1 único ajuste** para testar.
4. **Stories:** cheque `Exit Slide 1`, `Completion`, frames/dia (alvo 6-13 narrativos) e conversas qualificadas no DM.
5. **Hipótese em 1 frase:** "Nesta semana vou testar X para melhorar Y."

## 5. Testes A/B de Variável Única

Mude **apenas 1 variável por vez** entre duas peças de tema parecido e aguarde **72h:**

| Variável Única | Versão A | Versão B | Métrica Decisora |
| :--- | :--- | :--- | :--- |
| **Tipo de Capa** | Número + benefício ("5 ajustes...") | Contrarian ("Pare de...") | `Reach` e `Slide 1 -> 2` |
| **Slide 2** | Dado de impacto | Mapa dos slides | Queda `Slide 2 -> 3` |
| **Legenda (Carrossel)** | Curta (`< 60 palavras`) | Média (`60-90 palavras`) | `ER` e `Saves / Reach` |
| **Visual** | `3:4` estático puro | `3:4` + 1 vídeo (*Mixed-Media*) | `Dwell / Completion` e `Reach` |
| **CTA Final** | Salvamento | Envio para pessoa específica | `Save Rate` vs. `Sends/Reach` |
| **Abertura Story** | Vídeo legendado (câmera frontal) | Texto alto contraste (`<= 8` palavras) | `Exit Rate` Slide 1 |
| **Descoberta Vídeo** | **Trial Reels** (gancho A fora da base) | **Trial Reels** (gancho B fora da base) | `Watch Time` e `Sends/Reach` |

## 6. Conformidade de Conta, Originalidade e Rótulo de IA (2026)

1. **Rótulo oficial de IA realista (dez/2026):** ative sempre a marcação oficial da Meta em fotos, vídeos ou áudios realistas gerados por IA. Desde **2 de dezembro de 2026**, mídia realista de IA sem rótulo perde recomendações e reincidência rebaixa todo o perfil.
2. **Originalidade anti-agregadores (abr/2026):** desde **30 de abril de 2026** (fotos/carrosséis), publique material autoral ou transformação material real (análise própria, roteiro, edição narrativa). Para creditar terceiros com segurança, use **Collab Post** ou botão nativo **Repost**.
3. **Crescimento 100% orgânico:** sem compra de seguidores, pods ou bots de curtida/follow; grafo limpo preserva alcance orgânico e públicos semelhantes pagos.
4. **Arquivamento seguro:** use **Arquivar** em vez de deletar dezenas de posts no mesmo dia, preservando sinais históricos e evitando alertas de atividade suspeita.
