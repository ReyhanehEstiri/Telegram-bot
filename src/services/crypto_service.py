import logging
from datetime import datetime
from typing import final

import requests

from .price_service import PriceService
from src.messages.global_messages import *

logger = logging.getLogger(__name__)


@final
class CryptoService(PriceService):
    def __init__(self):
        self.last_update = None
        self.cache = {
            'BTC': 'NaN',
            'ETH': 'NaN',
            'LTC':'NaN',
            'DOGE': 'NaN',
        }
        self.trends = {}

    def get_cprice(self, symbol: str = None) -> float:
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
            return crypto_price_report(self.cache, self.last_update, trends=self.trends).strip()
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
            'BTC': data['crypto-bitcoin'].get('dt'),
            'ETH': data['crypto-ethereum'].get('dt'),
            'LTC': data['crypto-litecoin'].get('dt'),
            'DOGE': data['crypto-dogecoin'].get('dt')
        }

        self.cache = {
            'BTC': round(float(response.json()['current']['crypto-bitcoin']['p'].replace(",", "")) / 10, 2),
            'ETH': round(float(response.json()['current']['crypto-ethereum']['p'].replace(",", "")) / 10, 2),
            'LTC': round(float(response.json()['current']['crypto-litecoin']['p'].replace(",", "")) / 10, 4),
            'DOGE': round(float(response.json()['current']['crypto-dogecoin']['p'].replace(",", "")) / 10, 4)
        }
        self.last_update = datetime.now()


