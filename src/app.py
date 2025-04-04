import os

from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler

from src.configs.config import CONFIG
from src.messages.dev_messages import *
from src.messages.global_messages import *

load_dotenv()

bot_api_key = os.getenv('BOT_API_KEY')
bot_admins = CONFIG['bot_admins']


def set_bot_handlers(app: ApplicationBuilder) -> None:
    app.add_handler(CommandHandler("hello", hello))
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_click))

async def hello(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(f'Hello {update.effective_user.first_name}')


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [InlineKeyboardButton("💰 قیمت لحظه ای طلا", callback_data='gold')],
        [InlineKeyboardButton("💵 قیمت دلار", callback_data='dollar')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(startup_message, reply_markup=reply_markup)


async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    if query.data == "gold":
        service = GoldService()
        await query.edit_message_text(text=service.get_Gprice())
    elif query.data == "dollar":
        await query.edit_message_text(text="💵 قیمت دلار: ")


async def send_startup_message(app: ApplicationBuilder) -> None:
    try:
        for admin_id in bot_admins:
            await app.bot.send_message(chat_id=admin_id, text=deploy_success_message)
    except:
        pass


class GoldService:
    def get_Gprice(self):
        global_gold_price = "3,124.57"
        gram18_price = "82,382,000"
        full_sekke = "94,915,000"
        half_sekke = "64,900,000"
        quarter_sekke = "34,900,000"
        grammy_sekke = "15,480,000"

        message = gold_message.format(
            global_gold_price=global_gold_price,
            gram18_price=gram18_price,
            full_sekke=full_sekke,
            half_sekke=half_sekke,
            quarter_sekke=quarter_sekke,
            grammy_sekke=grammy_sekke
        )

        return message




app = ApplicationBuilder().token(bot_api_key).build()

set_bot_handlers(app)
send_startup_message(app)

app.run_polling()