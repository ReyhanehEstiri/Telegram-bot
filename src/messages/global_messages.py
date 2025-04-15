from datetime import datetime
from zoneinfo import ZoneInfo
import jdatetime

bot_tag = """⚜️ گلدسینک: به‌روزترین مرجع قیمت طلا و ارز
🔺 @GoldSync_Bot"""

startup_message = f"""
🪙 به Gold Sync خوش آمدید 🪙  

📈 در این سامانه می‌توانید به‌صورت لحظه‌ای از نرخ طلا و ارز مطلع شوید.  
🎮 همچنین امکان استفاده از برخی ابزارهای سرگرمی نیز برای شما فراهم شده است.

  
👇 لطفاً از منوی زیر یکی از گزینه‌ها را انتخاب نمایید.

{bot_tag}
"""

pricing_please_wait_message = f"""
لطفا صبر کنید.
درحال گرفتن اطلاعات ...

{bot_tag}
"""

invalid_option_message=f"""
گزینه انتخابی صحیح نیست

{bot_tag}
"""

about_message = f"""
🤖 کد منبع این بات در گیت‌هاب در دسترس عموم قرار دارد.

✨ در صورتی که این ابزار برای شما مفید بوده است، خوشحال می‌شویم با دادن ⭐ به پروژه، از ادامه مسیر توسعه آن حمایت فرمایید.

🙏 با سپاس از همراهی شما 💙

{bot_tag}
"""

select_game_message = f"""
یکی از بازی‌ها رو انتخاب کن:

{bot_tag}
"""

updated_message = "به‌روزرسانی شد!"

calculator_message = f"""
برروی گزینه مورد نظر کلیک کنید و سپس بدون تغییر در عبارت تایپ شده فقط عدد مد نظر خود را وارد کنید.

{bot_tag}
"""

support_message = f"""
لطفا مشکل، پیشنهاد، انتقاد و ... را در یک پیام نوشته و برای ربات ارسال کنید تا به ادمین مربوطه اطلاع داده شود.

{bot_tag}
"""

get_data_failed_message = f"""
❗️ متاسفانه دریافت اطلاعات با خطا مواجه شد لطفا کمی بعد مجددا تلاش کنید و در صورت وجود مشکل با پشتیبانی در ارتباط باشید.

{bot_tag}
"""

def gold_price_report(cache, last_update, trends=None, bot_tag=""):
    def emoji_for_trend(dt: str):
        if dt == "high":
            return "📈"
        elif dt == "low":
            return "📉"
        return "🟰"

    return f"""
💰 قیمت لحظه‌ای طلا

🔹 قیمت طلا در بازار جهانی:
🔸 قیمت هر اونس طلا: ${cache['GOLD_OUNCE']:,} {emoji_for_trend(trends.get('GOLD_OUNCE')) if trends else ''}

🔹 قیمت طلا در ایران:
🔸 قیمت هر گرم طلای 18 عیار: {cache['GOLD_18K']:,} تومان {emoji_for_trend(trends.get('GOLD_18K')) if trends else ''}
🔸 قیمت هر گرم طلای 24 عیار: {cache['GOLD_24K']:,} تومان {emoji_for_trend(trends.get('GOLD_24K')) if trends else ''}
🔸 قیمت سکه تمام امامی: {cache['COIN_FULL_EMAMI']:,} تومان {emoji_for_trend(trends.get('COIN_FULL_EMAMI')) if trends else ''}
🔸 قیمت سکه تمام بهار آزادی: {cache['COIN_FULL_BAHAR']:,} تومان {emoji_for_trend(trends.get('COIN_FULL_BAHAR')) if trends else ''}
🔸 قیمت نیم‌سکه: {cache['COIN_HALF']:,} تومان {emoji_for_trend(trends.get('COIN_HALF')) if trends else ''}
🔸 قیمت ربع‌سکه: {cache['COIN_QUARTER']:,} تومان {emoji_for_trend(trends.get('COIN_QUARTER')) if trends else ''}
🔸 قیمت سکه گرمی: {cache['COIN_GRAM']:,} تومان {emoji_for_trend(trends.get('COIN_GRAM')) if trends else ''}

🔄 آخرین بروزرسانی:
📅 {jdatetime.datetime.fromgregorian(datetime=last_update.astimezone(ZoneInfo("Asia/Tehran"))).strftime('%Y-%m-%d')}
🕔 {last_update.astimezone(ZoneInfo("Asia/Tehran")).strftime('%H:%M:%S')}

📊 توصیه: قبل از هر خرید و فروش، از تغییرات لحظه‌ای قیمت‌ها مطمئن شوید

{bot_tag}
""".strip()


def dollar_price_report(cache, last_update, trends=None, bot_tag=""):
    def emoji_for_trend(dt: str):
        if dt == "high":
            return "📈"
        elif dt == "low":
            return "📉"
        return "🟰"

    return f"""
💱 نرخ لحظه‌ای ارزهای رایج

🔸 دلار (بازار آزاد): {cache['USD_FREE']:,} تومان {emoji_for_trend(trends.get('USD_FREE')) if trends else ''}
🔸 یورو: {cache['EUR']:,} تومان {emoji_for_trend(trends.get('EUR')) if trends else ''}
🔸 پوند انگلیس: {cache['GBP']:,} تومان {emoji_for_trend(trends.get('GBP')) if trends else ''}
🔸 درهم امارات: {cache['AED']:,} تومان {emoji_for_trend(trends.get('AED')) if trends else ''}
🔸 لیر ترکیه: {cache['TRY']:,} تومان {emoji_for_trend(trends.get('TRY')) if trends else ''}

🔄 آخرین بروزرسانی:
📅 {jdatetime.datetime.fromgregorian(datetime=last_update.astimezone(ZoneInfo("Asia/Tehran"))).strftime('%Y-%m-%d')}
🕔 {last_update.astimezone(ZoneInfo("Asia/Tehran")).strftime('%H:%M:%S')}

📊 برای اطلاع از دقیق‌ترین نرخ‌ها، بروزرسانی لحظه‌ای را بررسی کنید.

{bot_tag}
""".strip()


def crypto_price_report(cache, last_update, trends=None, bot_tag=""):
    def emoji_for_trend(dt: str):
        if dt == "high":
            return "📈"
        elif dt == "low":
            return "📉"
        return "🟰"

    return f"""
🪙 قیمت لحظه‌ای رمز‌ارزها

🔸 بیت‌کوین (BTC): ${cache['BTC']:,} {emoji_for_trend(trends.get('BTC')) if trends else ''}
🔸 اتریوم (ETH): ${cache['ETH']:,} {emoji_for_trend(trends.get('ETH')) if trends else ''}
🔸 لایت‌کوین (LTC): ${cache['LTC']:,} {emoji_for_trend(trends.get('LTC')) if trends else ''}
🔸 دوج‌کوین (DOGE): ${cache['DOGE']:,} {emoji_for_trend(trends.get('DOGE')) if trends else ''}

🔄 آخرین بروزرسانی:
📅 {jdatetime.datetime.fromgregorian(datetime=last_update.astimezone(ZoneInfo("Asia/Tehran"))).strftime('%Y-%m-%d')}
🕔 {last_update.astimezone(ZoneInfo("Asia/Tehran")).strftime('%H:%M:%S')}

📊 توجه: قیمت رمز‌ارزها نوسان زیادی دارند. تحلیل دقیق انجام دهید.

{bot_tag}
""".strip()


support_sent_message = f"""
پیام شما برای پشتیبانی ربات ارسال شد.
از مشارکت شما ممنونیم!

{bot_tag}
"""

undefined_message = f"""
متاسفانه منظور از این پیام رو متوجه نشدم.
لطفا از کلید های تعریف شده ربات استفاده کنید.

{bot_tag}
"""

no_news_found_message = "هیچ خبری یافت نشد."

setting_message = f"""
در دست توسعه...

{bot_tag}
"""