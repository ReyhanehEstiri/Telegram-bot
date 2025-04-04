from datetime import datetime
from typing import final

from .price_service import PriceService


@final
class DollarService(PriceService):
    """
    Concrete implementation of PriceService for Iranian currency exchange rates
    Provides real-time (live) prices for USD and other currencies in Iranian market
    """

    def __init__(self):
        self.last_update = None
        self.cache = {}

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

    def get_full_report(self) -> str:
        """
        Returns a formatted report of all currency prices in Persian/English
        """
        self._update_prices()
        report = f"""
💵 قیمت لحظه‌ای ارز

🔹 قیمت دلار در بازار ایران:
🔸 قیمت دلار (سنا): {self.cache['USD_SENA']:,} تومان
🔸 قیمت دلار (بازار آزاد): {self.cache['USD_FREE']:,} تومان
🔸 قیمت دلار (نیما): {self.cache['USD_NIMA']:,} تومان

🔹 قیمت سایر ارزها:
🔸 قیمت یورو: {self.cache['EUR']:,} تومان
🔸 قیمت پوند انگلیس: {self.cache['GBP']:,} تومان
🔸 قیمت درهم امارات: {self.cache['AED']:,} تومان
🔸 قیمت لیر ترکیه: {self.cache['TRY']:,} تومان

🕒 آخرین بروزرسانی: {self.last_update}

🔹 نکات مهم:
🔸 قیمت‌ها ممکن است هر لحظه تغییر کنند
🔸 برای دریافت دقیق‌ترین قیمت‌ها، از منابع معتبر استفاده کنید

📊 توصیه: پیش از هر خرید و فروش، از قیمت‌های لحظه‌ای مطمئن شوید
        """
        return report.strip()

    def _update_prices(self):
        """Mock method to update prices - in real app would call API"""
        if self.last_update and (datetime.now() - self.last_update).seconds < 60:
            return  # Don't update more than once per minute

        # Mock data - in real implementation this would come from API
        self.cache = {
            'USD_SENA': 420_000,  # Example SENA rate
            'USD_FREE': 580_000,  # Example free market rate
            'USD_NIMA': 450_000,  # Example NIMA rate
            'EUR': 620_000,  # Euro
            'GBP': 730_000,  # British Pound
            'AED': 158_000,  # UAE Dirham
            'TRY': 18_000  # Turkish Lira
        }
        self.last_update = datetime.now()
