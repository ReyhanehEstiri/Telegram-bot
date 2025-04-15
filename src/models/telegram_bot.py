import logging
import os
from typing import List, Optional
from uuid import uuid4

from src.services.admin_services import AdminService
from src.services.dollar_service import DollarService
from src.services.crypto_service import CryptoService
from src.services.fun_service import FunService
from src.services.news_service import NewsService
from src.services.gold_service import GoldService

from telegram import (
    InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery,
    InlineQueryResultArticle, InputTextMessageContent, Update, ReactionTypeEmoji)
from telegram.ext import (
    Application,
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    CallbackQueryHandler,
    InlineQueryHandler,
    MessageHandler,
    filters
)

from src.configs.config import CONFIG
from src.messages.dev_messages import *
from src.messages.global_messages import *
from src.keyboards.global_keyboards import *
from src.data.user_repo import UserRepository
from functools import wraps

# Configure logging
logger = logging.getLogger(__name__)

user_repo = UserRepository()

def user_tracking_middleware(func):
    @wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE, *args, **kwargs):
        try:
            user = update.effective_user
            if user:
                if user_repo.is_banned(user_id=user.id):
                    if update.callback_query:
                        await update.callback_query.message.reply_text(text="🍌 You are banned from this bot!")
                    else:
                        await update.message.set_reaction(reaction='🍌')
                        await update.message.reply_text(text="🍌 You are banned from this bot!")
                    return
                
                try:
                    user_repo.add_or_update_user(user, context.bot)
                except Exception as e:
                    print(f"[!] Failed to track user {user.id}: {e}")
            return await func(update, context, *args, **kwargs)
        except Exception as e:
            logger.error(e)
    return wrapper
    

class TelegramBot:
    def __init__(self) -> None:
        self.environment = os.getenv("ENVIRONMENT", 'development').lower()
        self.bot_api_key: str = os.getenv("BOT_API_KEY", "")
        self.bot_admins: List[int] = CONFIG.get("bot_admins", [])
        self.webhook_url = os.getenv("WEBHOOK_URL", "")
        self.app: Optional[Application] = None
        self.gold_service = GoldService()
        self.dollar_service = DollarService()
        self.crypto_service = CryptoService()
        self.fun_service = FunService()
        self.news_service = NewsService()
        self.admin_service = AdminService()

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

        self.app.add_handler(CommandHandler("start", user_tracking_middleware(self.start)))
        self.app.add_handler(CallbackQueryHandler(user_tracking_middleware(self.button_click)))
        self.app.add_handler(InlineQueryHandler(user_tracking_middleware(self.inline_query_handler)))

        self.app.add_handler(MessageHandler(
                filters.TEXT & filters.REPLY & filters.User(self.bot_admins),
                user_tracking_middleware(self.handle_admin_reply_to_support))
                )
            
        self.app.add_handler(MessageHandler(
            filters.TEXT & filters.User(self.bot_admins),
            user_tracking_middleware(self.handle_admin_user_message_input))
            )

    async def inline_query_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        query = update.inline_query.query

        reply_markup = InlineKeyboardMarkup(back_to_calculator_new_message_keyboard)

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

{bot_tag}
"""
                    ),
                    reply_markup=reply_markup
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

{bot_tag}
                        """
                    ),
                    reply_markup=reply_markup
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

{bot_tag}
                        """
                    ),
                    reply_markup=reply_markup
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

{bot_tag}
                        """
                    ),
                    reply_markup=reply_markup
                ),
            ]

        await update.inline_query.answer(results, cache_time=300, is_personal=False, )

    def isAdmin(self, user_id):
        return user_id in self.bot_admins

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle the /start command with an inline keyboard."""
        user_repo.log_activity(update.effective_user.id, "start")
        logger.info(f"User {update.effective_user.id} issued /start command")
        user_id = update.message.chat.id
        reply_markup = InlineKeyboardMarkup(admin_main_menu_keyboard if self.isAdmin(user_id) else main_menu_keyboard)

        await update.message.reply_text(
            startup_message, reply_markup=reply_markup
        )

    async def handle_user_management(self, query: CallbackQuery):
        if not self.isAdmin(query.from_user.id):
            return
        
        await query.edit_message_text(
            text=manage_users_menu_message,
            reply_markup=InlineKeyboardMarkup(user_management_keyboard)
        )

    async def handle_ban_user(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self.isAdmin(update.message.from_user.id):
            return
        
        try:
            user_input = update.message.text.strip()
            if user_input.startswith('@'):
                user = user_repo.get_user_by_username(user_input[1:])
            else:
                user = user_repo.get_user(int(user_input))
            
            if user:
                user_repo.ban_user(user['id'])
                await update.message.reply_text(ban_success_message)
            else:
                await update.message.reply_text(user_not_found_message)
        except Exception as e:
            await update.message.reply_text(f"خطا: {str(e)}")

    async def handle_unban_user(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self.isAdmin(update.message.from_user.id):
            return
        
        try:
            user_input = update.message.text.strip()
            if user_input.startswith('@'):
                user = user_repo.get_user_by_username(user_input[1:])
            else:
                user = user_repo.get_user(int(user_input))
            
            if user:
                user_repo.unban_user(user['id'])
                await update.message.reply_text(unban_success_message)
            else:
                await update.message.reply_text(user_not_found_message)
        except Exception as e:
            await update.message.reply_text(f"خطا: {str(e)}")

    async def handle_user_info(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self.isAdmin(update.message.from_user.id):
            return
        
        try:
            user_input = update.message.text.strip()
            if user_input.startswith('@'):
                user = user_repo.get_user_by_username(user_input[1:])
            else:
                user = user_repo.get_user(int(user_input))
            
            if user:
                status = "مسدود شده" if user_repo.is_banned(user['id']) else "فعال"
                await update.message.reply_text(
                    user_info_message.format(
                        id=user['id'],
                        first_name=user['first_name'],
                        last_name=user['last_name'] or '',
                        username=user['username'] or 'ندارد',
                        language_code=user['language_code'] or 'نامشخص',
                        join_date=user['join_datetime'],
                        status=status
                    )
                )
            else:
                await update.message.reply_text(user_not_found_message)
        except Exception as e:
            await update.message.reply_text(f"خطا: {str(e)}")

    async def handle_growth_chart(self, query: CallbackQuery):
        if not self.isAdmin(query.from_user.id):
            return
        
        chart = self.admin_service.generate_growth_chart()
        if chart:
            await query.message.reply_photo(
                photo=chart,
                caption="📈 نمودار رشد کاربران در 30 روز اخیر"
            )
        else:
            await query.answer("داده‌ای برای نمایش وجود ندارد.")

    async def handle_activity_stats(self, query: CallbackQuery):
        if not self.isAdmin(query.from_user.id):
            return
        
        stats = self.admin_service.get_user_activity_stats()
        peak_hours = self.admin_service.get_peak_usage_hours()
        
        stats_text = "\n".join([f"{day}:\n{count} فعالیت" for day, count in stats])
        peak_text = "\n".join([f"ساعت {hour} UTC:\n {count} فعالیت" for hour, count in peak_hours])
        
        await query.edit_message_text(
            text=usage_stats_message.format(
                activity_stats=stats_text,
                peak_hours=peak_text
            ),
            reply_markup=InlineKeyboardMarkup(stats_keyboard)
        )

    async def handle_export_data(self, query: CallbackQuery):
        if not self.isAdmin(query.from_user.id):
            return
        
        excel_file = self.admin_service.export_to_csv()
        await query.message.reply_document(
            document=excel_file,
            filename="bot_data.xlsx",
            caption="📊 خروجی داده‌های ربات"
        )

    async def handle_backup(self, query: CallbackQuery):
        if not self.isAdmin(query.from_user.id):
            return
        
        # Implement actual backup logic
        await query.answer(backup_success_message)

    async def show_stats(self, query: CallbackQuery) -> None:
        """Show statistics dashboard for admins"""
        if not self.isAdmin(query.from_user.id):
            return
        
        # Get statistics data
        total_users = user_repo.get_total_users_count()
        new_users = user_repo.get_new_users_count()
        active_users = user_repo.get_active_users_count()
        
        # Language distribution
        lang_data = user_repo.get_users_by_language()
        total_lang = sum(lang_data.values())
        lang_lines = []
        for lang, count in lang_data.items():
            percentage = (count / total_lang) * 100 if total_lang else 0
            lang_lines.append(language_line.format(
                language=lang or "Unknown",
                count=count,
                percentage=percentage
            ))
        
        # Growth chart (simple text-based)
        growth_data = user_repo.get_users_growth_data()
        growth_chart = self._generate_growth_chart(growth_data)
        
        # Format the message
        message = stats_message.format(
            total_users=total_users,
            new_users=new_users,
            active_users=active_users,
            language_distribution="\n".join(lang_lines),
            growth_chart=growth_chart
        )
        
        reply_markup = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔄 بروزرسانی آمار", callback_data="admin_refresh_stats")],
            [InlineKeyboardButton("🏠 بازگشت به خانه", callback_data="home")]
        ])
        
        await query.answer("آمار به روز شد.")
        await query.edit_message_text(
            text=message,
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )
    
    def _generate_growth_chart(self, growth_data) -> str:
        """Generate a simple text-based growth chart"""
        if not growth_data:
            return "هیچ داده‌ای موجود نیست"
        
        max_count = max(day[1] for day in growth_data)
        chart_lines = []
        
        for day, count in growth_data:
            # Simple bar chart using block characters
            bar_length = int((count / max_count) * 10) if max_count else 0
            bar = "⬛" * bar_length
            chart_lines.append(f"{day}: {bar} {count}")
        
        return "\n".join(chart_lines)
    
    async def handle_admin_message_options(self, query: CallbackQuery) -> None:
        """Show message sending options to admin"""
        if not self.isAdmin(query.from_user.id):
            return
        
        user_repo.set_user_step(user_id=query.from_user.id, step='admin_message_options')
        await query.edit_message_text(
            text=admin_user_message_prompt + admin_user_message_options,
            reply_markup=InlineKeyboardMarkup(admin_message_options_keyboard)
        )

    async def handle_admin_message_user(self, query: CallbackQuery) -> None:
        """Prompt admin to enter user ID/username"""
        if not self.isAdmin(query.from_user.id):
            return
        
        user_repo.set_user_step(user_id=query.from_user.id, step='admin_enter_user')
        await query.edit_message_text(
            text=admin_enter_user_id,
            reply_markup=InlineKeyboardMarkup(admin_message_cancel_keyboard)
        )

    async def handle_admin_recent_users(self, query: CallbackQuery) -> None:
        """Show recent users to admin"""
        if not self.isAdmin(query.from_user.id):
            return
        
        recent_users = user_repo.get_recent_users()
        message = admin_recent_users_header + "\n\n"
        
        for user in recent_users:
            message += admin_user_info.format(
                first_name=user['first_name'],
                last_name=user['last_name'] or '',
                username=user['username'] or 'ندارد',
                id=user['id'],
                join_date=user['join_datetime']
            ) + "\n"
        
        await query.edit_message_text(
            text=message,
            reply_markup=InlineKeyboardMarkup(admin_back_to_manage_keyboard)
        )

    async def handle_admin_message_all(self, query: CallbackQuery) -> None:
        """Prompt admin to enter message for all users"""
        if not self.isAdmin(query.from_user.id):
            return
        
        user_repo.set_user_step(user_id=query.from_user.id, step='admin_message_all')
        await query.edit_message_text(
            text=admin_message_prompt,
            reply_markup=InlineKeyboardMarkup(admin_message_cancel_keyboard)
        )

    async def handle_admin_reply_to_support(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle admin reply to support message"""
        if not self.isAdmin(update.message.from_user.id):
            return
        
        if update.message.reply_to_message and update.message.reply_to_message.forward_from:
            # This is a reply to a forwarded support message
            original_user = update.message.reply_to_message.forward_from
            try:
                await context.bot.send_message(
                    chat_id=original_user.id,
                    text=f"📨 پاسخ پشتیبانی:\n\n{update.message.text}"
                )
                await update.message.reply_text("✅ پاسخ شما برای کاربر ارسال شد.")
            except Exception as e:
                await update.message.reply_text(f"⚠️ ارسال پاسخ با خطا مواجه شد: {str(e)}")
        else:
            await update.message.reply_text("این پیام پاسخ به یک درخواست پشتیبانی نیست.")

    async def handle_admin_user_message_input(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle admin message input for specific user"""
        user_id = update.message.from_user.id
        step = user_repo.get_user_step(user_id)
        if not self.isAdmin(user_id):
            return
        
        if step == 'admin_ban_user':
            return await self.handle_ban_user(update, context)
        elif step == 'admin_unban_user':
            return await self.handle_unban_user(update, context)
        elif step == 'admin_user_info':
            return await self.handle_user_info(update, context)
        elif step == 'admin_enter_user':
            # Admin entered user ID/username
            user_input = update.message.text.strip()
            target_user = None
            
            if user_input.startswith('@'):
                # Username input
                target_user = user_repo.get_user_by_username(user_input[1:])
            elif user_input.isdigit():
                # ID input
                target_user = user_repo.get_user(int(user_input))
            
            if target_user:
                context.user_data['target_user'] = target_user
                user_repo.set_user_step(user_id=user_id, step='admin_message_text')
                await update.message.reply_text(
                    admin_message_prompt,
                    reply_markup=InlineKeyboardMarkup(admin_message_cancel_keyboard)
                )
            else:
                await update.message.reply_text(
                    admin_no_user_found,
                    reply_markup=InlineKeyboardMarkup(admin_message_cancel_keyboard))
        
        elif step == 'admin_message_text':
            # Admin entered message text
            if 'target_user' in context.user_data:
                try:
                    target = context.user_data['target_user']
                    await context.bot.send_message(
                        chat_id=target['id'],
                        text=f"📨 پیام از مدیریت:\n\n{update.message.text}"
                    )
                    await update.message.reply_text(
                        admin_message_sent,
                        reply_markup=InlineKeyboardMarkup(admin_back_to_manage_keyboard))
                except Exception as e:
                    await update.message.reply_text(f"⚠️ ارسال پیام با خطا مواجه شد: {str(e)}")
            user_repo.set_user_step(user_id=user_id, step=None)
        
        elif step == 'admin_message_all':
            # Admin entered message for all users
            users = user_repo.get_all_users()
            success = 0
            failed = 0
            
            for user in users:
                try:
                    await context.bot.send_message(
                        chat_id=user['id'],
                        text=f"📨 پیام همگانی از مدیریت:\n\n{update.message.text}"
                    )
                    success += 1
                except Exception as e:
                    failed += 1
            
            await update.message.reply_text(
                f"✅ پیام به {success} کاربر ارسال شد.\n⚠️ ارسال به {failed} کاربر با خطا مواجه شد.",
                reply_markup=InlineKeyboardMarkup(admin_back_to_manage_keyboard))
            user_repo.set_user_step(user_id=user_id, step=None)

    async def handle_price_callback(self, query: CallbackQuery) -> None:
        reply_markup = InlineKeyboardMarkup(cancel_back_keyboard)

        if query.data == "gold":
            await query.edit_message_text(text=pricing_please_wait_message, reply_markup=reply_markup)
            response_text = self.gold_service.get_full_report()

        elif query.data == "gold_image":
            await query.edit_message_text(text=pricing_please_wait_message, reply_markup=reply_markup)
            await self.save_gold_image(query.message.chat)

        elif query.data == "dollar":
            await query.edit_message_text(text=pricing_please_wait_message, reply_markup=reply_markup)
            response_text = self.dollar_service.get_full_report()

        elif query.data == "dollar_image":
            await query.edit_message_text(text=pricing_please_wait_message, reply_markup=reply_markup)
            await self.save_dollar_image(query.message.chat)


        elif query.data == "crypto":
            await query.edit_message_text(text=pricing_please_wait_message, reply_markup=reply_markup)
            response_text = self.crypto_service.get_full_report()

        elif query.data.split("_")[0] == "update":
            value = query.data.split("_")[1]
            if value == "gold":
                response_text = self.gold_service.get_full_report(force_update=True)
            elif value == "dollar":
                response_text = self.dollar_service.get_full_report(force_update=True)
            elif value == "crypto":
                response_text = self.crypto_service.get_full_report(force_update=True)

            await query.answer(updated_message)
        else:
            response_text = invalid_option_message

        reply_markup = InlineKeyboardMarkup(price_show_keyboard(query.data))

        if response_text:
            await query.edit_message_text(text=response_text, reply_markup=reply_markup)

    async def handle_home_callback(self, query: CallbackQuery) -> None:
        user_id = query.message.chat.id
        reply_markup = InlineKeyboardMarkup(admin_main_menu_keyboard if self.isAdmin(user_id) else main_menu_keyboard)

        await query.edit_message_text(text=startup_message, reply_markup=reply_markup)

    async def button_click(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Handle inline keyboard button clicks."""
        query = update.callback_query

        user_repo.log_activity(query.from_user.id, f"button:{query.data}")
        
        try:
            await query.message.chat.send_action("typing")
        except:
            pass

        logger.info(f"User {query.from_user.id} clicked button: {query.data}")

        query_data = query.data.lower()
        user_id = query.from_user.id

        if query_data in ['gold', 'dollar', 'crypto'] or 'update_' in query_data:
            user_repo.set_user_step(user_id=user_id, step='price')
            return await self.handle_price_callback(query)

        elif query_data == 'gold_image':
            user_repo.set_user_step(user_id=user_id, step='image')
            return await self.save_gold_image(query.message.chat)

        elif query_data == 'dollar_image':
            user_repo.set_user_step(user_id=user_id, step='image')
            return await self.save_dollar_image(query.message.chat)


        elif query_data == 'home':
            user_repo.set_user_step(user_id=user_id, step='home')
            return await self.handle_home_callback(query)

        elif query_data == 'news':
            reply_markup = InlineKeyboardMarkup(cancel_back_keyboard)
            await query.edit_message_text(text=pricing_please_wait_message, reply_markup=reply_markup)
            user_repo.set_user_step(user_id=user_id, step='news')
            return await self.news_service.show_news(query)

        elif query_data == 'fun':
            user_repo.set_user_step(user_id=user_id, step='fun_menu')
            return await self.fun_service.show_fun_menu(query)

        elif query_data == 'about':
            user_repo.set_user_step(user_id=user_id, step='about')
            return await self.show_about_menu(query)

        elif query_data == 'support':
            user_repo.set_user_step(user_id=user_id, step='support')
            return await query.edit_message_text(text=support_message, reply_markup=InlineKeyboardMarkup(back_keyboard))

        elif query_data == 'manage':
            user_id = query.message.chat.id
            if not self.isAdmin(user_id): return
            user_repo.set_user_step(user_id=user_id, step='manage')
            return await query.edit_message_text(text=manage_message, reply_markup=InlineKeyboardMarkup(manage_keyboard))

        elif query_data == 'calculator':
            user_repo.set_user_step(user_id=user_id, step='calculator')
            await query.edit_message_text(text=calculator_message, reply_markup=InlineKeyboardMarkup(calculator_keyboard))

        elif query_data == 'goldsyncbot':
            user_repo.set_user_step(user_id=user_id, step='goldsyncbot')  # treat like calculator
            await query.message.chat.send_message(text=calculator_message, reply_markup=InlineKeyboardMarkup(calculator_keyboard))

        elif query_data in ['dice', 'football', 'darts', 'basketball', 'bowling', 'slot_machine']:
            user_repo.set_user_step(user_id=user_id, step='fun_game')
            return await self.fun_service.handle_fun_game(query)

        elif query_data == "change_language":
            user_repo.set_user_step(user_id=user_id, step='language_menu')
            return await self.show_language_menu(query)
        
        elif query_data == "setting":
            user_repo.set_user_step(user_id=user_id, step='setting')
            await query.edit_message_text(text=setting_message, reply_markup=InlineKeyboardMarkup(setting_keyboard))

        elif query_data.startswith("lang_"):
            user_repo.set_user_step(user_id=user_id, step='language_selected')
            return await self.set_language(update, context)
            
        elif query_data == 'admin_refresh_stats':
            return await self.show_stats(query)

        elif query_data == 'admin_message_options':
            user_repo.set_user_step(user_id=user_id, step='admin_message_options')
            return await self.handle_admin_message_options(query)
            
        elif query_data == 'admin_message_user':
            user_repo.set_user_step(user_id=user_id, step='admin_enter_user')
            return await self.handle_admin_message_user(query)
            
        elif query_data == 'admin_message_all':
            user_repo.set_user_step(user_id=user_id, step='admin_message_all')
            return await self.handle_admin_message_all(query)
            
        elif query_data == 'admin_recent_users':
            return await self.handle_admin_recent_users(query)
        
        elif query_data == 'admin_user_management':
            return await self.handle_user_management(query)

        elif query_data == 'admin_ban_user':
            user_repo.set_user_step(user_id=query.from_user.id, step='admin_ban_user')
            await query.edit_message_text(ban_menu_message, reply_markup=InlineKeyboardMarkup(user_management_keyboard))
            
        elif query_data == 'admin_unban_user':
            user_repo.set_user_step(user_id=query.from_user.id, step='admin_unban_user')
            await query.edit_message_text(unban_menu_message, reply_markup=InlineKeyboardMarkup(user_management_keyboard))
            
        elif query_data == 'admin_stats':
            await query.edit_message_text(text=statistics_message, reply_markup=InlineKeyboardMarkup(stats_keyboard))
            
        elif query_data == 'admin_growth_chart':
            return await self.handle_growth_chart(query)
            
        elif query_data == 'admin_activity_stats':
            return await self.handle_activity_stats(query)
            
        elif query_data == 'admin_export_data':
            return await self.handle_export_data(query)
            
        elif query_data == 'admin_backup_menu':
            await query.edit_message_text(text=backup_message,reply_markup=InlineKeyboardMarkup(backup_keyboard))
            
        elif query_data == 'admin_settings':
            await query.edit_message_text(
                text=settings_menu_message.format(
                    rate_limit="10",
                    bot_status="فعال",
                    enabled_features="همه"
                ),
                reply_markup=InlineKeyboardMarkup(settings_keyboard)
            )

        else:
            logger.warning(f"Failed to handle callback query data {query_data}: No handler found")

    async def save_gold_image(self, chat) -> None:
        import arabic_reshaper
        from bidi.algorithm import get_display
        from PIL import Image, ImageDraw, ImageFont
        from pathlib import Path
        import io

        response_text = self.gold_service.get_full_report()
        reshaped_lines = [
            get_display(arabic_reshaper.reshape(line))
            for line in response_text.strip().split("\n")
        ]
        font_path = Path("assert/fonts/Vazirmatn-Regular.ttf")
        title_font = ImageFont.truetype(str(font_path), 32)
        text_font = ImageFont.truetype(str(font_path), 24)

        line_spacing = 10
        top_padding = 80
        side_padding = 60
        bottom_padding = 40
        line_heights = [text_font.getbbox(line)[3] - text_font.getbbox(line)[1] for line in reshaped_lines]
        image_height = top_padding + sum(line_heights) + line_spacing * len(line_heights) + bottom_padding
        image_width = 800

        img = Image.new('RGB', (image_width, image_height), color='#f9f9f9')
        draw = ImageDraw.Draw(img)

        title_text = get_display(arabic_reshaper.reshape("📈 گزارش قیمت طلا"))
        title_width = draw.textbbox((0, 0), title_text, font=title_font)[2]
        draw.text(((image_width - title_width) // 2, 20), title_text, font=title_font, fill='#222222')

        y = top_padding
        for line, h in zip(reshaped_lines, line_heights):
            text_width = draw.textbbox((0, 0), line, font=text_font)[2]
            draw.text((image_width - side_padding - text_width, y), line, font=text_font, fill='#333333')
            y += h + line_spacing

        image_stream = io.BytesIO()
        img.save(image_stream, format='PNG')
        image_stream.seek(0)
        await chat.send_photo(photo=image_stream, caption="📈 گزارش قیمت طلا به‌روزرسانی شده")
        image_stream.close()

    async def save_dollar_image(self, chat) -> None:
        import arabic_reshaper
        from bidi.algorithm import get_display
        from PIL import Image, ImageDraw, ImageFont
        from pathlib import Path
        import io

        response_text = self.dollar_service.get_full_report()
        reshaped_lines = [
            get_display(arabic_reshaper.reshape(line))
            for line in response_text.strip().split("\n")
        ]

        font_path = Path("assert/fonts/Vazirmatn-Regular.ttf")
        title_font = ImageFont.truetype(str(font_path), 32)
        text_font = ImageFont.truetype(str(font_path), 24)

        line_spacing = 10
        top_padding = 80
        side_padding = 60
        bottom_padding = 40
        line_heights = [text_font.getbbox(line)[3] - text_font.getbbox(line)[1] for line in reshaped_lines]
        image_height = top_padding + sum(line_heights) + line_spacing * len(line_heights) + bottom_padding
        image_width = 800

        img = Image.new('RGB', (image_width, image_height), color='#f9f9f9')
        draw = ImageDraw.Draw(img)

        title_text = get_display(arabic_reshaper.reshape("📈 گزارش نرخ ارز"))
        title_width = draw.textbbox((0, 0), title_text, font=title_font)[2]
        draw.text(((image_width - title_width) // 2, 20), title_text, font=title_font, fill='#222222')

        y = top_padding
        for line, h in zip(reshaped_lines, line_heights):
            text_width = draw.textbbox((0, 0), line, font=text_font)[2]
            draw.text((image_width - side_padding - text_width, y), line, font=text_font, fill='#333333')
            y += h + line_spacing

        image_stream = io.BytesIO()
        img.save(image_stream, format='PNG')
        image_stream.seek(0)
        await chat.send_photo(photo=image_stream, caption="📈 گزارش نرخ ارز به‌روزرسانی شده")
        image_stream.close()

    async def send_startup_message(self, application: Application) -> None:
        """Send startup notification to admins."""
        for admin_id in self.bot_admins:
            try:
                await application.bot.send_message(
                    chat_id=admin_id, 
                    text=deploy_success_message,
                    reply_markup=InlineKeyboardMarkup(restart_keyboard)
                )
                logger.info(f"Startup message sent to admin {admin_id}")
            except Exception as e:
                logger.error(f"Failed to send startup message to admin {admin_id}: {e}")

    async def show_about_menu(self, query: CallbackQuery) -> None:
        await query.edit_message_text(text=about_message, reply_markup=InlineKeyboardMarkup(about_keyboard))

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
            self.app.run_polling()
