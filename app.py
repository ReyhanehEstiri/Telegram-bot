import logging

from dotenv import load_dotenv

from src.configs.config import CONFIG
from src.models.telegram_bot import TelegramBot

load_dotenv()

# Configure logging
LOG_LEVEL = CONFIG.get("log_level", "INFO").upper()
logging.basicConfig(format="%(asctime)s - %(levelname)s - %(name)s - %(message)s", level=LOG_LEVEL)

logger = logging.getLogger(__name__)

if __name__ == "__main__":
    try:
        logger.info(f"Starting service")

        bot = TelegramBot()
        bot.initialize()
        bot.run()
    except Exception as e:
        logger.critical(f"Bot failed to start: {e}")
        raise
