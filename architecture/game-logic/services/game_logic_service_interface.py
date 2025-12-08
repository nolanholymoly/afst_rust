# architecture/game-logic/services/game_logic_service_interface.py

from abc import ABC, abstractmethod
from typing import List
from ..dto.game_logic_dto import (
    PlayerActionRequest, HarvestActionResultDTO, CollectAnimalProductResultDTO,
    QuestDTO, AcceptQuestRequest, CompleteQuestRequest
)

class IGameLogicService(ABC):
    """Интерфейс для основной игровой логики и оркестрации."""

    @abstractmethod
    def handle_player_action(self, request: PlayerActionRequest) -> dict:
        """Общий метод для обработки действий игрока. Делегирует вызов конкретным методам."""
        pass

    @abstractmethod
    def harvest(self, user_id: int, plot_id: int) -> HarvestActionResultDTO:
        """Обрабатывает сбор урожая с участка."""
        pass

    @abstractmethod
    def plant(self, user_id: int, plot_id: int, seed_id: int) -> dict:
        """Обрабатывает посадку семян."""
        pass

    @abstractmethod
    def collect_animal_product(self, user_id: int, building_id: int) -> CollectAnimalProductResultDTO:
        """Обрабатывает сбор продукции с животных."""
        pass

    @abstractmethod
    def feed_animal(self, user_id: int, building_id: int, food_item_id: int) -> dict:
        """Кормит животных в постройке."""
        pass

    # --- Логика квестов ---

    @abstractmethod
    def get_available_quests(self, user_id: int) -> List[QuestDTO]:
        """Получает список доступных для пользователя квестов."""
        pass

    @abstractmethod
    def get_quest_status(self, user_id: int, quest_id: int) -> QuestDTO:
        """Получает текущий статус квеста."""
        pass

    @abstractmethod
    def accept_quest(self, request: AcceptQuestRequest) -> QuestDTO:
        """Пользователь принимает квест."""
        pass

    @abstractmethod
    def complete_quest(self, request: CompleteQuestRequest) -> dict:
        """Пользователь завершает квест и получает награду."""
        pass

    @abstractmethod
    def update_quest_progress(self, user_id: int, event_type: str, params: dict) -> None:
        """Обновляет прогресс квестов на основе игровых событий."""
        pass

    # --- Логика таймеров и событий ---

    @abstractmethod
    def schedule_growth_completion(self, user_id: int, plot_id: int, growth_time_seconds: int) -> None:
        """Планирует событие завершения роста растения."""
        pass

    @abstractmethod
    def handle_growth_completed_event(self, user_id: int, plot_id: int) -> None:
        """Обрабатывает событие созревания урожая."""
        pass

    @abstractmethod
    def schedule_construction_completion(self, user_id: int, building_id: int, construction_time_seconds: int) -> None:
        """Планирует событие завершения строительства."""
        pass

    @abstractmethod
    def handle_construction_completed_event(self, user_id: int, building_id: int) -> None:
        """Обрабатывает событие завершения строительства."""
        pass
