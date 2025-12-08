# architecture/economy/controllers/economy_controller_interface.py

from abc import ABC, abstractmethod
# from flask import request, Response

class IEconomyController(ABC):
    """Интерфейс для API-контроллера, управляющего экономикой."""

    @abstractmethod
    def get_wallet(self, user_id: int) -> 'Response':
        """
        GET /wallets/{user_id}
        Получает информацию о кошельке пользователя.
        """
        pass

    @abstractmethod
    def get_transaction_history(self, user_id: int, request) -> 'Response':
        """
        GET /wallets/{user_id}/transactions
        Получает историю транзакций.
        """
        pass

    @abstractmethod
    def get_store_items(self) -> 'Response':
        """
        GET /store/items
        Получает список товаров в магазине.
        """
        pass

    @abstractmethod
    def purchase_store_item(self, request) -> 'Response':
        """
        POST /store/purchase
        Покупает товар в магазине.
        Тело запроса: PurchaseItemRequest
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def sell_inventory_item(self, request) -> 'Response':
        """
        POST /inventory/sell
        Продает предмет из инвентаря.
        Тело запроса: SellItemRequest
        Требует аутентификации.
        """
        pass

    # Этот эндпоинт может быть внутренним, вызываемым другими сервисами
    @abstractmethod
    def grant_currency(self, request) -> 'Response':
        """
        POST /currency/grant
        Начисляет валюту. Используется GameLogicService или AdminService.
        Тело запроса: GrantCurrencyRequest
        """
        pass
