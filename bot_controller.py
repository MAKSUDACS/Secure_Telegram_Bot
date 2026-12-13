
import logging
import asyncio

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

from bot.auth import admin_only, check_access
from core.pipeline import run_pipeline
from core.system_monitor import format_system_info

logger = logging.getLogger(__name__)


@admin_only
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("🖥️ System Info", callback_data="sysinfo"),
            InlineKeyboardButton("⚙️ Run Pipeline", callback_data="pipeline"),
        ]
    ]

    await update.message.reply_text(
        "🔐 Secure Telegram Bot\n\n"
        "Welcome, Admin!\n"
        "Choose an operation:",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


@admin_only
async def sysinfo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = await update.message.reply_text("Collecting system information...")

    try:
        info = await asyncio.to_thread(format_system_info)
        await message.edit_text(info)
    except Exception:
        logger.exception("System monitor failed")
        await message.edit_text("Unable to collect system information.")


@admin_only
async def pipeline_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    message = await update.message.reply_text("Starting pipeline...")

    async def progress(text):
        try:
            await message.edit_text(text)
        except Exception:
            logger.warning("Could not update pipeline progress message.")

    try:
        result = await run_pipeline(progress)

        report_path = result["report_path"]

        summary = (
            "✅ Pipeline Completed!\n\n"
            f"Total Records: {result['total_records']}\n"
            f"Duration: {result['duration']} seconds\n"
            f"Quarantined: {result['quarantined_count']}\n\n"
            f"SHA-256:\n{result['sha256']}"
        )

        await message.edit_text(summary)

        with open(report_path, "rb") as report:
            await update.effective_chat.send_document(
                document=report,
                filename="pipeline_report.csv",
                caption="📄 Pipeline CSV Report",
            )

    except RuntimeError as error:
        await message.edit_text(f"⚠️ {error}")

    except Exception:
        logger.exception("Pipeline command failed")
        await message.edit_text("❌ Pipeline failed. Check the application logs.")


async def menu_callback(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query

    if not await check_access(update, context):
        return

    await query.answer()

    if query.data == "sysinfo":
        try:
            info = await asyncio.to_thread(format_system_info)
            await query.edit_message_text(info)
        except Exception:
            logger.exception("System monitor callback failed")
            await query.edit_message_text(
                "Unable to collect system information."
            )

    elif query.data == "pipeline":
        await query.edit_message_text(
            "Use /run_pipeline to start the pipeline."
        )


def register_handlers(application: Application):
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("sysinfo", sysinfo))
    application.add_handler(
        CommandHandler("run_pipeline", pipeline_command)
    )
    application.add_handler(CallbackQueryHandler(menu_callback))
