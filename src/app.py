import os

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

load_dotenv()

bot_api_key = os.getenv('BOT_API_KEY')
bot_admins = [116969885, 194623746]


async def hello(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(f'Hello {update.effective_user.first_name}')


async def send_startup_message(app: ApplicationBuilder) -> None:
    for admin_id in bot_admins:
        await app.bot.send_message(chat_id=admin_id, text="The bot has started successfully!")


app = ApplicationBuilder().token(bot_api_key).build()

app.add_handler(CommandHandler("hello", hello))

send_startup_message(app)

app.run_polling()
