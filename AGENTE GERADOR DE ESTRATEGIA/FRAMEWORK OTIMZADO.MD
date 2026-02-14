🎯 FRAMEWORK OTIMIZADO: CRIAR 45 ESTRATÉGIAS COM CURADORIA POR PERFIL
📋 FASE 0: MATRIZ DE DIVERSIFICAÇÃO (EXECUTE PRIMEIRO)  Prompt para Claude/ChatGPT:  text  Você é um arquiteto de sistemas de trading quantitativo com 20 anos de experiência.  Sua missão: criar MATRIZ DE DIVERSIFICAÇÃO para 45 estratégias de trading.
CONTEXTO:
Mercado: Deriv Synthetic Indices (V75, V100, Crash, Boom)
Timeframe: Candles 1 minuto
Contratos: Higher/Lower, Rise/Fall (expiry 1-2min)
Objetivo: 80-120 sinais brutos/hora → filtrar para 3 perfis de clientes
REQUISITOS DA MATRIZ:
DISTRIBUIÇÃO POR CATEGORIA (45 total):
MEAN REVERSION - 10 estratégias  └─ Frequência individual: 3-5 sinais/hora  └─ Win rate alvo: 68-75%  └─ Regime: Ranging
TREND FOLLOWING - 8 estratégias  └─ Frequência individual: 2-4 sinais/hora  └─ Win rate alvo: 62-68%  └─ Regime: Trending
MOMENTUM/BREAKOUT - 8 estratégias  └─ Frequência individual: 2-5 sinais/hora  └─ Win rate alvo: 60-66%  └─ Regime: Volatile
REVERSAL - 7 estratégias  └─ Frequência individual: 3-6 sinais/hora  └─ Win rate alvo: 65-72%  └─ Regime: Universal
VOLATILITY-BASED - 6 estratégias  └─ Frequência individual: 2-4 sinais/hora  └─ Win rate alvo: 58-65%  └─ Regime: Volatile
HYBRID/MULTI-INDICATOR - 6 estratégias  └─ Frequência individual: 2-3 sinais/hora  └─ Win rate alvo: 64-70%  └─ Regime: Universal
CLASSIFICAÇÃO POR PERFIL DE CLIENTE:
Cada estratégia deve ser classificada em 1 dos 3 TIERS:
TIER 1 - CONSERVATIVE (15 estratégias no total):
Win rate >68%
Sharpe >1.5
Frequência: 2-4 sinais/hora
Filtros: Rígidos (só regime ideal)
Drawdown: <8%
TIER 2 - BALANCED (18 estratégias no total):
Win rate 63-68%
Sharpe 1.2-1.5
Frequência: 3-5 sinais/hora
Filtros: Moderados
Drawdown: 8-12%
TIER 3 - AGGRESSIVE (12 estratégias no total):
Win rate 58-63%
Sharpe 1.0-1.2
Frequência: 5-8 sinais/hora
Filtros: Leves (opera fora do regime)
Drawdown: 12-18%
FORMATO DE SAÍDA (TABELA):
VALIDAÇÃO FINAL:
Total TIER 1: 15 (freq total: 30-60/h)
Total TIER 2: 18 (freq total: 54-90/h)
Total TIER 3: 12 (freq total: 60-96/h)
SOMA: 45 estratégias
RESTRIÇÕES:
Máx 5 estratégias com correlação >0.4 no mesmo TIER
Cada TIER deve cobrir 3+ categorias
Assets distribuídos (não só V75)
EXECUTE AGORA: Gere a matriz completa das 45 estratégias.
Resultado esperado: Tabela estruturada que você usará como guia.
📋 FASE 1: GERAÇÃO (IA como Quant Trader) - OTIMIZADA  Para CADA estratégia da matriz (execute 45x):  text  CRIAÇÃO DE ESTRATÉGIA #[ID] - [NOME da matriz]
Você é um quant trader sênior especializado em synthetic indices.
DADOS DA MATRIZ:
ID: [ID]
Nome: [Nome]
Categoria: [Categoria]
Frequência alvo: [X] sinais/hora
Win rate alvo: [Y]%
Tier: [1/2/3]
Regime ideal: [Ranging/Trending/Volatile/Universal]
Asset: [V75/V100/Crash/Boom]
CONTEXTO:
Mercado: Synthetic indices 24/7
Timeframe: 1min candles
Contratos: Higher/Lower, Rise/Fall (payout ~80%)
Objetivo final: Sistema com 45 estratégias gerando 80-120 sinais/hora
RESTRIÇÕES OBRIGATÓRIAS:
❌ NÃO usar martingale ou gestão progressiva
❌ NÃO basear em padrões de dígitos/sequências passadas
❌ NÃO usar >4 indicadores
✅ DEVE atingir frequência alvo [X] sinais/hora
✅ DEVE funcionar primariamente em regime [Regime]
✅ DEVE ter lógica matemática/estatística sólida
FORMATO DE RESPOSTA:
1. NOME & DESCRIÇÃO:
Nome: [Nome técnico V1.0]
Descrição: [1 frase - qual edge captura]
2. INDICADORES (máx 4):
Nome - ex: BB(20, 2)
Nome
[opcional]
[opcional]
3. REGRAS DE ENTRADA CALL:  Condições EXATAS (use operadores lógicos AND/OR):
Primária: [ex: close < BB_lower]
Secundária: [ex: RSI < 30]
Terciária (filtro): [ex: ADX < 25]
Confirmação: [ex: candle fecha no terço superior]
4. REGRAS DE ENTRADA PUT:  [mesmo formato acima]
5. EXPIRATION:  [1min / 2min] - Justifique a escolha
6. FREQUENCY TUNING (PARA ATINGIR [X] SINAIS/HORA):
A. Se alvo é 2-3 sinais/hora (CONSERVATIVE):
Thresholds: Tight (ex: RSI <25 não <30)
Confirmação obrigatória: SIM
Cooldown: 120-180s
B. Se alvo é 4-5 sinais/hora (BALANCED):
Thresholds: Moderate (ex: RSI <30)
Confirmação: Recomendada
Cooldown: 60-90s
C. Se alvo é 6-8 sinais/hora (AGGRESSIVE):
Thresholds: Loose (ex: RSI <35)
Confirmação: Opcional
Cooldown: 0-30s
Como você vai atingir [X] sinais/hora?  [Explique ajustes nos thresholds]
7. FILTROS POR TIER:
Se TIER 1 (CONSERVATIVE):
Regime filter: OBRIGATÓRIO (só opera em [Regime])
Volatility filter: Strict (ATR 0.8x-1.3x média)
Time filter: Evitar Asian session
Min confidence: 0.80
Se TIER 2 (BALANCED):
Regime filter: Recomendado
Volatility filter: Moderate (ATR 0.7x-1.8x)
Time filter: Opcional
Min confidence: 0.70
Se TIER 3 (AGGRESSIVE):
Regime filter: Ignorar (opera sempre)
Volatility filter: Loose (ATR 0.5x-2.5x)
Time filter: Nenhum
Min confidence: 0.65
Baseado no TIER [X], implemente:  [Liste filtros específicos]
8. CONFIDENCE SCORE (0-100):
Base: 50  +15: [condição adicional - ex: volume >média]  +10: [condição - ex: múltiplos indicadores concordam]  +10: [condição - ex: próximo de S/R]  -10: [penalidade - ex: regime não ideal]  -15: [penalidade - ex: volatilidade anômala]  Threshold: Executar se score >= [TIER 1: 80 | TIER 2: 70 | TIER 3: 65]  text
9. BACKTESTING MENTAL:
Win rate em regime ideal: [%]
Win rate fora do regime: [%]
Profit factor estimado: [1.X]
Max losing streak: [N] trades
Frequência real esperada: [X] sinais/hora
10. PONTOS FRACOS:
Falha quando: [situação específica]
Falha quando: [situação específica]
Deve pausar se: [condição de mercado]
11. JUSTIFICATIVA TÉCNICA:  Por que essa estratégia captura edge?  [Explicação matemática/estatística - não aceitar "porque funciona"]
12. PSEUDOCÓDIGO ESTRUTURADO:  ```python  class Strategy_[ID]_[Nome]:  def init(self):  self.id = [ID]  self.name = "[Nome]"  self.tier = [1/2/3]  self.target_frequency = [X] # sinais/hora  self.ideal_regime = "[Regime]"
Parâmetros dos indicadores
self.[param1] = [valor]  self.[param2] = [valor]
Thresholds por TIER
self.min_confidence = [0.80/0.70/0.65]
def check_entry(self, candles, market_state):
1. Validação mínima
if len(candles) < 50:  return None
2. Calcular indicadores
[indicador1] = self._calc_indicador1  [indicador2] = self._calc_indicador2
3. Filtro de regime (TIER 1/2)
if self.tier in:[1][2]  if market_state['regime'] != self.ideal_regime:  return None
4. Filtro de volatilidade
if not self._volatility_check(candles, tier=self.tier):  return None
5. Lógica de entrada CALL
if [condição1] AND [condição2]:  confidence = self._calc_confidence(candles, market_state)  if confidence >= self.min_confidence:  return {  'direction': 'CALL',  'confidence': confidence,  'expiration': 60,  'strategy_id': self.id,  'tier': self.tier  }
6. Lógica PUT
elif [condição1] AND [condição2]:
[mesmo formato]
return None
def _calc_confidence(self, candles, market_state):  score = 50
[Implementar sistema de pontos]
return min(100, max(0, score))
EXECUTE AGORA: Crie estratégia #[ID] completa e estruturada.  text
📋 FASE 2: ATAQUE (Devil's Advocate) - OTIMIZADA
Depois de receber Fase 1:
DESTRUIÇÃO CRÍTICA - ESTRATÉGIA #[ID]  Você é um trader cético especializado em encontrar FALÁCIAS em estratégias.  Sua missão: DESTRUIR a estratégia abaixo ou APROVÁ-LA com modificações.  ESTRATÉGIA PROPOSTA:  [Cole output completo da Fase 1]  ANÁLISE CRÍTICA (8 TESTES):
TESTE DA FALÁCIA DO APOSTADOR:  Assume que eventos independentes influenciam o futuro?  Ex: "Após 3 vermelhos, maior chance de verde"  [ ] SIM - REJEITAR imediatamente  [ ] NÃO - Continuar análise
TESTE DE OVERFITTING:  Parâmetros muito específicos sem justificativa?  Ex: RSI exatamente em 28.7, BB(19.5, 2.13)  [ ] SIM - REJEITAR ou simplificar  [ ] NÃO - OK
TESTE DE CURVE FITTING:  Funciona se mudar 1 parâmetro?  Ex: BB(20,2) → BB(21,2) = desmorona?  [ ] FRÁGIL - Precisa ajustar  [ ] ROBUSTO - OK
TESTE DE FREQUÊNCIA REALISTA:  Alvo: [X] sinais/hora  Estimativa sua baseado na lógica: [Y] sinais/hora  [ ] Muito distante (>50% diferença) - AJUSTAR thresholds  [ ] Próximo (±20%) - OK
TESTE DE TIER ADEQUACY:  Estratégia classificada como TIER [X]  Win rate esperado: [Y]%  Frequência: [Z]/hora  Isso faz sentido?  TIER 1: WR >68%, freq 2-4/h  TIER 2: WR 63-68%, freq 3-5/h  TIER 3: WR 58-63%, freq 5-8/h  [ ] Classificação errada - Sugerir novo TIER  [ ] Classificação correta - OK
TESTE DE LÓGICA ECONÔMICA:  Edge capturado tem fundamento matemático/estatístico?  Ou é só pattern matching?  [ ] SÓ PATTERN - REJEITAR  [ ] TEM LÓGICA - Explicar qual
TESTE DE EXECUTION REALITY:  Considera delay de execução?  Indicadores podem repintar?  Confirmação de candle evita isso?  [ ] UTÓPICO - Ajustar  [ ] REALISTA - OK
TESTE DE CORRELAÇÃO:  Essa estratégia é suficientemente DIFERENTE das outras no TIER?  Indicadores principais: [listar]  Se já existe similar: REJEITAR  Se nova: OK  SCORE FINAL DE VIABILIDADE (0-10):  Originalidade: [0-10]  Robustez: [0-10]  Realismo: [0-10]  Adequação ao TIER: [0-10]  Média: [X]/10  VEREDICTO:  [ ] APROVADA (score ≥7) - Pode ir pra Fase 3  [ ] APROVADA COM MODIFICAÇÕES (score 5-6) - Liste mudanças:
[Modificação específica]
[Modificação específica]  [ ] REJEITADA (score <5) - Motivos:
[Motivo crítico]
[Motivo crítico]  Se REJEITADA: Sugira UMA modificação que salvaria.  text
📋 FASE 3: VALIDAÇÃO (Risk Manager) - OTIMIZADA
Se passou da Fase 2:
VALIDAÇÃO FINAL - ESTRATÉGIA #[ID]  Você é risk manager de hedge fund gerenciando sistema de 45 estratégias.  Estratégia #[ID] passou no Devil's Advocate. Validar para produção.  ESTRATÉGIA (versão aprovada/modificada):  [Cole versão da Fase 2]  ANÁLISE DE RISCO:
WIN RATE REALISTA:  Claim da estratégia: [X]%  Sua avaliação conservadora: [Y]%  (Sempre reduza 3-5% do claim)  Se sua avaliação:  TIER 1: <68% = REJEITAR  TIER 2: <63% = REJEITAR  TIER 3: <58% = REJEITAR
PROFIT FACTOR:  Assumir payout 80%:  Avg Win = +$8 (stake $10)  Avg Loss = -$10  Win Rate = [Y]% (sua avaliação)  PF = (8 × WR) / (10 × (1-WR))  PF = [calcule]  Threshold:  TIER 1: PF >1.6 = OK  TIER 2: PF >1.4 = OK  TIER 3: PF >1.3 = OK
MAX DRAWDOWN TEÓRICO:  Assumir losing streak de:  TIER 1: 12 trades consecutivos perdidos  TIER 2: 15 trades  TIER 3: 20 trades  Com position size 1%:  DD = [calcule]%  Threshold:  TIER 1: DD <8% = OK  TIER 2: DD <12% = OK  TIER 3: DD <18% = OK
SHARPE RATIO ESTIMADO:  Fórmula simplificada:  SR ≈ (PF - 1) × √(trades/dia) / volatility_factor  Assumir volatility_factor = 1.5  Trades/dia = [freq/hora] × 12h = [X]  SR = [calcule]  Threshold:  TIER 1: SR >1.5 = OK  TIER 2: SR >1.2 = OK  TIER 3: SR >1.0 = OK
FREQUÊNCIA vs TIER:  Alvo: [X] sinais/hora  Tier: [Y]  Valida:  TIER 1: 2-4/h = OK  TIER 2: 3-5/h = OK  TIER 3: 5-8/h = OK  Se fora do range: RECLASSIFICAR tier
CORRELAÇÃO COM PORTFOLIO:  No mesmo TIER, já temos:  [Liste estratégias similares]  Se >3 estratégias muito parecidas no TIER: REJEITAR  Se decorrelacionada: OK
ASSET ADEQUACY:  Asset: [V75/V100/Crash/Boom]  Regime ideal: [X]  Esse asset faz sentido para o regime?  V75/V100: Ranging/Universal  Crash/Boom: Volatile/Breakout  Step Index: Trending
STRESS TEST:  Como estratégia se comporta em:  Volatilidade extrema (ATR 3x média): [perde/ganha/neutra]  Trending forte (ADX >40): [comportamento]  Flat market (range <0.5% por hora): [comportamento]  CHECKLIST FINAL:  [ ] Win rate ≥ threshold do TIER  [ ] Profit factor ≥ threshold  [ ] Max DD ≤ limite do TIER  [ ] Sharpe ≥ threshold  [ ] Frequência dentro do range  [ ] Decorrelacionada no TIER  [ ] Asset adequado ao regime  [ ] Lógica sólida (não gambler's fallacy)  DECISÃO FINAL:  [ ] ✅ APROVAR PARA PRODUÇÃO  [ ] ⚠️ MODIFICAR E RE-VALIDAR:  Mudanças necessárias:
[Específica]
[Específica]  [ ] ❌ REJEITAR:  Motivos críticos:
[Motivo]
[Motivo]  Se APROVAR:  Gere documentação final em Python (código completo, não pseudo).  text
🎯 WORKFLOW EXECUTÁVEL (3 DIAS)
DIA 1: Matriz + 15 Estratégias
Manhã (2h):
Executar FASE 0 no Claude → Gerar matriz de 45
Validar distribuição (15 TIER1, 18 TIER2, 12 TIER3)
Salvar matriz em Excel/Sheets
Tarde (4h):
Criar estratégias #1-15 (todas TIER 1):
Executar Fase 1 → Fase 2 → Fase 3 para cada
Salvar aprovadas em pasta strategies/tier1/
Resultado: 12-15 estratégias TIER 1 aprovadas
DIA 2: 18 Estratégias TIER 2
Dia inteiro (6h):
Criar estratégias #16-33 (TIER 2):
Usar mesmo workflow 3 fases
Focar em frequência média (3-5/h)
Salvar em strategies/tier2/
Resultado: 15-18 estratégias TIER 2 aprovadas
DIA 3: 12 Estratégias TIER 3 + Revisão
Manhã (3h):
Criar estratégias #34-45 (TIER 3):
Estratégias de alta frequência
Win rate pode ser menor (58-63%)
Salvar em strategies/tier3/
Tarde (3h):
Revisão geral do portfolio:
Rodar análise de correlação entre todas 45
Validar frequência total:
TIER 1: 30-60 sinais/h
TIER 2: 54-90 sinais/h
TIER 3: 60-96 sinais/h
Ajustar se necessário
Resultado: 40-45 estratégias aprovadas, prontas para implementar
📊 CONTROLE DE PROGRESSO
Planilha de Tracking
🏁 TL;DR - EXECUTE ISSO
HOJE: Rodar FASE 0 (matriz) + criar 5 estratégias TIER 1
AMANHÃ: Completar TIER 1 (15 total) + começar TIER 2
DIA 3: Completar TIER 2 e 3 + revisão final
Diferença deste framework:
✅ Matriz define tudo ANTES (não improvisa)
✅ Classificação por TIER desde o início
✅ Frequência é critério OBRIGATÓRIO
✅ Filtros específicos por TIER embutidos
✅ 45 estratégias → 3 outputs (Conservative/Balanced/Aggressive)
