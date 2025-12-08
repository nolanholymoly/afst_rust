# architecture/economy/services/economy_service_interface.py

from abc import ABC, abstractmethod
from typing import List
from ..dto.economy_dto import (
    WalletDTO, StoreItemDTO, PurchaseItemRequest, SellItemRequest,
    GrantCurrencyRequest, PurchaseResultDTO
)

# Нужен коннектор к InventoryService
from ...inventory.dto.inventory_dto import ItemDTO

class IInventoryServiceConnector(ABC):
    @abstractmethod
    def add_item(self, user_id: int, item_id: int, quantity: int) -> bool: pass
    @abstractmethod
    def remove_item(self, user_id: int, item_id: int, quantity: int) -> bool: pass
    @abstractmethod
    def has_item(self, user_id: int, item_id: int, quantity: int) -> bool: pass

class IEconomyService(ABC):
    """Интерфейс для бизнес-логики управления экономикой."""

    @abstractmethod
    def get_wallet(self, user_id: int) -> WalletDTO:
        """Получает кошелек пользователя."""
        pass

    @abstractmethod
    def purchase_item(self, request: PurchaseItemRequest) -> PurchaseResultDTO:
        """Обрабатывает покупку товара в магазине.
        Проверяет баланс, списывает средства и добавляет предмет в инвентарь."""
        pass

    @abstractmethod
    def sell_item(self, request: SellItemRequest) -> WalletDTO:
        """Обрабатывает продажу предмета из инвентаря.
        Проверяет наличие предмета, удаляет его и начисляет средства."""
        pass

    @abstractmethod
    def grant_currency(self, request: GrantCurrencyRequest) -> WalletDTO:
        """Начисляет валюту пользователю (например, за квест)."""
        pass

    @abstractmethod
    def get_store_catalog(self) -> List[StoreItemDTO]:
        """Возвращает каталог товаров в магазине."""
        pass

    @abstractmethod
    def get_item_sell_price(self, item_id: int) -> int:
        """Возвращает цену продажи для предмета."""
        pass
