import re
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
from telegram.constants import ParseMode
import logging
from datetime import datetime
from typing import final, List
import requests
import xml.etree.ElementTree as ET

from src.messages.global_messages import *
from src.keyboards.global_keyboards import *

logger = logging.getLogger(__name__)


@final
class NewsService():
    def __init__(self):
        self.last_update = None
        self.cache: List[dict] = []

    def _escape_markdown_v2(self, text: str) -> str:
        escape_chars = r'_*[]()~`>#+-=|{}.!'
        return re.sub(f'([{re.escape(escape_chars)}])', r'\\\1', text)

    async def  show_news(self, query: CallbackQuery) -> str:
        # report = self.escape_markdown_v2(self.get_full_report())
        report = self.get_full_report()
        return await query.edit_message_text(
            text=report,
            reply_markup=InlineKeyboardMarkup(back_keyboard),
            parse_mode=ParseMode.MARKDOWN_V2)

    def get_full_report(self, force_update=False) -> str:
        """
        Returns a formatted report of latest news headlines.
        """
        try:
            self._update_news(force_update)
            return self._format_news_report().strip()
        except Exception as e:
            logger.error(e)
            return get_data_failed_message.strip()

    def _update_news(self, force_update=False):
        if not force_update and self.last_update and (datetime.now() - self.last_update).seconds < 5 * 60:
            return

        try:
            logger.info("Fetching news RSS feed...")
            response = requests.get("https://purple-leaf-97f4.ghanbarimatin6.workers.dev/", timeout=10)
            response.encoding = 'utf-8'
            root = ET.fromstring(response.text)

            self.cache = []
            for item in root.findall("./channel/item"):
                title = item.findtext("title", default="بدون عنوان")
                link = item.findtext("link", default="")
                pub_date = item.findtext("pubDate", default="تاریخ نامشخص")
                self.cache.append({
                    "title": title.strip(),
                    "link": link.strip(),
                    "pubDate": pub_date.strip()
                })

            self.last_update = datetime.now()
        except Exception as e:
            logger.error(f"Failed to fetch or parse RSS feed: {e}")
            raise

    def _format_news_report(self) -> str:
        if not self.cache:
            return no_news_found_message

        report_lines = ["📢 آخرین اخبار:\n"]
        for news in self.cache[:10]:  # Limit to 10 latest headlines
            escaped_title = self._escape_markdown_v2(news['title'])
            line = f"🗞 [{escaped_title}]({news['link']})"
            report_lines.append(line.strip())

        return "\n".join(report_lines) + "\n\n" + self._escape_markdown_v2(bot_tag)
