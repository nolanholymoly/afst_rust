# architecture/inventory/services/inventory_service_interface.py

from abc import ABC, abstractmethod
from typing import List
from ..dto.inventory_dto import (
    InventoryDTO, CraftingRecipeDTO, AddItemRequest, RemoveItemRequest,
    UseItemRequest, CraftItemRequest
)

class IInventoryService(ABC):
    """Интерфейс для бизнес-логики управления инвентарем."""

    @abstractmethod
    def get_inventory(self, user_id: int) -> InventoryDTO:
        """Получает инвентарь пользователя."""
        pass

    @abstractmethod
    def add_item(self, request: AddItemRequest) -> InventoryDTO:
        """Обрабатывает запрос на добавление предмета, проверяя наличие места."""
        pass

    @abstractmethod
    def remove_item(self, request: RemoveItemRequest) -> InventoryDTO:
        """Обрабатывает запрос на удаление предмета, проверяя его наличие."""
        pass

    @abstractmethod
    def use_item(self, request: UseItemRequest) -> dict:
        """Обрабатывает использование предмета.
        Возвращает результат использования (например, {'status': 'success', 'effect': 'fertilized'})."""
        pass

    @abstractmethod
    def craft_item(self, request: CraftItemRequest) -> InventoryDTO:
        """Обрабатывает запрос на создание предмета.
        Проверяет наличие ресурсов, запускает таймер (если нужно) и выдает результат."""
        pass

    @abstractmethod
    def get_available_crafting_recipes(self, user_id: int) -> List[CraftingRecipeDTO]:
        """Возвращает список рецептов, доступных для крафта пользователю."""
        pass

    @abstractmethod
    def check_item_availability(self, user_id: int, item_id: int, quantity: int) -> bool:
        """Проверяет, есть ли у пользователя необходимое количество предмета."""
        pass

    @abstractmethod
    def expand_inventory(self, user_id: int, expansion_item_id: int) -> InventoryDTO:
        """Расширяет инвентарь пользователя, используя специальный предмет."""
        pass

    @abstractmethod
    def sort_inventory(self, user_id: int) -> InventoryDTO:
        """Сортирует предметы в инвентаре."""
        pass

    @abstractmethod
    def equip_item(self, user_id: int, slot_index: int) -> dict:
        """Экипирует предмет (например, инструмент)."""
        pass

    @abstractmethod
    def unequip_item(self, user_id: int, equipment_slot: str) -> dict:
        """Снимает экипированный предмет."""
        pass
