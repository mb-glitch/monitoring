import time
import os
import requests
import logging
from dotenv import load_dotenv
#pakiety z katalogu
#from logger_setup import setup_logging

load_dotenv(".env")
# ========================
# Konfiguracja logowania
# ========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
log_path = os.path.join(BASE_DIR, "logs", "monitoring.log")
#setup_logging(log_file_path=log_path, log_level=logging.DEBUG)  # INFO
logger = logging.getLogger(__name__)

class Monitoring:
    def __init__(self):
        self.start_time = None
        self.stop_time = None
        self.status = "ok"
        self.status_code = None
        self.message = ""

    def start(self):
        """Rozpoczyna pomiar czasu."""
        self.start_time = time.perf_counter()
    
    def stop(self):
        """Kończy pomiar czasu."""
        self.stop_time = time.perf_counter()
        
    def get_execute_time_ms(self):
        """Oblicza czas wykonania."""
        if self.start_time and self.stop_time:
            return int((self.stop_time - self.start_time) * 1000)
        return None
    
    def send(self, status=None, status_code=None, message=None):
        """Wysyła dane do Twojego API Django."""
        if not self.stop_time:
            self.stop() # Upewnij się, że czas został zatrzymany

        # Jeśli przekazano parametry w send(), nadpisz domyślne
        if status: self.status = status
        if status_code: self.status_code = status_code
        if message: self.message = message

        data = {
            "status": self.status,
            "status_code": self.status_code,
            "execute_time_ms": self.get_execute_time_ms(),
            "message": str(self.message)[:1000] # Bezpieczne przycięcie
        }
        
        token = os.getenv("TOKEN")
        url = os.getenv("URL_MONITORING")
        
        headers = {
            "Authorization": f"Token {token}"
        }

        try:
            response = requests.post(url, json=data, headers=headers, timeout=10)
            logger.info(f"Monitoring sent: {response.status_code}")
            if response.status_code != 201:
                logger.error(f"Monitoring error: {response.text}")
        except Exception as e:
            logger.error(f"Failed to connect to monitoring API: {e}")
    


