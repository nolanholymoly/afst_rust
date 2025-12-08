# architecture/core/definitions/mining.py
from ..udl.unit_factory import UnitFactory
from ..udl.enums import *
from typing import List, Dict

# --- Определение Ресурсов Шахты ---

class MineVein:
    """Определение жилы с ресурсами, которая может встретиться в шахте."""
    def __init__(self, vein_id, name, item_id_yield, rarity, required_tool_level, durability_cost, ...):
        # ...
        pass

MINE_RESOURCES = {
    "COPPER_VEIN": MineVein(9001, "Медная жила", ...),
    "IRON_VEIN": MineVein(9002, "Железная жила", ...),
    "DIAMOND_KIMBERLITE": MineVein(9003, "Алмазный кимберлит", ...),
    # ... еще 50+ видов руд и ископаемых
}

# --- Определение Уровней Шахт ---

class MineLevelGenerationProfile:
    """Профиль для процедурной генерации одного уровня шахты."""
    def __init__(self, level_depth, name, music_track, ...):
        self.level_depth = level_depth
        self.name = name
        self.music_track = music_track
        self.possible_veins: Dict[MineVein, float] = {} # {Жила: шанс появления}
        self.hostile_creatures: List[str] = []
        self.traps: List[str] = []
        self.special_events: Dict[str, float] = {} # {'earthquake': 0.5, 'gold_rush': 1.0}

    def add_vein(self, vein: MineVein, spawn_chance: float) -> 'MineLevelGenerationProfile':
        self.possible_veins[vein] = spawn_chance
        return self

MINE_LEVEL_PROFILES = []

# Уровни 1-10: Медная шахта
for i in range(1, 11):
    profile = MineLevelGenerationProfile(i, f"Медные копи - Уровень {i}", "/music/mine_ambient_1.ogg") \
        .add_vein(MINE_RESOURCES["COPPER_VEIN"], 80.0) \
        .add_vein(MINE_RESOURCES["IRON_VEIN"], 5.0 * (i/10)) # Шанс железа растет с глубиной
    MINE_LEVEL_PROFILES.append(profile)

# Уровни 11-20: Заброшенные тоннели
# ... здесь будут другие руды, ловушки и враги

# --- Определение Инструментов ---

class MiningTool:
    def __init__(self, tool_id, name, tool_type, base_durability, efficiency, ...):
        # ...
        pass

MINING_TOOLS = {
    "WOODEN_PICKAXE": MiningTool(9501, "Деревянная кирка", ...),
    "STEEL_PICKAXE": MiningTool(9502, "Стальная кирка", ...),
    # ... еще 20+ инструментов
}

# --- Интерфейс для сервиса Шахт ---
class IMiningService:
    def generate_mine_level(self, user_id: int, depth: int) -> dict:
        """Генерирует уникальный уровень шахты для игрока на основе профиля."""
        pass

    def mine_vein(self, user_id: int, vein_instance_id: int, tool_id: int) -> dict:
        """Обрабатывает добычу из жилы, учитывая прочность инструмента и навыки игрока."""
        pass
