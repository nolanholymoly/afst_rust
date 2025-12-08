# architecture/economy/market.py
from abc import ABC, abstractmethod
from typing import List, Dict

class MarketPrice:
    item_id: int
    current_price: float
    price_trend: str # 'up', 'down', 'stable'
    global_supply: int
    global_demand: int

class IMarketService(ABC):
    """Сервис, управляющий динамическими ценами и торговлей."""

    @abstractmethod
    def get_current_price(self, item_id: int) -> MarketPrice:
        """Получает текущую рыночную цену товара."""
        pass

    @abstractmethod
    def update_prices_based_on_activity(self) -> None:
        """Глобальный метод, который периодически пересчитывает все цены."""
        pass

    @abstractmethod
    def post_auction_lot(self, user_id: int, item_id: int, quantity: int, start_bid: int, duration_hours: int) -> None:
        """Выставляет лот на аукцион."""
        pass

    @abstractmethod
    def place_bid(self, user_id: int, lot_id: int, bid_amount: int) -> bool:
        """Делает ставку на аукционе."""
        pass

    @abstractmethod
    def setup_player_stall(self, user_id: int, stall_name: str, items_for_sale: Dict[int, int]) -> None:
        """Создает личную торговую лавку игрока."""
        pass
