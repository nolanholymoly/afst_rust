# architecture/progression/achievements.py
from typing import List, Dict, Any

class AchievementCondition:
    """Условие для выполнения достижения (слушает события из GameEventBus)."""
    def __init__(self, event_type: str, property_to_track: str, target_value: int):
        # event_type='OnHarvest', property_to_track='plant_id', target_value=1001 (картофель)
        pass

class AchievementData:
    """Полное определение одного достижения."""
    def __init__(self, achievement_id: int, name: str, description: str, conditions: List[AchievementCondition], rewards: Dict[str, Any], ...):
        # ...
        pass

ACHIEVEMENTS_CATALOG: Dict[int, AchievementData] = {}

# --- Достижения Фермерства ---
ACHIEVEMENTS_CATALOG[1] = AchievementData(
    achievement_id=1, name="Картофельный магнат I",
    description="Собрать 100 картофелин.",
    conditions=[AchievementCondition("OnHarvest", "plant_id", 1001)],
    rewards={'experience': 100, 'title': 'Начинающий фермер'}
)
# ... еще десятки достижений по каждому растению ...

# --- Достижения Богатства ---
ACHIEVEMENTS_CATALOG[101] = AchievementData(
    achievement_id=101, name="Миллионер",
    description="Заработать 1,000,000 монет.",
    conditions=[AchievementCondition("OnCurrencyChange", "total_earned.coins", 1_000_000)],
    rewards={'gems': 50}
)
# ...

# --- Социальные Достижения ---
ACHIEVEMENTS_CATALOG[201] = AchievementData(
    achievement_id=201, name="Душа компании",
    description="Помочь друзьям 1000 раз.",
    conditions=[AchievementCondition("OnFriendHelped", "count", 1000)],
    rewards={'item': 9999} # Уникальный декор
)
# ...

# --- Интерфейс Сервиса Достижений ---
class IAchievementService:
    def process_event(self, user_id: int, event: dict) -> List[int]:
        """Обрабатывает игровое событие и обновляет прогресс достижений.
        Возвращает список ID разблокированных достижений."""
        pass

    def get_user_achievements(self, user_id: int) -> dict:
        """Получает прогресс всех достижений для игрока."""
        pass
