# architecture/core_data/game_units_definitions.py
from .unit_components_interface import *
from typing import final

# --- Базовые Абстрактные Классы Юнитов ---

class BaseUnit(IPlaceable, IBuyable, ISellable, IAssetHolder, ABC):
    """Абстрактный базовый класс для всех игровых юнитов."""
    unit_id: int
    name: str
    description: str

# --- Юниты Растений ---

@final
class PlantUnit(BaseUnit, IGrowable, IWitherable, IWaterable, IPestAfflictable, IExperienceRewarder):
    """Класс, представляющий собой данные о растении."""
    def __init__(self, unit_id, name, description, grid_size, price, sell_price, experience_reward, image_assets, sound_assets, growth_stages, time_to_wither, water_dependency_factor, pest_chance):
        self.unit_id, self.name, self.description = unit_id, name, description
        self.grid_size, self.price, self.sell_price = grid_size, price, sell_price
        self.experience_reward, self.image_assets, self.sound_assets = experience_reward, image_assets, sound_assets
        self.growth_stages, self.time_to_wither = growth_stages, time_to_wither
        self.water_dependency_factor, self.pest_chance = water_dependency_factor, pest_chance
        self.total_growth_time = sum(growth_stages)

# --- Юниты Животных ---

@final
class AnimalUnit(BaseUnit, IProducable, IFeedable, IStealable, IGuardable, IExperienceRewarder):
    """Класс, представляющий собой данные о животном."""
    def __init__(self, unit_id, name, description, grid_size, price, sell_price, experience_reward, image_assets, sound_assets, production_cycle_time, product_item_id, product_quantity, required_food_item_id, food_consumption_per_cycle, steal_chance, steal_quantity, max_steals_per_cycle, guard_effectiveness):
        # ... (инициализация всех полей) ...
        pass

# --- ГЛОБАЛЬНЫЙ КАТАЛОГ ВСЕХ ИГРОВЫХ ЮНИТОВ ---

GAME_UNITS_CATALOG: Dict[int, BaseUnit] = {}

# --- Определение Растений (Более 1000 строк определений) ---

# Картошка
GAME_UNITS_CATALOG[101] = PlantUnit(
    unit_id=101, name="Картофель", description="Простой и надежный.",
    grid_size=(1, 1), price={'coins': 10}, sell_price={'coins': 25},
    experience_reward=5,
    image_assets={'seed': '/assets/plants/potato_seed.png', 'stage1': '/assets/plants/potato_s1.png', 'grown': '/assets/plants/potato_grown.png'},
    sound_assets={'harvest': '/assets/sounds/harvest_potato.ogg'},
    growth_stages=[60, 120, 180],  # 3 стадии по 1, 2, 3 минуты
    time_to_wither=3600, water_dependency_factor=0.5, pest_chance=2.0
)

# Репа
GAME_UNITS_CATALOG[102] = PlantUnit(
    unit_id=102, name="Репа", description="Быстро растет, но приносит мало.",
    grid_size=(1, 1), price={'coins': 5}, sell_price={'coins': 12},
    experience_reward=2,
    image_assets={'seed': '/assets/plants/turnip_seed.png', 'grown': '/assets/plants/turnip_grown.png'},
    sound_assets={'harvest': '/assets/sounds/harvest_generic.ogg'},
    growth_stages=[30, 60], time_to_wither=1800, water_dependency_factor=0.3, pest_chance=1.0
)
# ... и так далее для сотен других растений (морковь, лимоны, вишня, драконий глаз...)

# --- Определение Животных (Более 1000 строк определений) ---

# Курица
# GAME_UNITS_CATALOG[201] = AnimalUnit(...)

# Свинья
# GAME_UNITS_CATALOG[202] = AnimalUnit(...)

# ... и так далее для десятков других животных (корова, осел, коза, страус...)

# --- Определение Построек ---
# ...

# --- Определение Декора ---
# ...
