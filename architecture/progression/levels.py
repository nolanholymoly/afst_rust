# architecture/progression/levels.py
from typing import List, Dict, Any

class LevelUnlocks:
    """Структура, описывающая все, что открывается на данном уровне."""
    def __init__(self, unlocked_plant_ids: List[int] = None, unlocked_animal_ids: List[int] = None, unlocked_building_ids: List[int] = None, farm_expansion_size: tuple = None, ...):
        # ...
        pass

class LevelData:
    """Полное определение одного уровня."""
    def __init__(self, level: int, exp_required: int, unlocks: LevelUnlocks, currency_reward: Dict[str, int]):
        # ...
        pass

LEVEL_CURVE: Dict[int, LevelData] = {}

# --- Уровни 1-10: Введение в игру ---

LEVEL_CURVE[1] = LevelData(1, 0, LevelUnlocks(unlocked_plant_ids=[1001]), {})
LEVEL_CURVE[2] = LevelData(2, 100, LevelUnlocks(unlocked_plant_ids=[1002]), {'coins': 50})
# ...
LEVEL_CURVE[5] = LevelData(5, 1000, LevelUnlocks(unlocked_animal_ids=[5001], farm_expansion_size=(8, 5)), {'coins': 250})
# ...

# --- Уровни 11-50: Развитие фермы ---
# ... здесь будут открываться новые животные, постройки, рецепты крафта ...

# --- Уровни 51-100: Продвинутые механики ---
LEVEL_CURVE[51] = LevelData(51, 1_000_000, LevelUnlocks(unlocked_feature="AUCTION_HOUSE"), {'gems': 10})
# ...

# --- Уровни 101-1000: Эндгейм и престиж ---
# ... здесь награды становятся все более значимыми, вплоть до уникальных декораций и титулов.

# --- Сервисный Интерфейс ---

class IProgressionService:
    def get_exp_for_level(self, level: int) -> int:
        """Возвращает опыт, необходимый для достижения уровня."""
        pass

    def get_unlocks_for_level(self, level: int) -> LevelUnlocks:
        """Возвращает все, что открывается на данном уровне."""
        pass

    def add_experience(self, user_id: int, exp: int) -> List[dict]:
        """Добавляет опыт игроку и возвращает список событий (например, level-up)."""
        pass
