from abc import ABC, abstractmethod


class PriceService(ABC):
    """
    Abstract base class for price services that provide current prices.
    All concrete price service implementations must inherit from this class
    and implement the get_cprice method.
    """

    @abstractmethod
    def get_cprice(self, symbol: str = None) -> float:
        """
        Get the current price for a given symbol.

        Args:
            symbol: The trading symbol to get the price for (e.g., 'AAPL', 'BTC-USD')

        Returns:
            The current price as a float

        Raises:
            PriceServiceError: If there's an error fetching the price
        """
        pass

    @abstractmethod
    def get_full_report(self, force_update=False) -> str:
        pass
