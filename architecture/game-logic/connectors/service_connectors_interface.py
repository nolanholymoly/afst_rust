# architecture/game-logic/connectors/service_connectors_interface.py

from abc import ABC, abstractmethod
from typing import Optional, Dict

# Импорты DTO из других сервисов для ясности контрактов
from ...farm.dto.farm_dto import FarmDTO, PlotDTO
from ...inventory.dto.inventory_dto import InventoryDTO
from ...user.dto.user_dto import UserProfileDTO


class IFarmServiceConnector(ABC):
    """Интерфейс для взаимодействия с FarmService."""

    @abstractmethod
    def get_farm_state(self, user_id: int) -> Optional[FarmDTO]:
        """Получает текущее состояние фермы."""
        pass

    @abstractmethod
    def update_plot(self, user_id: int, plot_id: int, new_state: dict) -> Optional[PlotDTO]:
        """Обновляет состояние участка на ферме."""
        pass

class IInventoryServiceConnector(ABC):
    """Интерфейс для взаимодействия с InventoryService."""

    @abstractmethod
    def get_inventory_state(self, user_id: int) -> Optional[InventoryDTO]:
        """Получает текущее состояние инвентаря."""
        pass

    @abstractmethod
    def add_items(self, user_id: int, items_to_add: Dict[int, int]) -> bool:
        """Добавляет предметы в инвентарь."""
        pass

    @abstractmethod
    def remove_items(self, user_id: int, items_to_remove: Dict[int, int]) -> bool:
        """Удаляет предметы из инвентаря."""
        pass

    @abstractmethod
    def has_items(self, user_id: int, items_to_check: Dict[int, int]) -> bool:
        """Проверяет наличие необходимых предметов."""
        pass

class IUserServiceConnector(ABC):
    """Интерфейс для взаимодействия с UserService."""

    @abstractmethod
    def get_user_profile(self, user_id: int) -> Optional[UserProfileDTO]:
        """Получает профиль пользователя (для проверки уровня и т.д.)."""
        pass

    @abstractmethod
    def grant_experience(self, user_id: int, experience_points: int) -> UserProfileDTO:
        """Начисляет опыт пользователю."""
        pass
