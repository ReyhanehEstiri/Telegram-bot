import logging
import os
from typing import List, Optional

from services.dollar_service import DollarService
from services.gold_service import GoldService
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
from telegram.ext import (
    Application,
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    CallbackQueryHandler,
)

from src.configs.config import CONFIG

from src.messages.dev_messages import *
from src.messages.global_messages import *

from src.messages.dev_messages import deploy_success_message
from src.messages.global_messages import startup_message
from services.dollar_service import DollarService
from services.gold_service import GoldService
from services.fun_service import FunService


# Configure logging
logger = logging.getLogger(__name__)


class TelegramBot:
    def __init__(self) -> None:
        self.environment = os.getenv("ENVIRONMENT", 'development').lower()
        self.bot_api_key: str = os.getenv("BOT_API_KEY", "")
        self.bot_admins: List[int] = CONFIG.get("bot_admins", [])
        self.webhook_url = os.getenv("WEBHOOK_URL", "")
        self.app: Optional[Application] = None
        self.gold_service = GoldService()
        self.dollar_service = DollarService()
        self.fun_service = FunService()

    def initialize(self) -> None:
        """Initialize the Telegram bot application."""
        if not self.bot_api_key:
            raise ValueError("BOT_API_KEY environment variable is not set")

        self.app = (
            ApplicationBuilder()
            .token(self.bot_api_key)
            .post_init(self.send_startup_message)
            .build()
        )

        self._setup_handlers()

    def _setup_handlers(self) -> None:
        """Set up all command and callback handlers."""
        if not self.app:
            raise RuntimeError("Application not initialized")

        self.app.add_handler(CommandHandler("hello", self.hello))
        self.app.add_handler(CommandHandler("start", self.start))

        self.app.add_handler(CallbackQueryHandler(self.button_click))

    async def hello(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle the /hello command."""
        logger.info(f"User {update.effective_user.id} issued /hello command")
        await update.message.reply_text(f"Hello {update.effective_user.first_name}")

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle the /start command with an inline keyboard."""
        logger.info(f"User {update.effective_user.id} issued /start command")
        keyboard = [
            [InlineKeyboardButton("💰 قیمت طلا", callback_data="gold")],
            [InlineKeyboardButton("💵 قیمت دلار", callback_data="dollar")],
            [InlineKeyboardButton("🎲 سرگرمی", callback_data="fun")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await update.message.reply_text(
            startup_message, reply_markup=reply_markup
        )


    async def handle_price_callback(self, query: CallbackQuery) -> None:
        keyboard = [
            [InlineKeyboardButton("لغو و بازگشت", callback_data="home")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        if query.data == "gold":
            await query.edit_message_text(text=pricing_please_wait_message, reply_markup=reply_markup)
            response_text = self.gold_service.get_full_report()

        elif query.data == "dollar":
            await query.edit_message_text(text=pricing_please_wait_message, reply_markup=reply_markup)
            response_text = self.dollar_service.get_full_report()

        elif query.data.split("_")[0] == "update":
            value = query.data.split("_")[1]
            if value == "gold":
                response_text = self.gold_service.get_full_report(force_update=True)
            elif value == "dollar":
                response_text = self.dollar_service.get_full_report(force_update=True)

            await query.answer(text="به‌روزرسانی شد!")
        else:
            response_text = invalid_option_message

        keyboard = [
            [InlineKeyboardButton("بازگشت", callback_data="home"),
             InlineKeyboardButton("به‌روزرسانی", callback_data=f"update_{query.data}")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        if response_text:
            await query.edit_message_text(text=response_text, reply_markup=reply_markup)

    async def handle_home_callback(self, query: CallbackQuery) -> None:
        keyboard = [
            [InlineKeyboardButton("💰 قیمت طلا", callback_data="gold")],
            [InlineKeyboardButton("💵 قیمت دلار", callback_data="dollar")],
            [InlineKeyboardButton("🎲 سرگرمی", callback_data="fun")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await query.edit_message_text(text=startup_message, reply_markup=reply_markup)

    async def button_click(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle inline keyboard button clicks."""
        query = update.callback_query
        await query.answer()

        logger.info(f"User {query.from_user.id} clicked button: {query.data}")

        query_data = query.data.lower()

        if query_data in ['gold', 'dollar'] or 'update_' in query_data:
            return await self.handle_price_callback(query)
        elif query_data == 'home':
            return await self.handle_home_callback(query)
        elif query_data == 'fun':
            return await self.fun_service.show_fun_menu(query)
        elif query_data in ['dice', 'football', 'darts','basketball','slot_machine']:
            return await self.fun_service.handle_fun_game(query)

        logger.warning(f"Failed to handle callback query data {query_data}: No handler found")

    async def send_startup_message(self, application: Application) -> None:
        """Send startup notification to admins."""
        for admin_id in self.bot_admins:
            try:
                await application.bot.send_message(
                    chat_id=admin_id, text=deploy_success_message
                )
                logger.info(f"Startup message sent to admin {admin_id}")
            except Exception as e:
                logger.error(f"Failed to send startup message to admin {admin_id}: {e}")

    def run(self) -> None:
        """Run the bot."""
        if not self.app:
            raise RuntimeError("Application not initialized")

        if self.environment == 'production':
            logger.info("Running app in production mode!")
            self.app.run_webhook(
                listen=str(os.getenv('HOST', '0.0.0.0')),
                port=int(os.getenv('PORT', 443)),
                url_path=self.bot_api_key,
                webhook_url=self.webhook_url,
            )
        else:
            logger.info("Running app in development mode!")
            self.app.bot.delete_webhook(drop_pending_updates=False)
            self.app.run_polling()
