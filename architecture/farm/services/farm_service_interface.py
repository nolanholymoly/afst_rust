# architecture/farm/services/farm_service_interface.py

from abc import ABC, abstractmethod
from typing import List, Optional
from ..dto.farm_dto import (
    FarmDTO, PlotDTO, BuildingDTO, DecorationDTO, PlotActionRequest,
    PlaceBuildingRequest, MoveItemRequest, UpgradeBuildingRequest
)

class IFarmService(ABC):
    """Интерфейс для бизнес-логики управления фермой."""

    @abstractmethod
    def create_new_farm(self, user_id: int) -> FarmDTO:
        """Создает стартовую ферму для нового пользователя."""
        pass

    @abstractmethod
    def get_farm_details(self, user_id: int) -> FarmDTO:
        """Получает полную информацию о ферме пользователя."""
        pass

    # --- Логика участков ---

    @abstractmethod
    def plow_plot(self, request: PlotActionRequest) -> PlotDTO:
        """Вспахивает пустой участок."""
        pass

    @abstractmethod
    def plant_on_plot(self, request: PlotActionRequest) -> PlotDTO:
        """Сажает семена на вспаханный участок."""
        pass

    @abstractmethod
    def water_plot(self, request: PlotActionRequest) -> PlotDTO:
        """Поливает участок."""
        pass

    @abstractmethod
    def clear_withered_plot(self, request: PlotActionRequest) -> PlotDTO:
        """Очищает участок от увядших растений."""
        pass

    @abstractmethod
    def apply_fertilizer(self, request: PlotActionRequest) -> PlotDTO:
        """Применяет удобрение к участку."""
        pass

    # --- Логика построек ---

    @abstractmethod
    def place_building(self, request: PlaceBuildingRequest) -> BuildingDTO:
        """Размещает новую постройку на ферме."""
        pass

    @abstractmethod
    def start_building_upgrade(self, request: UpgradeBuildingRequest) -> BuildingDTO:
        """Начинает процесс улучшения постройки."""
        pass

    @abstractmethod
    def complete_construction(self, user_id: int, building_id: int) -> BuildingDTO:
        """Завершает строительство или улучшение (может быть вызвано таймером)."""
        pass

    @abstractmethod
    def collect_from_building(self, user_id: int, building_id: int) -> dict:
        """Собирает продукцию с постройки (например, яйца из курятника)."""
        pass

    # --- Логика декора и перемещения ---

    @abstractmethod
    def place_decoration(self, user_id: int, decoration_item_id: int, x: int, y: int) -> DecorationDTO:
        """Размещает элемент декора."""
        pass

    @abstractmethod
    def move_item(self, request: MoveItemRequest) -> FarmDTO:
        """Перемещает постройку или декор на новое место."""
        pass

    @abstractmethod
    def store_item(self, user_id: int, item_type: str, item_id: int) -> None:
        """Убирает предмет с фермы на склад."""
        pass

    # --- Логика расширения ---

    @abstractmethod
    def expand_farm(self, user_id: int) -> FarmDTO:
        """Инициирует расширение фермы."""
        pass
