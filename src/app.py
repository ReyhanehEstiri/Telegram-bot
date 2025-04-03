import os

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

from src.configs.config import CONFIG
from src.messages.dev_messages import *
from src.messages.global_messages import *

load_dotenv()

bot_api_key = os.getenv('BOT_API_KEY')
bot_admins = CONFIG['bot_admins']


def set_bot_handlers(app: ApplicationBuilder) -> None:
    app.add_handler(CommandHandler("hello", hello))
    app.add_handler(CommandHandler("start", start))

async def hello(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(f'Hello {update.effective_user.first_name}')


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(startup_message)


async def send_startup_message(app: ApplicationBuilder) -> None:
    for admin_id in bot_admins:
        await app.bot.send_message(chat_id=admin_id, text=deploy_success_message)


app = ApplicationBuilder().token(bot_api_key).build()

set_bot_handlers(app)

async def main():
    await send_startup_message(app)
    app.run_polling()

import asyncio
asyncio.run(main())