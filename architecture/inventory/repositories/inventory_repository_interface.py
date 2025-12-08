# architecture/inventory/repositories/inventory_repository_interface.py

from abc import ABC, abstractmethod
from typing import List, Optional, Dict
from ..dto.inventory_dto import InventoryDTO, ItemDTO, CraftingRecipeDTO

class IInventoryRepository(ABC):
    """Интерфейс для работы с данными инвентаря в хранилище."""

    @abstractmethod
    def find_inventory_by_user_id(self, user_id: int) -> Optional[InventoryDTO]:
        """Находит инвентарь пользователя по ID."""
        pass

    @abstractmethod
    def create_inventory(self, user_id: int, capacity: int) -> InventoryDTO:
        """Создает инвентарь для нового пользователя."""
        pass

    @abstractmethod
    def update_inventory_capacity(self, user_id: int, new_capacity: int) -> InventoryDTO:
        """Обновляет вместимость инвентаря."""
        pass

    @abstractmethod
    def add_item_to_inventory(self, user_id: int, item_id: int, quantity: int) -> InventoryDTO:
        """Добавляет предмет в инвентарь. Атомарная операция."""
        pass

    @abstractmethod
    def remove_item_from_inventory(self, user_id: int, item_id: int, quantity: int) -> InventoryDTO:
        """Удаляет предмет из инвентаря. Атомарная операция."""
        pass

    @abstractmethod
    def get_item_quantity(self, user_id: int, item_id: int) -> int:
        """Возвращает количество определенного предмета в инвентаре."""
        pass

    @abstractmethod
    def move_item(self, user_id: int, from_slot: int, to_slot: int, quantity: int) -> InventoryDTO:
        """Перемещает предмет между слотами."""
        pass

    # --- Методы для справочника предметов (Items) ---

    @abstractmethod
    def find_item_by_id(self, item_id: int) -> Optional[ItemDTO]:
        """Находит предмет по ID в общем справочнике предметов."""
        pass

    @abstractmethod
    def get_all_items(self) -> List[ItemDTO]:
        """Получает список всех возможных предметов в игре."""
        pass

    # --- Методы для крафта (Crafting) ---

    @abstractmethod
    def find_recipe_by_id(self, recipe_id: int) -> Optional[CraftingRecipeDTO]:
        """Находит рецепт крафта по ID."""
        pass

    @abstractmethod
    def get_all_recipes(self) -> List[CraftingRecipeDTO]:
        """Получает список всех доступных рецептов."""
        pass

    @abstractmethod
    def get_available_recipes_for_user(self, user_id: int) -> List[CraftingRecipeDTO]:
        """Получает рецепты, доступные пользователю (например, по уровню или открытым технологиям)."""
        pass

    @abstractmethod
    def transact_items(self, user_id: int, items_to_add: Dict[int, int], items_to_remove: Dict[int, int]) -> InventoryDTO:
        """Выполняет транзакцию: атомарно добавляет и удаляет несколько предметов.
        Используется для крафта и других сложных операций."""
        pass
