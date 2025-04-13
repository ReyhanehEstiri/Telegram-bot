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

gold_price_report =lambda cache, last_update: f"""
💰 قیمت لحظه‌ای طلا

🔹 قیمت طلا در بازار جهانی:
🔸 قیمت هر اونس طلا: ${cache['GOLD_OUNCE']:,}

🔹 قیمت طلا در ایران:
🔸 قیمت هر گرم طلای 18 عیار: {cache['GOLD_18K']:,} تومان
🔸 قیمت هر گرم طلای 24 عیار: {cache['GOLD_24K']:,} تومان
🔸 قیمت سکه تمام امامی: {cache['COIN_FULL_EMAMI']:,} تومان
🔸 قیمت سکه تمام بهار آزادی: {cache['COIN_FULL_BAHAR']:,} تومان
🔸 قیمت نیم‌سکه: {cache['COIN_HALF']:,} تومان
🔸 قیمت ربع‌سکه: {cache['COIN_QUARTER']:,} تومان
🔸 قیمت سکه گرمی: {cache['COIN_GRAM']:,} تومان

🔄 آخرین بروزرسانی:
📅 {jdatetime.datetime.fromgregorian(datetime=last_update.astimezone(ZoneInfo("Asia/Tehran"))).strftime('%Y-%m-%d')}
🕔 {last_update.astimezone(ZoneInfo("Asia/Tehran")).strftime('%H:%M:%S')}

📊 توصیه: قبل از هر خرید و فروش، از تغییرات لحظه‌ای قیمت‌ها مطمئن شوید

{bot_tag}
"""

dollar_price_report = lambda cache, last_update: f"""
💵 قیمت لحظه‌ای ارز

🔹 قیمت دلار در بازار ایران:
🔸 قیمت دلار (بازار آزاد): {cache['USD_FREE']:,} تومان

🔹 قیمت سایر ارزها:
🔸 قیمت یورو: {cache['EUR']:,} تومان
🔸 قیمت پوند انگلیس: {cache['GBP']:,} تومان
🔸 قیمت درهم امارات: {cache['AED']:,} تومان
🔸 قیمت لیر ترکیه: {cache['TRY']:,} تومان

🔄 آخرین بروزرسانی:
📅 {jdatetime.datetime.fromgregorian(datetime=last_update.astimezone(ZoneInfo("Asia/Tehran"))).strftime('%Y-%m-%d')}
🕔 {last_update.astimezone(ZoneInfo("Asia/Tehran")).strftime('%H:%M:%S')}

📊 توصیه: پیش از هر خرید و فروش، از قیمت‌های لحظه‌ای مطمئن شوید

{bot_tag}
"""

crypto_price_report = lambda cache, last_update: f"""
💹 قیمت لحظه‌ای رمز ارزها

🔹 قیمت بیت‌کوین (BTC):
🔸 قیمت بیت‌کوین: {cache['BTC']:,} دلار

🔹 قیمت اتریوم (ETH):
🔸 قیمت اتریوم: {cache['ETH']:,} دلار

🔹 قیمت سایر رمز ارزها:
🔸 قیمت لایت‌کوین (LTC): {cache['LTC']:,} دلار
🔸 قیمت دوج‌کوین (DOGE): {cache['DOGE']:,} دلار

🔄 آخرین بروزرسانی:
📅 {jdatetime.datetime.fromgregorian(datetime=last_update.astimezone(ZoneInfo("Asia/Tehran"))).strftime('%Y-%m-%d')}
🕔 {last_update.astimezone(ZoneInfo("Asia/Tehran")).strftime('%H:%M:%S')}

📊 توصیه: پیش از هر خرید و فروش، از قیمت‌های لحظه‌ای مطمئن شوید

{bot_tag}
"""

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