# architecture/farm/dto/farm_dto.py

from typing import List, Dict, Any, Optional
from datetime import datetime

class PlotDTO:
    """Представление одного участка (клетки) на ферме."""
    id: int
    x: int
    y: int
    state: str  # 'empty', 'plowed', 'planted', 'growing', 'ready_to_harvest', 'withered'
    plant_item_id: Optional[int]
    growth_start_time: Optional[datetime]
    growth_end_time: Optional[datetime]
    is_watered: bool
    pest_id: Optional[int] # ID вредителя, если он есть

class BuildingDTO:
    """Представление постройки на ферме (например, амбар, курятник)."""
    id: int
    building_type_id: int
    level: int
    position_x: int
    position_y: int
    state: str  # 'under_construction', 'active', 'needs_repair', 'upgrading'
    construction_end_time: Optional[datetime]

class DecorationDTO:
    """Представление элемента декора на ферме."""
    id: int
    decoration_item_id: int
    position_x: int
    position_y: int

class FarmDTO:
    """Полное представление фермы пользователя."""
    id: int
    user_id: int
    name: str
    size_x: int
    size_y: int
    plots: List[PlotDTO]
    buildings: List[BuildingDTO]
    decorations: List[DecorationDTO]

# --- Запросы ---

class CreateFarmRequest:
    """DTO для запроса на создание фермы."""
    user_id: int
    farm_name: str

class PlotActionRequest:
    """DTO для действий с участком (посадка, полив и т.д.)."""
    user_id: int
    plot_id: int
    item_id: Optional[int] # Например, ID семян для посадки

class PlaceBuildingRequest:
    """DTO для размещения новой постройки."""
    user_id: int
    building_type_id: int
    position_x: int
    position_y: int

class MoveItemRequest:
    """DTO для перемещения объекта на ферме."""
    user_id: int
    item_type: str  # 'building' или 'decoration'
    item_id: int
    new_position_x: int
    new_position_y: int

class UpgradeBuildingRequest:
    """DTO для улучшения постройки."""
    user_id: int
    building_id: int
