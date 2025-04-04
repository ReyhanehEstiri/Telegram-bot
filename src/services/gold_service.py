from datetime import datetime
from typing import final

from .price_service import PriceService


@final
class GoldService(PriceService):
    """
    Sealed concrete implementation of PriceService for gold prices in Iran and global markets.
    Provides real-time prices for gold and gold coins in Iranian market.
    """

    def __init__(self):
        self.last_update = None
        self.cache = {}

    def get_cprice(self, symbol: str = None) -> float:
        """
        Get current price for gold-related products
        Supported symbols:
        - GOLD_OUNCE (global gold per ounce in USD)
        - GOLD_18K (18k gold per gram in IRR)
        - COIN_FULL (full Bahar Azadi coin)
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

    def get_full_report(self) -> str:
        """
        Returns a formatted report of all gold prices in Persian/English
        """
        self._update_prices()

        report = f"""
💰 قیمت لحظه‌ای طلا

🔹 قیمت طلا در بازار جهانی:
🔸 قیمت هر اونس طلا: ${self.cache['GOLD_OUNCE']:,}

🔹 قیمت طلا در ایران:
🔸 قیمت هر گرم طلای ۱۸ عیار: {self.cache['GOLD_18K']:,} تومان
🔸 قیمت سکه تمام بهار آزادی: {self.cache['COIN_FULL']:,} تومان
🔸 قیمت نیم‌سکه: {self.cache['COIN_HALF']:,} تومان
🔸 قیمت ربع‌سکه: {self.cache['COIN_QUARTER']:,} تومان
🔸 قیمت سکه گرمی: {self.cache['COIN_GRAM']:,} تومان

🕒 آخرین بروزرسانی: {self.last_update}

🔹 نکات مهم:
🔸 قیمت‌ها به‌طور لحظه‌ای و بر اساس شرایط بازار تغییر می‌کنند
🔸 قیمت‌ها شامل هزینه‌های ساخت طلا و سود کارگاه‌ها می‌باشند

📊 توصیه: قبل از هر خرید و فروش، از تغییرات لحظه‌ای قیمت‌ها مطمئن شوید
"""
        return report.strip()

    def _update_prices(self):
        """Update prices from data source (mock implementation)"""
        if self.last_update and (datetime.now() - self.last_update).seconds < 60:
            return  # Don't update more than once per minute

        # Mock data - in real implementation this would come from API
        self.cache = {
            'GOLD_OUNCE': 1_950.50,  # Global gold price per ounce in USD
            'GOLD_18K': 2_500_000,  # 18k gold per gram in IRR
            'COIN_FULL': 30_000_000,  # Full Bahar Azadi coin
            'COIN_HALF': 15_500_000,  # Half coin
            'COIN_QUARTER': 8_000_000,  # Quarter coin
            'COIN_GRAM': 3_000_000  # Gram coin
        }
        self.last_update = datetime.now()
