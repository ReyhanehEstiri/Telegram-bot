import logging
from datetime import datetime
from typing import final

import requests

from .price_service import PriceService
from src.messages.global_messages import *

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
        self.trends = {}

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
            raise Exception(f"Unsupported gold product symbol: {symbol}")

        return self.cache[symbol]

    def get_full_report(self, force_update=False) -> str:
        """
        Returns a formatted report of all gold prices in Persian/English
        """
        try:
            self._update_prices(force_update)
            return gold_price_report(self.cache, self.last_update, trends=self.trends, bot_tag=bot_tag).strip()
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

        self.trends = {
            'GOLD_OUNCE': data['ons'].get('dt'),
            'GOLD_18K': data['geram18'].get('dt'),
            'GOLD_24K': data['geram24'].get('dt'),
            'COIN_FULL_EMAMI': data['sekee'].get('dt'),
            'COIN_FULL_BAHAR': data['sekeb'].get('dt'),
            'COIN_HALF': data['nim'].get('dt'),
            'COIN_QUARTER': data['rob'].get('dt'),
            'COIN_GRAM': data['gerami'].get('dt')
        }

        self.cache = {
            'GOLD_OUNCE': round(float(response.json()['current']['ons']['p'].replace(",", "")) / 10, 2),
            'GOLD_18K': round(float(response.json()['current']['geram18']['p'].replace(",", "")) / 10, 2),
            'GOLD_24K': round(float(response.json()['current']['geram24']['p'].replace(",", "")) / 10, 2),
            'COIN_FULL_EMAMI': round(float(response.json()['current']['sekee']['p'].replace(",", "")) / 10, 2),
            'COIN_FULL_BAHAR': round(float(response.json()['current']['sekeb']['p'].replace(",", "")) / 10, 2),
            'COIN_HALF': round(float(response.json()['current']['nim']['p'].replace(",", "")) / 10, 2),
            'COIN_QUARTER': round(float(response.json()['current']['rob']['p'].replace(",", "")) / 10, 2),
            'COIN_GRAM': round(float(response.json()['current']['gerami']['p'].replace(",", "")) / 10, 2)
        }
        self.last_update = datetime.now()
