import logging
from datetime import datetime
from typing import final

import requests

from .price_service import PriceService

logger = logging.getLogger(__name__)


@final
class GoldService(PriceService):
    """
    Sealed concrete implementation of PriceService for gold prices in Iran and global markets.
    Provides real-time prices for gold and gold coins in Iranian market.
    """

    def __init__(self):
        self.last_update = None
        self.cache = {
            'GOLD_OUNCE': 'NaN',
            'GOLD_18K': 'NaN',
            'GOLD_24K':'NaN',
            'COIN_FULL_EMAMI': 'NaN',
            'COIN_FULL_BAHAR':'NaN',
            'COIN_HALF': 'NaN',
            'COIN_QUARTER': 'NaN',
            'COIN_GRAM': 'NaN'
        }

    def get_cprice(self, symbol: str = None) -> float:
        """
        Get current price for gold-related products
        Supported symbols:
        - GOLD_OUNCE (global gold per ounce in USD)
        - GOLD_18K (18k gold per gram in IRR)
        - GOLD_24K (24k gold per gram in IRR)
        - COIN_FULL_EMAMI (full EMAMI coin)
        - COIN_FULL_BAHAR (full Bahar Azadi coin)
        - COIN_HALF (half coin)
        - COIN_QUARTER (quarter coin)
        - COIN_GRAM (gram coin)

        Args:
            symbol: Gold product symbol to get price for

        Returns:
            Price in specified unit (USD or IRR)

        Raises:
            PriceServiceError: If symbol not found
        """
        self._update_prices()

        if symbol not in self.cache:
            raise PriceServiceError(f"Unsupported gold product symbol: {symbol}")

        return self.cache[symbol]

    def get_full_report(self, force_update=False) -> str:
        """
        Returns a formatted report of all gold prices in Persian/English
        """
        self._update_prices(force_update)

        report = f"""
💰 قیمت لحظه‌ای طلا

🔹 قیمت طلا در بازار جهانی:
🔸 قیمت هر اونس طلا: ${self.cache['GOLD_OUNCE']:,}

🔹 قیمت طلا در ایران:
🔸 قیمت هر گرم طلای 18 عیار: {self.cache['GOLD_18K']:,} تومان
🔸 قیمت هر گرم طلای 24 عیار: {self.cache['GOLD_24K']:,} تومان
🔸 قیمت سکه تمام امامی: {self.cache['COIN_FULL_EMAMI']:,} تومان
🔸 قیمت سکه تمام بهار آزادی: {self.cache['COIN_FULL_BAHAR']:,} تومان
🔸 قیمت نیم‌سکه: {self.cache['COIN_HALF']:,} تومان
🔸 قیمت ربع‌سکه: {self.cache['COIN_QUARTER']:,} تومان
🔸 قیمت سکه گرمی: {self.cache['COIN_GRAM']:,} تومان

🕒 آخرین بروزرسانی:
{self.last_update}

🔹 نکات مهم:
🔸 قیمت‌ها به‌طور لحظه‌ای و بر اساس شرایط بازار تغییر می‌کنند
🔸 قیمت‌ها شامل هزینه‌های ساخت طلا و سود کارگاه‌ها می‌باشند

📊 توصیه: قبل از هر خرید و فروش، از تغییرات لحظه‌ای قیمت‌ها مطمئن شوید
"""
        return report.strip()

    def _update_prices(self, force_update=False):
        if not force_update and self.last_update and (datetime.now() - self.last_update).seconds < 5 * 60:
            return  # Don't update more than once per 5 minute

        try:
            headers = {
                'accept': '*/*',
                'accept-language': 'en-GB,en;q=0.9,fa;q=0.8,en-US;q=0.7',
                'cache-control': 'no-cache',
                'origin': 'https://www.tgju.org',
                'pragma': 'no-cache',
                'priority': 'u=1, i',
                'referer': 'https://www.tgju.org/',
                'sec-ch-ua': '"Chromium";v="134", "Not:A-Brand";v="24", "Google Chrome";v="134"',
                'sec-ch-ua-mobile': '?0',
                'sec-ch-ua-platform': '"Windows"',
                'sec-fetch-dest': 'empty',
                'sec-fetch-mode': 'cors',
                'sec-fetch-site': 'same-site',
                'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36',
            }

            params = {
                # 'rev': '41jNfnEKv1ayH5wUAJPLcfmHIAGC7y2kjOotEnaRSOHwcsaGZN5RxZzcmoRl',
            }

            proxies = {
                "http": "http://178.252.177.32:3128",
                "https": "http://178.252.177.32:3128",
            }

            response = requests.get('https://twilight-voice-a325.ghanbarimatin6.workers.dev/', params=params, headers=headers, proxies=proxies)
        except Exception as e:
            logger.error(e)
            return None

        self.cache = {
            'GOLD_OUNCE': float(response.json()['current']['ons']['p'].replace(",", "")) / 10,
            'GOLD_18K': int(int(response.json()['current']['geram18']['p'].replace(",", "")) / 10),
            'GOLD_24K': int(int(response.json()['current']['geram24']['p'].replace(",", "")) / 10),
            'COIN_FULL_EMAMI': int(int(response.json()['current']['sekee']['p'].replace(",", "")) / 10),
            'COIN_FULL_BAHAR': int(int(response.json()['current']['sekeb']['p'].replace(",", "")) / 10),
            'COIN_HALF': int(int(response.json()['current']['nim']['p'].replace(",", "")) / 10),
            'COIN_QUARTER': int(int(response.json()['current']['rob']['p'].replace(",", "")) / 10),
            'COIN_GRAM': int(int(response.json()['current']['gerami']['p'].replace(",", "")) / 10)
        }
        self.last_update = datetime.now()
