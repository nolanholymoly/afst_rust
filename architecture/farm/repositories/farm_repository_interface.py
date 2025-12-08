# architecture/farm/repositories/farm_repository_interface.py

from abc import ABC, abstractmethod
from typing import List, Optional
from ..dto.farm_dto import FarmDTO, PlotDTO, BuildingDTO, DecorationDTO

class IFarmRepository(ABC):
    """Интерфейс для работы с данными фермы в хранилище."""

    @abstractmethod
    def create_farm(self, farm_data: FarmDTO) -> FarmDTO:
        """Создает новую ферму для пользователя."""
        pass

    @abstractmethod
    def find_farm_by_user_id(self, user_id: int) -> Optional[FarmDTO]:
        """Находит ферму по ID пользователя."""
        pass

    @abstractmethod
    def update_farm_name(self, user_id: int, new_name: str) -> FarmDTO:
        """Обновляет название фермы."""
        pass

    @abstractmethod
    def expand_farm(self, user_id: int, new_size_x: int, new_size_y: int) -> FarmDTO:
        """Расширяет размер фермы."""
        pass

    # --- Методы для участков (Plots) ---

    @abstractmethod
    def find_plot_by_id(self, plot_id: int) -> Optional[PlotDTO]:
        """Находит участок по его ID."""
        pass

    @abstractmethod
    def get_plots_by_farm_id(self, farm_id: int) -> List[PlotDTO]:
        """Получает все участки для указанной фермы."""
        pass

    @abstractmethod
    def update_plot_state(self, plot_id: int, new_state: dict) -> PlotDTO:
        """Обновляет состояние одного участка."""
        pass

    @abstractmethod
    def update_multiple_plots_state(self, plot_ids: List[int], new_state: dict) -> List[PlotDTO]:
        """Атомарно обновляет состояние нескольких участков."""
        pass

    # --- Методы для построек (Buildings) ---

    @abstractmethod
    def add_building_to_farm(self, farm_id: int, building_data: BuildingDTO) -> BuildingDTO:
        """Добавляет новую постройку на ферму."""
        pass

    @abstractmethod
    def find_building_by_id(self, building_id: int) -> Optional[BuildingDTO]:
        """Находит постройку по ID."""
        pass

    @abstractmethod
    def update_building_state(self, building_id: int, new_state: dict) -> BuildingDTO:
        """Обновляет состояние постройки (уровень, статус)."""
        pass

    @abstractmethod
    def remove_building_from_farm(self, building_id: int) -> None:
        """Удаляет постройку с фермы."""
        pass

    # --- Методы для декора (Decorations) ---

    @abstractmethod
    def add_decoration_to_farm(self, farm_id: int, decoration_data: DecorationDTO) -> DecorationDTO:
        """Добавляет декор на ферму."""
        pass

    @abstractmethod
    def find_decoration_by_id(self, decoration_id: int) -> Optional[DecorationDTO]:
        """Находит элемент декора по ID."""
        pass

    @abstractmethod
    def update_decoration_position(self, decoration_id: int, new_x: int, new_y: int) -> DecorationDTO:
        """Обновляет позицию элемента декора."""
        pass

    @abstractmethod
    def remove_decoration_from_farm(self, decoration_id: int) -> None:
        """Удаляет декор с фермы."""
        pass

    @abstractmethod
    def get_all_farm_objects(self, user_id: int) -> FarmDTO:
        """Загружает полную информацию о ферме со всеми объектами."""
        pass
