
import os
import logging
from datetime import datetime, timezone
from functools import wraps

from dotenv import load_dotenv

load_dotenv()

# Security audit logger
os.makedirs("logs", exist_ok=True)

audit_logger = logging.getLogger("security_audit")
audit_logger.setLevel(logging.INFO)

if not audit_logger.handlers:
    handler = logging.FileHandler(
        "logs/security_audit.log",
        encoding="utf-8"
    )
    handler.setFormatter(
        logging.Formatter("%(asctime)s | %(message)s")
    )
    audit_logger.addHandler(handler)


def get_admin_ids():
    """Load authorized Telegram admin IDs."""
    raw_ids = os.getenv("WHITELISTED_ADMINS", "")

    if not raw_ids.strip():
        raise RuntimeError(
            "WHITELISTED_ADMINS is missing in .env"
        )

    try:
        return {
            int(user_id.strip())
            for user_id in raw_ids.split(",")
            if user_id.strip()
        }
    except ValueError as error:
        raise RuntimeError(
            "WHITELISTED_ADMINS must contain numeric Telegram IDs"
        ) from error


def is_admin(user_id):
    """Check whether a Telegram user is authorized."""
    return user_id in get_admin_ids()


async def check_access(update, context):
    """Reject unauthorized users and record the attempt."""
    user = update.effective_user

    if user is None or not is_admin(user.id):
        user_id = user.id if user else "unknown"
        username = user.username if user else "unknown"

        if update.message:
            attempted_command = update.message.text or "unknown"
        elif update.callback_query:
            attempted_command = update.callback_query.data or "unknown"
        else:
            attempted_command = "unknown"

        timestamp = datetime.now(timezone.utc).isoformat()

        audit_logger.warning(
            "DENIED | user_id=%s | username=%s | "
            "attempt=%s | timestamp=%s",
            user_id,
            username,
            attempted_command,
            timestamp
        )

        if update.callback_query:
            await update.callback_query.answer(
                "403 Forbidden: Access Denied",
                show_alert=True
            )
        elif update.effective_message:
            await update.effective_message.reply_text(
                "403 Forbidden: Access Denied"
            )

        return False

    return True


def admin_only(func):
    """Decorator to protect Telegram command handlers."""

    @wraps(func)
    async def wrapper(update, context, *args, **kwargs):
        if not await check_access(update, context):
            return

        return await func(update, context, *args, **kwargs)

    return wrapper
