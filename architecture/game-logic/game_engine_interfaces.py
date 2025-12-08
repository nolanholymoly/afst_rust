# architecture/game-logic/game_engine_interfaces.py
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Callable

# --- Шина Событий ---

class GameEvent:
    """Базовый класс для всех игровых событий."""
    event_type: str
    payload: Dict[str, Any]

class IGameEventBus(ABC):
    """Интерфейс шины событий для межсервисного взаимодействия."""

    @abstractmethod
    def subscribe(self, event_type: str, callback: Callable[[GameEvent], None]) -> None:
        """Подписывает обработчик на определенный тип события."""
        pass

    @abstractmethod
    def publish(self, event: GameEvent) -> None:
        """Публикует событие в шину."""
        pass

# --- Движок Квестов ---

class QuestObjective:
    """Цель квеста, которая слушает определенные события в шине."""
    event_to_listen: str
    completion_condition: Callable[[GameEvent], bool]
    # ...

class IQuestEngine(ABC):
    """Интерфейс движка, управляющего логикой квестов."""

    @abstractmethod
    def load_quests_for_user(self, user_id: int) -> None:
        """Загружает активные квесты пользователя и подписывает их цели на события в шине."""
        pass

    @abstractmethod
    def process_event(self, event: GameEvent) -> None:
        """Обрабатывает событие из шины, обновляя прогресс квестов."""
        pass

# --- Планировщик ---

class TimedAction:
    action_id: str
    execute_at: float # Unix timestamp
    callback: Callable[[], None]

class ITimedActionScheduler(ABC):
    """Интерфейс высокопроизводительного планировщика для управления таймерами."""

    @abstractmethod
    def schedule(self, delay_seconds: float, callback: Callable) -> str:
        """Планирует выполнение действия через `delay_seconds`."""
        pass

    @abstractmethod
    def cancel(self, action_id: str) -> None:
        """Отменяет запланированное действие."""
        pass

    @abstractmethod
    def run(self) -> None:
        """Основной цикл планировщика, который постоянно проверяет и выполняет задачи."""
        pass
