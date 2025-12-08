# architecture/economy/theft.py
from abc import ABC, abstractmethod
from typing import List, Dict

class TheftAttemptResult:
    success: bool
    thief_skill_level: int
    victim_defense_level: int
    guard_dog_modifier: float
    time_of_day_modifier: float
    final_success_chance: float
    stolen_items: Dict[int, int]
    reputation_change: int

class ITheftService(ABC):
    """Сервис, управляющий механикой воровства."""

    @abstractmethod
    def calculate_theft_chance(self, thief_id: int, victim_id: int) -> float:
        """Рассчитывает шанс успеха кражи, учитывая все факторы."""
        pass

    @abstractmethod
    def attempt_theft(self, thief_id: int, victim_id: int, target_item_id: int) -> TheftAttemptResult:
        """Выполняет попытку кражи."""
        pass

    @abstractmethod
    def get_player_reputation(self, user_id: int) -> int:
        """Получает репутацию игрока (от -100 "Вор" до 100 "Защитник")."""
        pass

    @abstractmethod
    def place_bounty(self, user_id: int, target_thief_id: int, amount: int) -> None:
        """Назначает награду за голову известного вора."""
        pass
