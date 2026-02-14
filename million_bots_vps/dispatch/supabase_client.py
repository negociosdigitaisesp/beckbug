import logging
import os
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

class SupabaseManager:
    """
    Synchronous Supabase client wrapper for Master Bot.
    """
    def __init__(self):
        self.client = None

    def connect(self):
        try:
            from supabase import create_client
            url = os.getenv("SUPABASE_URL")
            key = os.getenv("SUPABASE_SERVICE_KEY") or os.getenv("SUPABASE_SERVICE_ROLE_KEY")
            
            if not url or not key:
                logger.error("❌ Missing SUPABASE_URL or keys in .env")
                return

            self.client = create_client(url, key)
            logger.info("✅ Supabase Manager Connected")
        except Exception as e:
            logger.error(f"❌ Supabase Connection Failed: {e}")

    def send_signal(self, signal):
        if not self.client:
            return False
            
        try:
             # Preparar payload
            payload = {
                'asset': signal.get('asset'),
                'strategy': signal.get('strategy'),
                'direction': signal.get('direction'),
                'confidence': signal.get('confidence'),
                'allocation': signal.get('allocation', 100),
                'regime': signal.get('regime'),
                'expiry_seconds': signal.get('expiry_seconds', 60),
            }
            
            self.client.table("active_signals").insert(payload).execute()
            return True
        except Exception as e:
            logger.error(f"❌ Error sending signal: {e}")
            return False
