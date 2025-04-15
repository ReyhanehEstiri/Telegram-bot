from telegram import InlineKeyboardButton

admin_main_menu_keyboard = [
            [InlineKeyboardButton("💰 قیمت طلا", callback_data="gold")],
            [InlineKeyboardButton("💵 قیمت دلار", callback_data="dollar")],
            [InlineKeyboardButton("💹 قیمت رمزارز", callback_data="crypto")],
            [InlineKeyboardButton("🧮 محاسبه", callback_data="calculator"), InlineKeyboardButton("🗞 اخبار اقتصادی", callback_data="news")],
            [InlineKeyboardButton("📮 پشتیبانی", callback_data="support")],
            [InlineKeyboardButton("🎲 سرگرمی", callback_data="fun"), InlineKeyboardButton("✔️ درباره ما", callback_data="about")],
            [InlineKeyboardButton("پنل مدیریت", callback_data="manage")],
        ]

main_menu_keyboard = [
            [InlineKeyboardButton("💰 قیمت طلا", callback_data="gold")],
            [InlineKeyboardButton("💵 قیمت دلار", callback_data="dollar")],
            [InlineKeyboardButton("💹 قیمت رمزارز", callback_data="crypto")],
            [InlineKeyboardButton("🧮 محاسبه", callback_data="calculator"), InlineKeyboardButton("🗞 اخبار اقتصادی", callback_data="news")],
            [InlineKeyboardButton("📮 پشتیبانی", callback_data="support")],
            [InlineKeyboardButton("🎲 سرگرمی", callback_data="fun"), InlineKeyboardButton("تنظیمات", callback_data="setting")],
            [InlineKeyboardButton("✔️ درباره ما", callback_data="about")]
        ]

price_show_keyboard = lambda query_data: [
            [
            InlineKeyboardButton("بازگشت", callback_data="home"),
            InlineKeyboardButton("به‌روزرسانی", callback_data=f"update_{query_data}")
            ],
            [
            InlineKeyboardButton("تبدیل به تصویر", callback_data=f"{query_data}_image")
            ],
    ]

cancel_back_keyboard = [
            [InlineKeyboardButton("لغو و بازگشت", callback_data="home")],
        ]

back_to_calculator_keyboard = [
            [InlineKeyboardButton("بازگشت", callback_data="calculator")],
        ]

back_to_calculator_new_message_keyboard = [
            [InlineKeyboardButton("ربات گلدسینک", url="t.me/goldsync_bot?start=price_inline")],
        ]

back_keyboard = [
            [InlineKeyboardButton("بازگشت", callback_data="home")],
        ]

setting_keyboard = [
            [InlineKeyboardButton("بازگشت", callback_data="home")],
        ]

manage_keyboard = [
            [InlineKeyboardButton("بازگشت", callback_data="home")],
        ]

calculator_keyboard = [
                [InlineKeyboardButton("دلار به تومان", switch_inline_query_current_chat="ToToman ")],
                [InlineKeyboardButton("تومان به ارزهای دیگر", switch_inline_query_current_chat="FromToman ")],
                [InlineKeyboardButton("بازگشت", callback_data="home")],
            ]

restart_keyboard = [
            [InlineKeyboardButton("شروع مجدد", callback_data="home")],
        ]

about_keyboard = [
            [InlineKeyboardButton("رفتن به GitHub", url="https://github.com/ReyhanehEstiri/Telegram-bot")],
            [InlineKeyboardButton("بازگشت", callback_data="home")],
        ]

