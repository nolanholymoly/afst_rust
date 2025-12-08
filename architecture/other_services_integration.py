# architecture/other_services_integration.py
from abc import ABC, abstractmethod
from typing import List, Dict, Any
from .core_data.game_units_definitions import BaseUnit
from .game-logic.game_engine_interfaces import IGameEventBus

# --- UserService Integration ---

class IUserService(ABC):
    # ... (все предыдущие методы)

    @abstractmethod
    def add_experience(self, user_id: int, exp_points: int) -> None:
        """Добавляет опыт и проверяет, не произошел ли level up.
        Если да - публикует 'OnLevelUpEvent' в шину событий."""
        pass

class UserService:
    def __init__(self, event_bus: IGameEventBus):
        self.event_bus = event_bus

    def add_experience(self, user_id, exp_points):
        # ... (логика добавления опыта)
        # if level_up:
        #     self.event_bus.publish(GameEvent('OnLevelUpEvent', {'user_id': user_id, 'new_level': ...}))
        pass

# --- SocialService Integration ---

class ISocialService(ABC):
    # ...

    @abstractmethod
    def on_level_up(self, event: 'GameEvent') -> None:
        """Обработчик события: обновляет ранг пользователя в лидерборде уровней."""
        pass

    @abstractmethod
    def on_harvest_special_item(self, event: 'GameEvent') -> None:
        """Обработчик события: публикует новость в ленту друзей."""
        pass

class SocialService:
    def __init__(self, event_bus: IGameEventBus):
        event_bus.subscribe('OnLevelUpEvent', self.on_level_up)
        event_bus.subscribe('OnHarvestEvent', self.on_harvest_special_item)
    # ...

# --- AdminService Integration ---

class IAdminService(ABC):
    # ...

    @abstractmethod
    def grant_unit_to_user(self, user_id: int, unit_id: int, quantity: int) -> bool:
        """Выдает любой юнит пользователю, используя CoreData для получения информации о нем."""
        pass

    @abstractmethod
    def trigger_global_event(self, event_type: str, multiplier: float, duration_hours: int) -> None:
        """Запускает глобальное событие (например, x2 опыт на 24 часа)."""
        pass
