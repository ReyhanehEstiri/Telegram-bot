from .global_messages import bot_tag

deploy_success_message = f"""
⭐️ ربات با موفقیت به روزرسانی شد!
❗️ این پیام فقط برای ادمین های ربات قابل مشاهده است.

{bot_tag}
"""

new_support_message = f"""
یک پیام جدید در پشتیبانی ربات دریافت کردید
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
"""

language_line = "▫️ {language}: `{count:,}` ({percentage:.1f}%)"

# Add these messages
admin_user_message_prompt = """
✉️ ارسال پیام به کاربر

لطفاً یکی از روش‌های زیر را انتخاب کنید:
"""

admin_user_message_options = """
1. ارسال به کاربر خاص (با آیدی یا یوزرنیم)
2. ارسال به همه کاربران
"""

admin_enter_user_id = """
لطفاً آیدی عددی یا یوزرنیم کاربر را وارد کنید:
(مثال: 123456789 یا @username)
"""

admin_message_prompt = """
لطفاً متن پیام خود را وارد کنید:
"""

admin_message_sent = """
✅ پیام با موفقیت ارسال شد.
"""

admin_recent_users_header = """
🆕 ۵ کاربر اخیر:
"""

admin_user_info = """
▫️ نام: {first_name} {last_name}
▫️ یوزرنیم: @{username}
▫️ آیدی: {id}
▫️ تاریخ عضویت: {join_date}
"""

admin_no_user_found = """
⚠️ کاربری با این مشخصات یافت نشد.
"""