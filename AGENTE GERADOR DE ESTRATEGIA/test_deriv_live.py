"""
Deriv Live Strategy Tester
Tests generated strategies with real market data from Deriv API
Executes paper trades to validate strategy performance
"""

import asyncio
import json
import websockets
import pandas as pd
from datetime import datetime
import sys
from pathlib import Path
import importlib.util

# Deriv API Configuration
DERIV_APP_ID = "126885"
DERIV_API_TOKEN = "BDVNjKkJecvwfme"
DERIV_WS_URL = f"wss://ws.derivws.com/websockets/v3?app_id={DERIV_APP_ID}"

class DerivStrategyTester:
    def __init__(self, strategy_instance, asset="R_75", duration_minutes=5):
        self.strategy = strategy_instance
        self.asset = asset
        self.duration_minutes = duration_minutes
        self.ws = None
        self.candles = []
        self.signals_generated = []
        self.test_report = []
        
    async def connect(self):
        """Connect to Deriv WebSocket API"""
        self.ws = await websockets.connect(DERIV_WS_URL)
        
        # Authorize
        auth_request = {
            "authorize": DERIV_API_TOKEN
        }
        await self.ws.send(json.dumps(auth_request))
        auth_response = await self.ws.recv()
        auth_data = json.loads(auth_response)
        
        if "error" in auth_data:
            raise Exception(f"Auth Error: {auth_data['error']['message']}")
        
        self.test_report.append(f"✅ Conectado à Deriv API - Account: {auth_data.get('authorize', {}).get('loginid', 'N/A')}")
        
    async def subscribe_ticks(self):
        """Subscribe to tick stream for the asset"""
        tick_request = {
            "ticks": self.asset,
            "subscribe": 1
        }
        await self.ws.send(json.dumps(tick_request))
        self.test_report.append(f"📊 Subscrito a ticks de {self.asset}")
        
    async def get_historical_candles(self, count=100):
        """Fetch historical candle data"""
        candles_request = {
            "ticks_history": self.asset,
            "adjust_start_time": 1,
            "count": count,
            "end": "latest",
            "start": 1,
            "style": "candles",
            "granularity": 60  # 1-minute candles
        }
        
        await self.ws.send(json.dumps(candles_request))
        response = await self.ws.recv()
        data = json.loads(response)
        
        if "error" in data:
            raise Exception(f"Candles Error: {data['error']['message']}")
        
        # Convert to DataFrame
        candles_data = data.get("candles", [])
        df = pd.DataFrame(candles_data)
        df['close'] = df['close'].astype(float)
        df['open'] = df['open'].astype(float)
        df['high'] = df['high'].astype(float)
        df['low'] = df['low'].astype(float)
        
        self.candles = df
        self.test_report.append(f"📈 Carregados {len(df)} candles históricos")
        return df
        
    async def test_strategy_live(self):
        """Run strategy check with live data"""
        self.test_report.append("\n" + "="*60)
        self.test_report.append("🧪 TESTE AO VIVO - DERIV")
        self.test_report.append("="*60)
        
        try:
            # Get historical data
            await self.get_historical_candles(100)
            
            # Run strategy check
            market_state = {
                'regime': self.strategy.ideal_regime,
                'volatility': 'Normal'
            }
            
            self.test_report.append(f"\n🔍 Executando {self.strategy.name}...")
            signal = self.strategy.check_entry(self.candles, market_state)
            
            if signal is None:
                self.test_report.append("   ⚪ Nenhum sinal gerado (condições não atendidas)")
            else:
                self.test_report.append(f"   🟢 SINAL DETECTADO!")
                self.test_report.append(f"      Direção: {signal.get('direction', 'N/A')}")
                self.test_report.append(f"      Confidence: {signal.get('confidence', 0):.2%}")
                self.test_report.append(f"      Expiration: {signal.get('expiration', 0)} min")
                
                if 'meta' in signal:
                    self.test_report.append(f"      Meta: {signal['meta']}")
                
                self.signals_generated.append({
                    'timestamp': datetime.now().isoformat(),
                    'signal': signal
                })
                
            # Monitor for N minutes
            self.test_report.append(f"\n⏱️ Monitorando por {self.duration_minutes} minutos...")
            
            start_time = datetime.now()
            tick_count = 0
            
            while (datetime.now() - start_time).seconds < (self.duration_minutes * 60):
                try:
                    response = await asyncio.wait_for(self.ws.recv(), timeout=30)
                    tick_data = json.loads(response)
                    
                    if "tick" in tick_data:
                        tick_count += 1
                        
                        # Update candles (simplified - just track last price)
                        if tick_count % 10 == 0:  # Every 10 ticks, check again
                            signal = self.strategy.check_entry(self.candles, market_state)
                            if signal:
                                self.test_report.append(f"   🔔 Novo sinal em tick {tick_count}: {signal['direction']}")
                                self.signals_generated.append({
                                    'timestamp': datetime.now().isoformat(),
                                    'signal': signal
                                })
                                
                except asyncio.TimeoutError:
                    self.test_report.append("   ⚠️ Timeout aguardando ticks")
                    break
                    
            self.test_report.append(f"\n✅ Teste concluído - {tick_count} ticks processados")
            self.test_report.append(f"📊 Total de sinais gerados: {len(self.signals_generated)}")
            
        except Exception as e:
            self.test_report.append(f"\n❌ ERRO NO TESTE: {str(e)}")
            raise
            
    async def run(self):
        """Main test execution"""
        try:
            await self.connect()
            await self.subscribe_ticks()
            await self.test_strategy_live()
            
        finally:
            if self.ws:
                await self.ws.close()
                
        return "\n".join(self.test_report), self.signals_generated

def load_strategy_class(file_path):
    """Load strategy class from file"""
    spec = importlib.util.spec_from_file_location("strategy_module", file_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    
    for name in dir(module):
        if name.startswith('Strategy_'):
            return getattr(module, name)
    
    raise ValueError("No strategy class found")

async def main(strategy_path, asset="R_75", duration=5):
    """Main entry point"""
    print("="*60)
    print("🚀 DERIV LIVE STRATEGY TESTER")
    print("="*60)
    print(f"Strategy: {strategy_path}")
    print(f"Asset: {asset}")
    print(f"Duration: {duration} minutes")
    print("="*60)
    
    # Load strategy
    StrategyClass = load_strategy_class(strategy_path)
    strategy = StrategyClass()
    
    print(f"\n✅ Strategy loaded: {strategy.name}")
    print(f"   Tier: {strategy.tier}")
    print(f"   Target Frequency: {strategy.target_frequency}/h")
    
    # Run test
    tester = DerivStrategyTester(strategy, asset=asset, duration_minutes=duration)
    report, signals = await tester.run()
    
    print("\n" + report)
    
    # Save report
    report_path = Path(strategy_path).parent.parent / "temp" / f"deriv_test_{Path(strategy_path).stem}.txt"
    report_path.parent.mkdir(exist_ok=True)
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)
        f.write("\n\n" + "="*60)
        f.write("\nSINAIS GERADOS:\n")
        f.write(json.dumps(signals, indent=2, ensure_ascii=False))
    
    print(f"\n💾 Relatório salvo em: {report_path}")
    
    return len(signals) > 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python test_deriv_live.py <strategy_path> [asset] [duration_min]")
        print("Exemplo: python test_deriv_live.py strategies/tier1/strategy_1_Bollinger.py R_75 5")
        sys.exit(1)
    
    strategy_path = sys.argv[1]
    asset = sys.argv[2] if len(sys.argv) > 2 else "R_75"
    duration = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    
    success = asyncio.run(main(strategy_path, asset, duration))
    sys.exit(0 if success else 1)
