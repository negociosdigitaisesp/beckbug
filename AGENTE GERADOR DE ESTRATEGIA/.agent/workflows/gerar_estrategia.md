---
description: Gera uma estratégia completa usando pipeline de 5 fases com frequência escalável
---

# Gerar Estratégia Quant (Frequência Escalável)

## Descrição
Gera uma estratégia completa usando o pipeline de Quant Trader, Advogado do Diabo e Gerente de Risco.
As estratégias são calibradas automaticamente para a frequência alvo definida na matrix.csv.

## Trigger
Use `/gerar-estrategia [ID] [TIER]` para executar.

## Steps

### Passo 1: Carregar Blueprint da Matriz
// turbo
- Ler arquivo `matrix.csv`
- Extrair dados da estratégia para o ID [ID]
- Carregar: Nome, Categoria, Freq/h, WR Est., Tier, Regime, Asset
- **DETERMINAR PERFIL DE FREQUÊNCIA:**
  - Se Freq/h ≤ 4: PERFIL = "CONSERVADOR" (cooldown 120-180s, indicadores padrão)
  - Se Freq/h 5-8: PERFIL = "SCALPING" (cooldown 45-60s, indicadores rápidos)
  - Se Freq/h 9-12: PERFIL = "HIGH-FREQUENCY" (cooldown 20-30s, RSI(7), EMA(10))
  - Se Freq/h 13-18: PERFIL = "ULTRA-FREQUENCY" (cooldown 10-15s, tick-level analysis)
  - Se Freq/h > 18: PERFIL = "TURBO" (cooldown 0-5s, scalping puro, 2 indicadores max)

### Passo 2: Fase 1 - Quant Trader (Geração)
// turbo
Executar prompt:
```
📋 FASE 1: GERAÇÃO (IA como Quant Trader) - FREQUÊNCIA ESCALÁVEL

CRIAÇÃO DE ESTRATÉGIA #[ID] - [Nome]

Você é um quant trader sênior especializado em synthetic indices e SCALPING DE ALTA FREQUÊNCIA.

DADOS DA MATRIZ:
- ID: {ID}
- Nome: {Nome}
- Categoria: {Categoria}
- Frequência alvo: {Freq/h} sinais/hora  ← ESTE É O ALVO PRINCIPAL
- Win rate alvo: {WR Est.}%
- Tier: {Tier}
- Regime ideal: {Regime}
- Asset: {Asset}
- PERFIL: {PERFIL determinado no Passo 1}

CONTEXTO:
- Mercado: Synthetic indices 24/7
- Timeframe: 1min candles (PERFIL CONSERVADOR/SCALPING) ou ticks (ULTRA/TURBO)
- Contratos: Higher/Lower, Rise/Fall (payout ~80%)

⚡ REGRAS DE FREQUÊNCIA (CRÍTICO - SEGUIR À RISCA):

🔹 Se PERFIL = "CONSERVADOR" (≤4/h):
  - Cooldown: 120-180 segundos
  - Indicadores: Períodos padrão (RSI 14, EMA 50, ADX 14)
  - Confirmações: 3-4 filtros simultâneos
  - Expiration: 3-5 minutos

🔹 Se PERFIL = "SCALPING" (5-8/h):
  - Cooldown: 45-60 segundos
  - Indicadores: Períodos reduzidos (RSI 10, EMA 20, ADX 10)
  - Confirmações: 2-3 filtros
  - Expiration: 2-3 minutos
  - ✅ Priorizar VELOCIDADE de detecção

🔹 Se PERFIL = "HIGH-FREQUENCY" (9-12/h):
  - Cooldown: 20-30 segundos
  - Indicadores: Períodos rápidos (RSI 7, EMA 10, ATR 7)
  - Confirmações: 2 filtros máximo
  - Expiration: 1-2 minutos
  - ✅ Aceitar Win Rate 60-63% se frequência atingida
  - ✅ Usar indica que REAGEM RÁPIDO (RSI curto, Stoch rápido)

🔹 Se PERFIL = "ULTRA-FREQUENCY" (13-18/h):
  - Cooldown: 10-15 segundos
  - Indicadores: Ultra-rápidos (RSI 5, EMA 5, Stoch 3,3,3)
  - Confirmações: 1-2 filtros (mínimo necessário)
  - Expiration: 1 minuto (60 segundos)
  - ✅ Aceitar Win Rate 57-60%
  - ✅ Maximizar detecção de micro-movimentos
  - ✅ Usar thresholds relaxados (ex: RSI > 45 para CALL em vez de > 50)

🔹 Se PERFIL = "TURBO" (>18/h):
  - Cooldown: 0-5 segundos (ZERO ou quase zero)
  - Indicadores: MÁXIMO 2 indicadores ultra-rápidos
  - Confirmações: 1 filtro ÚNICO (velocidade > precisão)
  - Expiration: 30-60 segundos
  - ✅ Aceitar Win Rate 55-57% (volume compensa)
  - ✅ Operar em QUALQUER candle que atenda mínimo
  - ✅ SEM filtro de regime (operar em trending E ranging)
  - ✅ Confidence threshold: 0.50 (metade do conservador)

RESTRIÇÕES OBRIGATÓRIAS:
❌ NÃO usar martingale ou gestão progressiva
❌ NÃO basear em padrões de dígitos/sequências passadas
❌ NÃO usar mais indicadores que o PERFIL permite
✅ DEVE atingir frequência alvo {Freq/h} sinais/hora - ESTE É O KPI PRINCIPAL
✅ DEVE funcionar primariamente em regime {Regime} (exceto TURBO que é Universal)

FORMATO DE RESPOSTA:
1. NOME & DESCRIÇÃO
2. INDICADORES (máx conforme PERFIL)
3. REGRAS DE ENTRADA CALL
4. REGRAS DE ENTRADA PUT
5. EXPIRATION (conforme PERFIL)
6. FREQUENCY TUNING (DETALHADO - como atingir {Freq/h}/h)
7. FILTROS POR TIER E PERFIL
8. CONFIDENCE SCORE (threshold conforme PERFIL)
9. BACKTESTING MENTAL
10. PONTOS FRACOS
11. JUSTIFICATIVA TÉCNICA
12. PSEUDOCÓDIGO ESTRUTURADO

⚡ LEMBRETE: A frequência {Freq/h}/h é o OBJETIVO PRINCIPAL.
NÃO sacrifique frequência por win rate excessivo.
O trade-off ideal é: frequência ALTA com win rate MÍNIMO viável para o PERFIL.

EXECUTE AGORA: Crie estratégia #{ID} completa e calibrada para {Freq/h} sinais/hora.
Ref: "FRAMEWORK OTIMZADO.MD"
```

- Salvar output em `temp/strategy_{ID}_phase1.md`

### Passo 3: Fase 2 - Devil's Advocate (Crítica Calibrada)
// turbo
- Carregar `temp/strategy_{ID}_phase1.md`
- Executar prompt:
```
📋 FASE 2: ATAQUE (Devil's Advocate) - CALIBRADO POR FREQUÊNCIA

DESTRUIÇÃO CRÍTICA - ESTRATÉGIA #{ID}
Você é um trader cético especializado em encontrar FALÁCIAS.

⚠️ CALIBRAÇÃO POR PERFIL DE FREQUÊNCIA:
- Perfil: {PERFIL}
- Frequência alvo: {Freq/h}/h
- Win Rate alvo: {WR Est.}%

⚡ IMPORTANTE - AJUSTE DE CRITÉRIOS:
🔹 Se PERFIL CONSERVADOR (≤4/h): Score ≥7 para APROVAÇÃO
🔹 Se PERFIL SCALPING (5-8/h): Score ≥6 para APROVAÇÃO
🔹 Se PERFIL HIGH-FREQ (9-12/h): Score ≥5 para APROVAÇÃO
🔹 Se PERFIL ULTRA-FREQ (13-18/h): Score ≥4 para APROVAÇÃO
🔹 Se PERFIL TURBO (>18/h): Score ≥3 para APROVAÇÃO

⚡ NÃO PENALIZAR POR:
- "Frequência muito alta" - se o alvo é alto, isso é ESPERADO
- "Win rate baixo" - se WR alvo é 55-60%, isso é aceitável para o perfil
- "Poucos filtros" - perfis rápidos DEVEM ter poucos filtros
- "Cooldown curto" - perfis rápidos DEVEM ter cooldown curto/zero

⚡ FOCAR CRÍTICA EM:
- Lógica econômica (a estratégia tem edge real?)
- Execution reality (latência, slippage em alta freq)
- Falácia do apostador (independência dos trades)
- Se os indicadores escolhidos REAGEM rápido o suficiente para {Freq/h}/h

ESTRATÉGIA PROPOSTA:
{content from phase1}

ANÁLISE CRÍTICA (8 TESTES):
1. Falácia do Apostador
2. Overfitting
3. Curve Fitting
4. Frequência Realista vs Alvo {Freq/h} (ajustado ao PERFIL)
5. Tier/Perfil Adequacy
6. Lógica Econômica
7. Execution Reality (CRÍTICO para alta freq)
8. Correlação

VEREDICTO (usar threshold do PERFIL):
[ ] APROVADA (score ≥ threshold)
[ ] APROVADA COM MODIFICAÇÕES - Liste mudanças.
[ ] REJEITADA - Motivos.

Se REJEITADA: Pare e avise.
Se APROVADA COM AJUSTES: Faça os ajustes e AUMENTE a frequência se possível.
```

- Parse output:
  - Se REJEITADA: Parar workflow, logar motivo.
  - Se APROVADA COM MODIFICAÇÕES: Aplicar mudanças e gerar versão revisada.
  - Se APROVADA: Continuar para Fase 3.

- Salvar em `temp/strategy_{ID}_phase2.md`

### Passo 4: Fase 3 - Risk Manager (Validação Escalável & Código)
// turbo
- Carregar `temp/strategy_{ID}_phase2.md`
- Executar prompt:
```
📋 FASE 3: VALIDAÇÃO (Risk Manager) - THRESHOLDS ESCALÁVEIS

VALIDAÇÃO FINAL - ESTRATÉGIA #{ID}
Você é risk manager de hedge fund.
Estratégia #{ID} passou no Devil's Advocate. Validar para produção.

⚡ THRESHOLDS DE VALIDAÇÃO POR PERFIL:

🔹 CONSERVADOR (≤4/h):
  - Win Rate mínimo: 68%
  - Profit Factor mínimo: 1.6
  - Sharpe Ratio mínimo: 1.5
  - Max Drawdown: 8%
  - Confidence threshold: 0.75

🔹 SCALPING (5-8/h):
  - Win Rate mínimo: 64%
  - Profit Factor mínimo: 1.4
  - Sharpe Ratio mínimo: 1.2
  - Max Drawdown: 12%
  - Confidence threshold: 0.65

🔹 HIGH-FREQUENCY (9-12/h):
  - Win Rate mínimo: 60%
  - Profit Factor mínimo: 1.2
  - Sharpe Ratio mínimo: 1.0
  - Max Drawdown: 15%
  - Confidence threshold: 0.55

🔹 ULTRA-FREQUENCY (13-18/h):
  - Win Rate mínimo: 57%
  - Profit Factor mínimo: 1.1
  - Sharpe Ratio mínimo: 0.8
  - Max Drawdown: 18%
  - Confidence threshold: 0.50

🔹 TURBO (>18/h):
  - Win Rate mínimo: 55%
  - Profit Factor mínimo: 1.05
  - Sharpe Ratio mínimo: 0.6
  - Max Drawdown: 20%
  - Confidence threshold: 0.45

ESTRATÉGIA (versão aprovada/modificada):
{content from phase2}

ANÁLISE DE RISCO (usar thresholds do PERFIL {PERFIL}):
1. Win Rate Realista (vs {WR Est.}% - usar threshold do PERFIL)
2. Profit Factor
3. Max Drawdown Teórico
4. Sharpe Ratio Estimado
5. Frequência vs Perfil {PERFIL}
6. Correlação com Portfolio
7. Asset Adequacy ({Asset} em {Regime})
8. Stress Test (incluir cenário de latência para alta freq)

CHECKLIST FINAL (thresholds do PERFIL):
[ ] Win rate ≥ threshold do PERFIL
[ ] Sharpe ≥ threshold do PERFIL
[ ] Frequência dentro do range do PERFIL
[ ] Cooldown compatível com frequência alvo

DECISÃO FINAL:
[ ] ✅ APROVAR PARA PRODUÇÃO
[ ] ⚠️ MODIFICAR E RE-VALIDAR
[ ] ❌ REJEITAR

Se APROVAR:
Escreva o código Python FINAL (arquivo .py).
O código deve ser uma classe completa `Strategy_{ID}_[Nome_Simplificado]`, pronta para produção.
Implemente `check_entry(self, candles, market_state)` e `_calc_confidence`.

⚡ CALIBRAR O CÓDIGO PARA PERFIL {PERFIL}:
- Cooldown: conforme PERFIL
- Indicator periods: conforme PERFIL (rápidos para alta freq)
- Confidence threshold: conforme PERFIL
- Expiration: conforme PERFIL
```

- Salvar em `temp/strategy_{ID}_phase3.md`
- Extrair código Python e salvar em `strategies/tier{Tier}/strategy_{ID}_{Nome_Simplificado}.py`

### Passo 4.5: Fase 4 - QA Debugger & Mock Test (VALIDAÇÃO DE CÓDIGO)
// turbo
Você agora assume o papel de **Engenheiro de QA (Quality Assurance)**.

**Missão:** Garantir que o código Python gerado está livre de erros e pronto para produção.

**Testes Automatizados:**
1. **Teste de Sintaxe:** Verificar se o arquivo Python pode ser importado sem erros.
2. **Teste de Instanciação:** Criar uma instância da classe Strategy.
3. **Teste com Mock Data:** Executar `check_entry()` com 100 candles simulados.
4. **Teste de Edge Cases:** Verificar comportamento com dados insuficientes (<50 candles).
5. **Teste de Confidence:** Validar que `_calc_confidence()` existe e funciona.
6. **Teste de Frequência:** Verificar que o cooldown configurado é compatível com a frequência alvo.

**Execução:**
```bash
python test_strategy.py strategies/tier{Tier}/strategy_{ID}_{Nome_Simplificado}.py
```

**Se houver ERROS:**
- Identificar o erro (ex: `KeyError`, `AttributeError`, `IndentationError`).
- CORRIGIR o código automaticamente.
- RE-TESTAR até passar.

**Output Esperado:**
```
🧪 QA TEST REPORT
================
1️⃣ TESTE DE SINTAXE: ✅ OK
2️⃣ TESTE DE INSTANCIAÇÃO: ✅ OK
3️⃣ TESTE COM MOCK DATA: ✅ OK
4️⃣ TESTE DE EDGE CASE: ✅ OK
5️⃣ TESTE DE CONFIDENCE: ✅ OK
6️⃣ TESTE DE FREQUÊNCIA: ✅ OK (cooldown={X}s para {Freq/h}/h)
================
✅ CÓDIGO VALIDADO E PRONTO PARA VPS
```

- Se todos os testes passarem: Continuar para Passo 5.
- Se houver falhas: Logar em `temp/strategy_{ID}_qa_errors.txt` e corrigir.

### Passo 5: Fase 5 - TESTE AO VIVO NA DERIV (VALIDAÇÃO REAL)
// turbo
Você agora assume o papel de **Trader de Teste**.

**Missão:** Validar a estratégia com dados REAIS da Deriv API.

**Configuração:**
- API ID: 126885
- Asset: R_75 (Volatility 75 Index)
- Duração: 5 minutos de monitoramento (TURBO: 3 min, pois gera sinais rápido)

**Execução:**
```bash
python test_deriv_live.py strategies/tier{Tier}/strategy_{ID}_{Nome_Simplificado}.py R_75 5
```

**O que o teste faz:**
1. Conecta à Deriv WebSocket API
2. Carrega 100 candles históricos de 1 minuto
3. Executa `check_entry()` com dados reais
4. Monitora ticks ao vivo por 5 minutos
5. Detecta e registra todos os sinais gerados

**Expectativa de sinais por PERFIL (em 5 min):**
- CONSERVADOR: 0-1 sinais
- SCALPING: 1-2 sinais
- HIGH-FREQ: 2-3 sinais
- ULTRA-FREQ: 3-5 sinais
- TURBO: 5-8 sinais

**Se NÃO gerar sinais:**
- Para CONSERVADOR/SCALPING: Normal, condições podem não ser ideais
- Para HIGH-FREQ/ULTRA/TURBO: ⚠️ PROBLEMA - reduzir thresholds e re-testar

- Salvar relatório completo em `temp/deriv_test_strategy_{ID}.txt`

### Passo 6: Relatório Final Consolidado
// turbo
- Imprimir resumo no chat:
```
✅ Estratégia [ID] - {Nome} Criada com Sucesso!
📁 Caminho: strategies/tier{Tier}/strategy_{ID}_{Nome_Simplificado}.py
📊 Tier: {Tier} | Perfil: {PERFIL} | Frequência: {Freq/h}/h
⚡ Cooldown: {cooldown}s | Confidence min: {threshold}
⏱️ Tempo total: {elapsed_time}
```
