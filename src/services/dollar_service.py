import logging
from datetime import datetime
from typing import final

import requests

from .price_service import PriceService
from src.messages.global_messages import *

logger = logging.getLogger(__name__)


@final
class DollarService(PriceService):
    """
    Concrete implementation of PriceService for Iranian currency exchange rates
    Provides real-time (live) prices for USD and other currencies in Iranian market
    """

    def __init__(self):
        self.last_update = None
        self.last_dollar_price = None
        self.cache = {
            'USD_FREE': 'NaN',
            'EUR': 'NaN',
            'GBP': 'NaN',
            'AED': 'NaN',
            'TRY': 'NaN'
        }
        self.trends = {}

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
        self._update_prices()

        if symbol not in self.cache:
            raise Exception(f"Unsupported currency symbol: {symbol}")

        return self.cache[symbol]

    def get_full_report(self, force_update=False) -> str:
        """
        Returns a formatted report of all currency prices in Persian/English
        """
        try:
            self._update_prices(force_update)
            return dollar_price_report(self.cache, self.last_update, trends=self.trends).strip()
        except Exception as e:
            logger.error(e)
            return get_data_failed_message.strip()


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

            logger.info("sending request to https://twilight-voice-a325.ghanbarimatin6.workers.dev/")
            response = requests.get('https://twilight-voice-a325.ghanbarimatin6.workers.dev/', params=params, headers=headers)
            data = response.json()['current']
        except Exception as e:
            logger.error(e)
            return None

        api_dollar_price = round(int(data['price_dollar_rl']['p'].replace(",", "")) / 10, 2)
        simulated_dollar_price = api_dollar_price + 100

        new_dollar_price = simulated_dollar_price

        if self.last_dollar_price is not None and new_dollar_price != self.last_dollar_price:
            if new_dollar_price > self.last_dollar_price:
                self.send_price_change_message("افزایش", new_dollar_price)
            elif new_dollar_price < self.last_dollar_price:
                self.send_price_change_message("کاهش", new_dollar_price)


        self.last_dollar_price = new_dollar_price

        self.trends = {
            'USD_FREE': data['price_dollar_rl'].get('dt'),
            'EUR': data['price_eur'].get('dt'),
            'GBP': data['price_gbp'].get('dt'),
            'AED': data['price_aed'].get('dt'),
            'TRY': data['price_try'].get('dt')
        }

        self.cache = {
            'USD_FREE': round(int(response.json()['current']['price_dollar_rl']['p'].replace(",", "")) / 10, 2),
            'EUR': round(int(response.json()['current']['price_eur']['p'].replace(",", "")) / 10, 2),
            'GBP': round(int(response.json()['current']['price_gbp']['p'].replace(",", "")) / 10, 2),
            'AED': round(int(response.json()['current']['price_aed']['p'].replace(",", "")) / 10, 2),
            'TRY': round(int(response.json()['current']['price_try']['p'].replace(",", "")) / 10, 2)
        }

        self.last_update = datetime.now()

    def send_price_change_message(self, change_type, new_price):
        message = f"قیمت دلار {change_type} یافته است. قیمت جدید: {new_price} تومان."
        logger.info(f"Sending price change message: {message}")