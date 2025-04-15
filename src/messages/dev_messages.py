from .global_messages import bot_tag

deploy_success_message = f"""
⭐️ ربات با موفقیت به روزرسانی شد!
❗️ این پیام فقط برای ادمین های ربات قابل مشاهده است.

{bot_tag}
"""

new_support_message = f"""
یک پیام جدید در پشتیبانی ربات دریافت کردید

{bot_tag}
"""

manage_message = f"""
به پنل ادمین خوش آمدید.
این بخش فقط برای ادمین های ربات قابل دسترسی است.

لطفا از دکمه های زیر برای دسترسی به اطلاعات مورد نظر استفاده کنید.

{bot_tag}
"""

stats_message = """
📊 *آمار کاربران ربات*

👥 کل کاربران: `{total_users:,}`
🆕 کاربران جدید (۷ روز): `{new_users:,}`
📈 کاربران فعال (۷ روز): `{active_users:,}`

🌍 *توزیع زبان‌ها:*
{language_distribution}

📅 *رشد کاربران در ۳۰ روز اخیر:*
{growth_chart}

""" + bot_tag

language_line = "▫️ {language}: `{count:,}` ({percentage:.1f}%)"

# Add these messages
admin_user_message_prompt = f"""
✉️ ارسال پیام به کاربر

لطفاً یکی از روش‌های زیر را انتخاب کنید:

{bot_tag}
"""

admin_user_message_options = f"""
1. ارسال به کاربر خاص (با آیدی یا یوزرنیم)
2. ارسال به همه کاربران

{bot_tag}
"""

admin_enter_user_id = f"""
لطفاً آیدی عددی یا یوزرنیم کاربر را وارد کنید:
(مثال: 123456789 یا @username)

{bot_tag}
"""

admin_message_prompt = f"""
لطفاً متن پیام خود را وارد کنید:

{bot_tag}
"""

admin_message_sent = """
✅ پیام با موفقیت ارسال شد.

""" + bot_tag

admin_recent_users_header = """
🆕 ۵ کاربر اخیر:

""" + bot_tag

admin_user_info = """
▫️ نام: {first_name} {last_name}
▫️ یوزرنیم: @{username}
▫️ آیدی: {id}
▫️ تاریخ عضویت: {join_date}

""" + bot_tag

admin_no_user_found = """
⚠️ کاربری با این مشخصات یافت نشد.

""" + bot_tag

# Add these messages
ban_success_message = "✅ کاربر با موفقیت مسدود شد."
unban_success_message = "✅ کاربر با موفقیت آزاد شد."
user_not_found_message = "⚠️ کاربر یافت نشد."
user_info_message = """
👤 اطلاعات کاربر:

🆔 آیدی: {id}
👤 نام: {first_name} {last_name}
📛 یوزرنیم: @{username}
🌐 زبان: {language_code}
📅 تاریخ عضویت: {join_date}
🚦 وضعیت: {status}

""" + bot_tag

ban_menu_message = """
🔒 مدیریت کاربران:
مسدود کردن: 

لطفاً آیدی یا یوزرنیم کاربر را وارد کنید:

""" + bot_tag

unban_menu_message = """
🔒 مدیریت کاربران:
آزاد کردن:

لطفاً آیدی یا یوزرنیم کاربر را وارد کنید:

""" + bot_tag

manage_users_menu_message = """
🔒 مدیریت کاربران:

""" + bot_tag

search_results_message = """
🔍 نتایج جستجو:

{results}

""" + bot_tag

usage_stats_message = """
📊 آمار استفاده:

📅 فعالیت ۷ روز اخیر:
{activity_stats}

🕒 ساعات اوج استفاده:
{peak_hours}

""" + bot_tag

backup_success_message = "✅ پشتیبان‌گیری با موفقیت انجام شد."
restore_success_message = "✅ بازیابی با موفقیت انجام شد."
settings_menu_message = """
⚙️ تنظیمات ربات:

1. محدودیت درخواست: {rate_limit}/دقیقه
2. وضعیت ربات: {bot_status}
3. قابلیت‌های فعال: {enabled_features}

""" + bot_tag

feature_toggle_message = """
🛠 مدیریت قابلیت‌ها:

{features_list}

""" + bot_tag

statistics_message = f"""
📊 بخش آمار و گزارشات

{bot_tag}
"""

backup_message = f"""
🔧 بخش پشتیبان‌گیری و بازیابی

{bot_tag}
"""