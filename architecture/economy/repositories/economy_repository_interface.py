# architecture/economy/repositories/economy_repository_interface.py

from abc import ABC, abstractmethod
from typing import List, Optional
from ..dto.economy_dto import WalletDTO, TransactionDTO, StoreItemDTO

class IEconomyRepository(ABC):
    """Интерфейс для работы с экономическими данными в хранилище."""

    @abstractmethod
    def find_wallet_by_user_id(self, user_id: int) -> Optional[WalletDTO]:
        """Находит кошелек пользователя."""
        pass

    @abstractmethod
    def create_wallet(self, user_id: int) -> WalletDTO:
        """Создает кошелек для нового пользователя."""
        pass

    @abstractmethod
    def update_wallet_balance(self, user_id: int, currency_code: str, amount_delta: int) -> WalletDTO:
        """Атомарно обновляет баланс кошелька.
        `amount_delta` может быть положительным или отрицательным."""
        pass

    @abstractmethod
    def record_transaction(self, transaction_data: TransactionDTO) -> TransactionDTO:
        """Записывает транзакцию в историю."""
        pass

    @abstractmethod
    def get_transaction_history(self, user_id: int, page: int, limit: int) -> List[TransactionDTO]:
        """Получает историю транзакций пользователя."""
        pass

    # --- Методы для магазина ---

    @abstractmethod
    def get_store_item_by_id(self, store_item_id: int) -> Optional[StoreItemDTO]:
        """Находит товар в магазине по ID."""
        pass

    @abstractmethod
    def get_all_store_items(self) -> List[StoreItemDTO]:
        """Получает все активные товары в магазине."""
        pass

    @abstractmethod
    def add_store_item(self, item_data: StoreItemDTO) -> StoreItemDTO:
        """Добавляет новый товар в магазин (для админки)."""
        pass

    @abstractmethod
    def update_store_item(self, store_item_id: int, item_data: dict) -> StoreItemDTO:
        """Обновляет информацию о товаре в магазине (для админки)."""
        pass

    @abstractmethod
    def remove_store_item(self, store_item_id: int) -> None:
        """Удаляет товар из магазина (для админки)."""
        pass
