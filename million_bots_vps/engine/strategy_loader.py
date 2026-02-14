"""
Strategy Loader - Carregamento dinâmico de estratégias
"""
import os
import importlib.util
import inspect
import logging
from typing import Dict, Any

# Tentar importar a classe base para verificação de tipo
try:
    from strategies.base import BaseStrategy
except ImportError:
    BaseStrategy = None

logger = logging.getLogger(__name__)

class StrategyLoader:
    """
    Varre a pasta 'strategies/' e carrega automaticamente todas as classes
    que parecem ser estratégias (herdam de BaseStrategy ou têm generate_signal).
    """

    def __init__(self, strategies_dir: str = "strategies"):
        self.strategies_dir = strategies_dir
        self.loaded_strategies: Dict[str, Any] = {}

    def load_all(self) -> Dict[str, Any]:
        """
        Executa o scan e retorna dicionário {nome_da_estrategia: instancia}
        """
        logger.info(f"🔍 Scanning for strategies in '{self.strategies_dir}'...")
        
        # Caminho absoluto
        current_dir = os.getcwd()
        abs_strategies_dir = os.path.join(current_dir, "million_bots_vps", self.strategies_dir)
        
        # Fallback se não estiver rodando da raiz
        if not os.path.exists(abs_strategies_dir):
            abs_strategies_dir = os.path.join(current_dir, self.strategies_dir)

        if not os.path.exists(abs_strategies_dir):
            logger.error(f"❌ Strategy directory not found: {abs_strategies_dir}")
            return {}

        self.loaded_strategies = {}

        # Scan recursivo simples
        for root, dirs, files in os.walk(abs_strategies_dir):
            for file in files:
                if file.endswith(".py") and file != "base.py" and file != "__init__.py":
                    self._load_file(os.path.join(root, file))

        logger.info(f"✅ Loaded {len(self.loaded_strategies)} strategies: {list(self.loaded_strategies.keys())}")
        return self.loaded_strategies

    def _load_file(self, file_path: str):
        """Carrega um arquivo específico e procura por classes de estratégia"""
        try:
            # Criar spec de módulo
            module_name = os.path.basename(file_path).replace(".py", "")
            spec = importlib.util.spec_from_file_location(module_name, file_path)
            
            if spec and spec.loader:
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                
                # Inspecionar classes do módulo
                for name, obj in inspect.getmembers(module, inspect.isclass):
                    # Critérios para ser uma estratégia:
                    # 1. Não é a própria BaseStrategy
                    # 2. Tem método 'generate_signal'
                    # 3. (Opcional) Herda de BaseStrategy
                    
                    if name == "BaseStrategy":
                        continue
                        
                    has_signal_method = hasattr(obj, 'generate_signal') and callable(getattr(obj, 'generate_signal'))
                    has_check_entry = hasattr(obj, 'check_entry') and callable(getattr(obj, 'check_entry'))
                    is_subclass = BaseStrategy and issubclass(obj, BaseStrategy)
                    
                    if has_signal_method or has_check_entry: # Aceita ambos
                        try:
                            instance = obj()
                            # Se tiver check_entry mas não generate_signal, cria um wrapper
                            if has_check_entry and not has_signal_method:
                                # Patch dinâmico para compatibilidade
                                original_check_entry = getattr(instance, 'check_entry')
                                
                                def wrapper(df):
                                    # 1. Converter DF para list of dicts (candles)
                                    # Esperado: 'open', 'high', 'low', 'close', 'timestamp'
                                    # O DF do bot geralmente tem colunas lowercase.
                                    # Validar se 'time' ou 'timestamp' existe
                                    if df.empty:
                                        return None
                                        
                                    # Mapping columns if necessary (assuming df matches expected format)
                                    candles = df.to_dict('records')
                                    
                                    # 2. Criar market_state
                                    last_candle = candles[-1]
                                    timestamp = last_candle.get('time', last_candle.get('timestamp', last_candle.get('epoch', 0)))
                                    
                                    # Tentar extrair hora se possível, ou usar 12 (meio dia) como fallback seguro
                                    # Em produção, o DF deveria ter essas infos ou ser calculado aqui
                                    from datetime import datetime
                                    try:
                                        dt = datetime.fromtimestamp(timestamp)
                                        hour_utc = dt.hour
                                    except:
                                        hour_utc = 12
                                        
                                    market_state = {
                                        'timestamp': timestamp,
                                        'hour_utc': hour_utc,
                                        # TODO: Adicionar mais metadados se necessário
                                    }
                                    
                                    # 3. Chamar check_entry
                                    return original_check_entry(candles, market_state)
                                
                                # Anexar o wrapper à instância
                                instance.generate_signal = wrapper
                                logger.info(f"    ↳ Auto-adapted 'check_entry' to 'generate_signal' for {name}")
                            
                            # Usar o nome definido na classe ou o nome da classe
                            strat_name = getattr(instance, 'name', name)
                            self.loaded_strategies[strat_name] = instance
                            logger.debug(f"  ➜ Loaded: {strat_name} from {module_name}")
                        except Exception as e:
                            logger.error(f"  ⚠️ Failed to instantiate {name} from {module_name}: {e}")

        except Exception as e:
            logger.error(f"❌ Error loading file {file_path}: {e}")
