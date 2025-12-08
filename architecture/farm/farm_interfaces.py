# architecture/farm/farm_interfaces.py
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from datetime import datetime
from ..core_data.game_units_definitions import BaseUnit

# --- DTOs Состояния Компонентов ---

class GrowthComponentState:
    current_stage: int
    stage_start_time: datetime
    next_stage_time: datetime
    is_stunted: bool # Рост остановлен (например, нет воды)

class ProductionComponentState:
    last_collection_time: datetime
    next_production_time: datetime
    current_production_count: int

# --- DTOs Объектов на Ферме ---

class PlotStateDTO:
    """Полное динамическое состояние участка."""
    plot_id: int
    position: tuple[int, int]
    unit_on_plot: Optional[BaseUnit]
    components_state: Dict[str, Any] # {'growth': GrowthComponentState, 'pest': PestState}

class FarmStateDTO:
    """Полное динамическое состояние фермы."""
    user_id: int
    plots: List[PlotStateDTO]
    # ... (и для построек, декора и т.д.)

# --- Сервисные Интерфейсы ---

class IFarmService(ABC):
    """Интерфейс сервиса, управляющего жизненным циклом компонентов на ферме."""

    @abstractmethod
    def get_farm_state(self, user_id: int) -> FarmStateDTO:
        """Получает полное динамическое состояние фермы."""
        pass

    @abstractmethod
    def place_unit_on_farm(self, user_id: int, unit_id: int, position: tuple) -> FarmStateDTO:
        """Размещает юнит и инициализирует состояния его компонентов."""
        pass

    @abstractmethod
    def trigger_component_action(self, user_id: int, plot_id: int, component_name: str, action: str) -> PlotStateDTO:
        """Выполняет действие над компонентом (например, 'waterable', 'water')."""
        pass

# --- Контроллер ---

class IFarmController(ABC):
    """API для взаимодействия с фермой."""

    @abstractmethod
    def get_farm(self, user_id: int) -> 'Response':
        """GET /farms/{user_id}"""
        pass

    @abstractmethod
    def perform_plot_action(self, user_id: int, plot_id: int, request) -> 'Response':
        """
        POST /farms/{user_id}/plots/{plot_id}/action
        Тело запроса: {'component': 'waterable', 'action': 'water'}
        """
        pass
