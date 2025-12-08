# architecture/inventory/dto/inventory_dto.py

from typing import List, Dict, Any, Optional

class ItemDTO:
    """Базовое представление предмета в игре."""
    id: int
    name: str
    description: str
    item_type: str  # 'seed', 'crop', 'tool', 'special', 'material', 'decoration', 'consumable'
    is_stackable: bool
    max_stack_size: int
    attributes: Dict[str, Any] # Например, {'durability': 100} для инструмента

class InventorySlotDTO:
    """Представление одного слота в инвентаре."""
    slot_index: int
    item: Optional[ItemDTO]
    quantity: int

class InventoryDTO:
    """Представление инвентаря пользователя."""
    user_id: int
    capacity: int
    slots: List[InventorySlotDTO]

class CraftingRecipeDTO:
    """Представление рецепта для создания предмета."""
    id: int
    result_item_id: int
    result_quantity: int
    required_materials: Dict[int, int] # {item_id: quantity}
    crafting_time_seconds: int

# --- Запросы ---

class AddItemRequest:
    """DTO для запроса на добавление предмета в инвентарь."""
    user_id: int
    item_id: int
    quantity: int
    source: str # 'harvest', 'craft', 'purchase', 'gift', 'admin'

class RemoveItemRequest:
    """DTO для запроса на удаление предмета из инвентаря."""
    user_id: int
    item_id: int
    quantity: int

class MoveItemInInventoryRequest:
    """DTO для перемещения предмета внутри инвентаря."""
    user_id: int
    from_slot_index: int
    to_slot_index: int
    quantity: Optional[int] # Для разделения стопки

class UseItemRequest:
    """DTO для использования предмета (например, удобрения)."""
    user_id: int
    slot_index: int
    target_id: Optional[int] # Например, ID участка для удобрения

class CraftItemRequest:
    """DTO для запроса на создание предмета по рецепту."""
    user_id: int
    recipe_id: int
    quantity: int

class InventoryExpansionRequest:
    """DTO для запроса на расширение инвентаря."""
    user_id: int
    expansion_item_id: int # ID предмета, который позволяет расширить инвентарь
