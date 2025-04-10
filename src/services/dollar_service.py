import logging
from datetime import datetime
from typing import final

import requests

from .price_service import PriceService

logger = logging.getLogger(__name__)


@final
class DollarService(PriceService):
    """
    Concrete implementation of PriceService for Iranian currency exchange rates
    Provides real-time (live) prices for USD and other currencies in Iranian market
    """

    def __init__(self):
        self.last_update = None
        self.cache = {
            'USD_FREE': 'NaN',
            'EUR': 'NaN',
            'GBP': 'NaN',
            'AED': 'NaN',
            'TRY': 'NaN'
        }

    def get_cprice(self, symbol: str = None) -> float:
        """
        Get current price for currency symbols in Iranian market
        Supported symbols: USD_SENA, USD_FREE, USD_NIMA, EUR, GBP, AED, TRY

        Args:
            symbol: Currency symbol to get price for

        Returns:
            Price in IRR (Toman)

        Raises:
            PriceServiceError: If symbol not found or API error
        """
        # In a real implementation, this would fetch from an API
        # Here we use mock data that would be updated regularly
        self._update_prices()

        if symbol not in self.cache:
            raise PriceServiceError(f"Unsupported currency symbol: {symbol}")

        return self.cache[symbol]

    def get_full_report(self, force_update=False) -> str:
        """
        Returns a formatted report of all currency prices in Persian/English
        """
        self._update_prices(force_update)
        report = f"""
💵 قیمت لحظه‌ای ارز

🔹 قیمت دلار در بازار ایران:
🔸 قیمت دلار (بازار آزاد): {self.cache['USD_FREE']:,} تومان

🔹 قیمت سایر ارزها:
🔸 قیمت یورو: {self.cache['EUR']:,} تومان
🔸 قیمت پوند انگلیس: {self.cache['GBP']:,} تومان
🔸 قیمت درهم امارات: {self.cache['AED']:,} تومان
🔸 قیمت لیر ترکیه: {self.cache['TRY']:,} تومان

🕒 آخرین بروزرسانی:
{self.last_update}

🔹 نکات مهم:
🔸 قیمت‌ها ممکن است هر لحظه تغییر کنند
🔸 برای دریافت دقیق‌ترین قیمت‌ها، از منابع معتبر استفاده کنید

📊 توصیه: پیش از هر خرید و فروش، از قیمت‌های لحظه‌ای مطمئن شوید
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

            response = requests.get('https://twilight-voice-a325.ghanbarimatin6.workers.dev/', params=params, headers=headers)
        except Exception as e:
            logger.error(e)
            return None

        self.cache = {
            'USD_FREE': int(int(response.json()['current']['price_dollar_rl']['p'].replace(",", "")) / 10),
            'EUR': int(int(response.json()['current']['price_eur']['p'].replace(",", "")) / 10),
            'GBP': int(int(response.json()['current']['price_gbp']['p'].replace(",", "")) / 10),
            'AED': int(int(response.json()['current']['price_aed']['p'].replace(",", "")) / 10),
            'TRY': int(int(response.json()['current']['price_try']['p'].replace(",", "")) / 10)
        }
        self.last_update = datetime.now()
