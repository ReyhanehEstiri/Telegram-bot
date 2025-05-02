from telegram import InlineKeyboardButton

main_menu_keyboard = [
            [InlineKeyboardButton("💰 قیمت طلا", callback_data="gold")],
            [InlineKeyboardButton("💵 قیمت دلار", callback_data="dollar")],
            [InlineKeyboardButton("💹 قیمت رمزارز", callback_data="crypto")],
            [InlineKeyboardButton("🧮 محاسبه", callback_data="calculator"), InlineKeyboardButton("🗞 اخبار اقتصادی", callback_data="news")],
            [InlineKeyboardButton("📮 پشتیبانی", callback_data="support")],
            [InlineKeyboardButton("🎲 سرگرمی", callback_data="fun"), InlineKeyboardButton("تنظیمات", callback_data="setting")],
            [InlineKeyboardButton("✔️ درباره ما", callback_data="about")]
        ]
          
admin_main_menu_keyboard = main_menu_keyboard + [[InlineKeyboardButton("پنل مدیریت", callback_data="manage")]]

price_show_keyboard = lambda query_data: [
            [
            InlineKeyboardButton("بازگشت", callback_data="home"),
            InlineKeyboardButton("به‌روزرسانی", callback_data=f"update_{query_data}"),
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

# Add these keyboards
admin_message_options_keyboard = [
    [InlineKeyboardButton("ارسال به کاربر خاص", callback_data="admin_message_user")],
    [InlineKeyboardButton("ارسال به همه کاربران", callback_data="admin_message_all")],
    [InlineKeyboardButton("بازگشت", callback_data="manage")],
]

admin_message_cancel_keyboard = [
    [InlineKeyboardButton("لغو", callback_data="manage")],
]

admin_back_to_manage_keyboard = [
    [InlineKeyboardButton("بازگشت به مدیریت", callback_data="manage")],
]

# Add these keyboards
user_management_keyboard = [
    [InlineKeyboardButton("مسدود کردن کاربر", callback_data="admin_ban_user")],
    [InlineKeyboardButton("آزاد کردن کاربر", callback_data="admin_unban_user")],
    [InlineKeyboardButton("جستجوی کاربر", callback_data="admin_search_users")],
    [InlineKeyboardButton("بازگشت", callback_data="manage")],
]

stats_keyboard = [
    [InlineKeyboardButton("نمودار رشد کاربران", callback_data="admin_growth_chart")],
    [InlineKeyboardButton("آمار فعالیت", callback_data="admin_activity_stats")],
    # [InlineKeyboardButton("ساعات اوج استفاده", callback_data="admin_peak_hours")],
    [InlineKeyboardButton("خروجی Excel", callback_data="admin_export_data")],
    [InlineKeyboardButton("بازگشت", callback_data="manage")],
]

backup_keyboard = [
    [InlineKeyboardButton("پشتیبان‌گیری", callback_data="admin_backup")],
    [InlineKeyboardButton("بازیابی", callback_data="admin_restore")],
    [InlineKeyboardButton("بازگشت", callback_data="manage")],
]

settings_keyboard = [
    [InlineKeyboardButton("محدودیت درخواست", callback_data="admin_set_rate_limit")],
    [InlineKeyboardButton("مدیریت قابلیت‌ها", callback_data="admin_manage_features")],
    [InlineKeyboardButton("بازگشت", callback_data="manage")],
]

setting_keyboard = [
    [InlineKeyboardButton("🌐 تغییر زبان", callback_data="change_language")],
    [InlineKeyboardButton("بازگشت", callback_data="home")],
]

language_keyboard = [
    [InlineKeyboardButton("🇮🇷 فارسی", callback_data="lang_fa")],
    [InlineKeyboardButton("🇺🇸 English", callback_data="lang_en")],
    [InlineKeyboardButton("بازگشت", callback_data="setting")],
]

main_menu_keyboard_en = [
    [InlineKeyboardButton("💰 Gold Price", callback_data="gold")],
    [InlineKeyboardButton("💵 Dollar Rate", callback_data="dollar")],
    [InlineKeyboardButton("💹 Cryptocurrency", callback_data="crypto")],
    [InlineKeyboardButton("🧮 Calculator", callback_data="calculator"), InlineKeyboardButton("🗞 Economic News", callback_data="news")],
    [InlineKeyboardButton("📮 Support", callback_data="support")],
    [InlineKeyboardButton("🎲 Fun", callback_data="fun"), InlineKeyboardButton("Settings", callback_data="setting")],
    [InlineKeyboardButton("✔️ About Us", callback_data="about")]
]

admin_main_menu_keyboard_en = main_menu_keyboard_en + [[InlineKeyboardButton("Admin Panel", callback_data="manage")]]


manage_keyboard = [
    [InlineKeyboardButton("آمار", callback_data="admin_stats")],
    [InlineKeyboardButton("پیام به کاربر", callback_data="admin_message_options")],
    [InlineKeyboardButton("مدیریت کاربران", callback_data="admin_user_management")],
    [InlineKeyboardButton("تنظیمات", callback_data="admin_settings")],
    [InlineKeyboardButton("پشتیبان‌گیری", callback_data="admin_backup_menu")],
    [InlineKeyboardButton("بازگشت", callback_data="home")],
]