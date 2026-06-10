import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

REDIS_CONFIG = {
    "host": os.getenv("REDIS_HOST", "localhost"),
    "port": int(os.getenv("REDIS_PORT", "6379")),
    "db": int(os.getenv("REDIS_DB", "0")),
}

POSTGRES_URL = (
    f"postgresql://{os.getenv('POSTGRES_USER', 'crawler')}:"
    f"{os.getenv('POSTGRES_PASSWORD', 'crawler_dev_2024')}@"
    f"{os.getenv('POSTGRES_HOST', 'localhost')}:"
    f"{os.getenv('POSTGRES_PORT', '5432')}/"
    f"{os.getenv('POSTGRES_DB', 'crawler_db')}"
)

FLASK_CONFIG = {
    "host": os.getenv("FLASK_HOST", "0.0.0.0"),
    "port": int(os.getenv("FLASK_PORT", "5000")),
    "debug": os.getenv("FLASK_DEBUG", "false").lower() == "true",
}

CRAWLER_CONFIG = {
    "concurrent_requests": int(os.getenv("CRAWLER_CONCURRENT_REQUESTS", "16")),
    "download_delay": float(os.getenv("CRAWLER_DOWNLOAD_DELAY", "1.0")),
    "proxy_enabled": os.getenv("CRAWLER_PROXY_ENABLED", "false").lower() == "true",
    "log_level": os.getenv("CRAWLER_LOG_LEVEL", "INFO"),
}
