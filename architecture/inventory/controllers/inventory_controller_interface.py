# architecture/inventory/controllers/inventory_controller_interface.py

from abc import ABC, abstractmethod
# from flask import request, Response

class IInventoryController(ABC):
    """Интерфейс для API-контроллера, управляющего инвентарем."""

    @abstractmethod
    def get_inventory(self, user_id: int) -> 'Response':
        """
        GET /inventories/{user_id}
        Получает информацию об инвентаре пользователя.
        """
        pass

    @abstractmethod
    def add_item(self, user_id: int, request) -> 'Response':
        """
        POST /inventories/{user_id}/items
        Добавляет предмет в инвентарь. Используется другими сервисами (GameLogic, Admin).
        Тело запроса: {'item_id': 123, 'quantity': 1}
        """
        pass

    @abstractmethod
    def remove_item(self, user_id: int, request) -> 'Response':
        """
        DELETE /inventories/{user_id}/items
        Удаляет предмет из инвентаря. Используется другими сервисами.
        Тело запроса: {'item_id': 123, 'quantity': 1}
        """
        pass

    @abstractmethod
    def use_item(self, user_id: int, request) -> 'Response':
        """
        POST /inventories/{user_id}/use
        Использует предмет из инвентаря.
        Тело запроса: UseItemRequest
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def move_item(self, user_id: int, request) -> 'Response':
        """
        PUT /inventories/{user_id}/move
        Перемещает или разделяет предметы внутри инвентаря.
        Тело запроса: MoveItemInInventoryRequest
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def get_crafting_recipes(self, user_id: int) -> 'Response':
        """
        GET /inventories/{user_id}/crafting
        Получает доступные для пользователя рецепты.
        """
        pass

    @abstractmethod
    def craft_item(self, user_id: int, request) -> 'Response':
        """
        POST /inventories/{user_id}/crafting
        Создает предмет по рецепту.
        Тело запроса: CraftItemRequest
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def expand_inventory(self, user_id: int, request) -> 'Response':
        """
        POST /inventories/{user_id}/expand
        Расширяет инвентарь.
        Тело запроса: InventoryExpansionRequest
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def get_game_items_catalog(self) -> 'Response':
        """
        GET /items
        Получает каталог всех возможных предметов в игре.
        """
        pass
