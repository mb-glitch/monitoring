import time
import os
import requests
import logging
import json
from dotenv import load_dotenv

load_dotenv(".env")
# ========================
# Konfiguracja logowania
# ========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
logger = logging.getLogger(__name__)

class Monitoring:
    '''
    status code
    0    (lub NULL)	OK	Usługa działa idealnie.
    1	 Warning	 Usługa działa, ale np. kończy się miejsce na dysku.
    2	 Critical	Krytyczny błąd aplikacji.
    100+	 App Specific	Możesz tam wpisywać kody błędów ze swojej aplikacji (np. 500 jeśli Twój skrypt Pythona wywalił wyjątek).
    '''
    def __init__(self):
        self.start_time = time.perf_counter()
        self.stop_time = None
        self.status_code = 0
        self.message = {}

    def stop(self):
        """Kończy pomiar czasu."""
        self.stop_time = time.perf_counter()
        
    def get_execute_time_ms(self):
        end = self.stop_time if self.stop_time else time.perf_counter()
        return int((end - self.start_time) * 1000)

    def send(self, status_code: int = None, message: dict = None):
        """Wysyła dane do Twojego API Django."""
        # Jeśli przekazano parametry w send(), nadpisz domyślne
        if status_code: self.status_code = status_code
        if message: self.message.update(message)
        self.message["execute_time_ms"] = self.get_execute_time_ms()

        data = {
            "status_code": self.status_code,
            "message": self.message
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
    


