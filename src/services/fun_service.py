from telegram import InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery

class FunService:
    async def show_fun_menu(self, query: CallbackQuery):
        keyboard = [
            [InlineKeyboardButton("🎲 تاس", callback_data="dice")],
            [InlineKeyboardButton("⚽️ فوتبال", callback_data="football")],
            [InlineKeyboardButton("🎯 دارت", callback_data="darts")],
            [InlineKeyboardButton("🏀 بسکتبال", callback_data="basketball")],
            [InlineKeyboardButton("🎰 ماشین اسلات", callback_data="slot_machine")],
            [InlineKeyboardButton("بازگشت", callback_data="home")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text("یکی از بازی‌ها رو انتخاب کن:", reply_markup=reply_markup)

    async def handle_fun_game(self, query: CallbackQuery):
        await query.message.delete()

        emoji_map = {
            "dice": "🎲",
            "football": "⚽",
            "darts": "🎯",
            "basketball": "🏀",
            "slot_machine": "🎰",
        }

        emoji = emoji_map.get(query.data)

        if emoji:
            await query.message.chat.send_dice(emoji=emoji)
        else:
            await query.message.chat.send_message("Error")

