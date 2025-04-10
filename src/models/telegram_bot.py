import logging
import os
from typing import List, Optional
from uuid import uuid4

from src.services.dollar_service import DollarService
from src.services.fun_service import FunService
from src.services.gold_service import GoldService

from telegram import (
    InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery,
    InlineQueryResultArticle, InputTextMessageContent, Update)
from telegram.ext import (
    Application,
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    CallbackQueryHandler,
    InlineQueryHandler
)

from src.configs.config import CONFIG
from src.messages.dev_messages import deploy_success_message
from src.messages.global_messages import *
from src.messages.global_messages import startup_message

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

        self.app.add_handler(InlineQueryHandler(self.inline_query_handler))

    async def inline_query_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        query = update.inline_query.query

        if not query or len(query.split(" ")) != 2:
            return

        if query.split(" ")[0] == 'ToToman':
            value = query.split(" ")[1]
            results = [
                InlineQueryResultArticle(
                    id=str(uuid4()),
                    title="تومان",
                    thumbnail_url="https://upload.wikimedia.org/wikipedia/fr/thumb/2/26/100000_rials_iranian.jpg/500px-100000_rials_iranian.jpg",
                    description=f"{int(self.dollar_service.get_cprice(symbol='USD_FREE') * float(value)):,} تومان",
                    input_message_content=InputTextMessageContent(
                        f"""
در این لحظه مقدار {value} به دلار برابر است با :
💶 {int(self.dollar_service.get_cprice(symbol='USD_FREE') * float(value)):,} تومان

برای برگشت به منوی اصلی برروی /start کلیک کنید
"""
                    ),
                ),
            ]
        elif query.split(" ")[0] == 'FromToman':
            value = query.split(" ")[1]
            results = [
                InlineQueryResultArticle(
                    id=str(uuid4()),
                    title="دلار",
                    thumbnail_url="https://upload.wikimedia.org/wikipedia/commons/thumb/2/23/US_one_dollar_bill%2C_obverse%2C_series_2009.jpg/330px-US_one_dollar_bill%2C_obverse%2C_series_2009.jpg",
                    description=f"{round(float(value) / self.dollar_service.get_cprice(symbol='USD_FREE'), 2):,} دلار",
                    input_message_content=InputTextMessageContent(
                        f"""
در این لحظه مقدار {value} به تومان برابر است با :
💶 {round(float(value) / self.dollar_service.get_cprice(symbol='USD_FREE'), 2):,} دلار

برای برگشت به منوی اصلی برروی /start کلیک کنید
                        """
                    ),
                ),
                InlineQueryResultArticle(
                    id=str(uuid4()),
                    title="یورو",
                    thumbnail_url="https://blog.iranianxe.com/media/image/2018/02/0-300/83.jpg",
                    description=f"{round(float(value) / self.dollar_service.get_cprice(symbol='EUR'), 2):,} یورو",
                    input_message_content=InputTextMessageContent(
                        f"""
در این لحظه مقدار {value} به تومان برابر است با :
💶 {round(float(value) / self.dollar_service.get_cprice(symbol='EUR'), 2):,} یورو

برای برگشت به منوی اصلی برروی /start کلیک کنید
                        """
                    ),
                ),
                InlineQueryResultArticle(
                    id=str(uuid4()),
                    title="پوند",
                    thumbnail_url="https://kiyanexchange.com/wp-content/uploads/2024/12/%D8%AE%D8%B1%DB%8C%D8%AF-%D9%BE%D9%88%D9%86%D8%AF.jpg",
                    description=f"{round(float(value) / self.dollar_service.get_cprice(symbol='GBP'), 2):,} پوند",
                    input_message_content=InputTextMessageContent(
                        f"""
در این لحظه مقدار {value} به تومان برابر است با :
💶 {round(float(value) / self.dollar_service.get_cprice(symbol='GBP'), 2):,} پوند

برای برگشت به منوی اصلی برروی /start کلیک کنید
                        """
                    ),
                ),
            ]

        await update.inline_query.answer(results, cache_time=300, is_personal=False, )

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
            [InlineKeyboardButton("🧮 تبدیل واحدهای ارزی", callback_data="calculator")],
            [InlineKeyboardButton("🎲 سرگرمی", callback_data="fun")],
            [InlineKeyboardButton("ℹ️ درباره ما", callback_data="about")],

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
            [InlineKeyboardButton("🧮 تبدیل واحدهای ارزی", callback_data="calculator")],
            [InlineKeyboardButton("🎲 سرگرمی", callback_data="fun")],
            [InlineKeyboardButton("ℹ️درباره ما ", callback_data="about")],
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
        elif query_data == 'about':
            return await self.show_about_menu(query)
        elif query_data == 'calculator':
            keyboard = [
                [InlineKeyboardButton("دلار به تومان", switch_inline_query_current_chat="ToToman ")],
                [InlineKeyboardButton("تومان به ارزهای دیگر", switch_inline_query_current_chat="FromToman ")],
                [InlineKeyboardButton("بازگشت", callback_data="home")],
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(
                text="برروی گزینه مورد نظر کلیک کنید و سپس بدون تغییر در عبارت تایپ شده فقط عدد مد نظر خود را وارد کنید.",
                reply_markup=reply_markup)
        elif query_data in ['dice', 'football', 'darts', 'basketball', 'slot_machine']:
            return await self.fun_service.handle_fun_game(query)

        elif query_data == "change_language":
            return await self.show_language_menu(query)
        elif query_data.startswith("lang_"):
            return await self.set_language(update, context)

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

    async def show_about_menu(self, query: CallbackQuery) -> None:
        """Show the about section with GitHub link and support message."""
        keyboard = [
            [InlineKeyboardButton("رفتن به GitHub", url="https://github.com/ReyhanehEstiri/Telegram-bot")],
            [InlineKeyboardButton("بازگشت", callback_data="home")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        text = """
        🤖 کد منبع این بات در گیت‌هاب در دسترس عموم قرار دارد.

        ✨ در صورتی که این ابزار برای شما مفید بوده است، خوشحال می‌شویم با دادن ⭐ به پروژه، از ادامه مسیر توسعه آن حمایت فرمایید.

        🙏 با سپاس از همراهی شما 💙
        """

        await query.edit_message_text(text=text, reply_markup=reply_markup)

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
            # self.app.bot.delete_webhook(drop_pending_updates=False)
            self.app.run_polling()
