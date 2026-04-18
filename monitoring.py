from dotenv import load_dotenv
#pakiety z katalogu
from logger_setup import setup_logging

load_dotenv(".env")
# ========================
# Konfiguracja logowania
# ========================
log_path = os.path.join(BASE_DIR, "logs", "monitoring.log")
setup_logging(log_file_path=log_path, log_level=logging.DEBUG)  # INFO
logger = logging.getLogger(__name__)
