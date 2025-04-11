from telegram import InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
import time
from src.messages.global_messages import *

class FunService:
    async def show_fun_menu(self, query: CallbackQuery):
        keyboard = [
            [InlineKeyboardButton("🎲 تاس", callback_data="dice")],
            [InlineKeyboardButton("⚽️ فوتبال", callback_data="football")],
            [InlineKeyboardButton("🎯 دارت", callback_data="darts")],
            [InlineKeyboardButton("🏀 بسکتبال", callback_data="basketball")],
            [InlineKeyboardButton("🎳 بولینگ", callback_data="bowling")],
            [InlineKeyboardButton("🎰 ماشین اسلات", callback_data="slot_machine")],
            [InlineKeyboardButton("بازگشت", callback_data="home")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        try:
            await query.edit_message_text(select_game_message, reply_markup=reply_markup)
        except:
            await query.message.chat.send_message(select_game_message, reply_markup=reply_markup)


    async def handle_fun_game(self, query: CallbackQuery):
        # try:
        #     await query.message.delete()
        # except:
        #     pass

        emoji_map = {
            "dice": "🎲",
            "football": "⚽",
            "darts": "🎯",
            "basketball": "🏀",
            "bowling": "🎳",
            "slot_machine": "🎰",
        }

        emoji = emoji_map.get(query.data)

        if emoji:
            keyboard = [
                [InlineKeyboardButton("لطفا کمی صبر کنید", callback_data="none")],
                [InlineKeyboardButton("بازگشت", callback_data="fun")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)

            dice_res = await query.message.chat.send_dice(emoji=emoji, reply_markup=reply_markup)

            time.sleep(1.5)

            keyboard = [
                [InlineKeyboardButton(f"امتیاز شما: {dice_res.dice.value}", callback_data="none")],
                [InlineKeyboardButton("بازگشت", callback_data="fun"), InlineKeyboardButton(f"تلاش مجدد", callback_data=query.data)],
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)

            await dice_res.edit_reply_markup(reply_markup=reply_markup)
        else:
            await query.message.chat.send_message("Error")

