
import os
import logging
from pathlib import Path

from dotenv import load_dotenv
from telegram.ext import Application

from bot.bot_controller import register_handlers


# Load environment variables
load_dotenv()

# Create required directories
for folder in ("data", "logs", "reports"):
    Path(folder).mkdir(exist_ok=True)

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler("logs/bot.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)


def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()

    if not token:
        raise RuntimeError(
            "TELEGRAM_BOT_TOKEN is missing from your .env file."
        )

    # Validate admin configuration before starting
    from bot.auth import get_admin_ids
    get_admin_ids()

    application = Application.builder().token(token).build()

    register_handlers(application)

    logger.info("Secure Telegram Bot is starting...")

    application.run_polling(
        allowed_updates=["message", "callback_query"]
    )


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("Bot stopped by user.")
    except Exception:
        logger.exception("Bot startup failed.")
