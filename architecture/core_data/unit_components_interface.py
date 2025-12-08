# architecture/core_data/unit_components_interface.py
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Tuple

# --- Базовые Компоненты ---

class IPlaceable(ABC):
    """Компонент: Юнит можно разместить на ферме."""
    grid_size: Tuple[int, int]  # (width, height)

class IBuyable(ABC):
    """Компонент: Юнит можно купить."""
    price: Dict[str, int]  # {'coins': 100, 'gems': 5}
    required_level: int

class ISellable(ABC):
    """Компонент: Юнит или его продукцию можно продать."""
    sell_price: Dict[str, int]

class IExperienceRewarder(ABC):
    """Компонент: Юнит дает опыт при выполнении действия."""
    experience_reward: int

class IAssetHolder(ABC):
    """Компонент: Юнит имеет визуальные и звуковые ассеты."""
    image_assets: Dict[str, str]  # {'initial': 'path/to/img.png', 'grown': 'path/to/grown.png'}
    sound_assets: Dict[str, str]  # {'on_harvest': 'path/to/sound.mp3'}

# --- Компоненты для Растений ---

class IGrowable(ABC):
    """Компонент: Юнит может расти."""
    growth_stages: List[int]  # Время в секундах для каждой стадии
    total_growth_time: int

class IWitherable(ABC):
    """Компонент: Юнит может увянуть, если не собрать вовремя."""
    time_to_wither: int  # Время в секундах после созревания

class IWaterable(ABC):
    """Компонент: Юнит нужно поливать."""
    water_dependency_factor: float # Коэффициент замедления роста без полива

class IPestAfflictable(ABC):
    """Компонент: Юнит может быть атакован вредителями."""
    pest_chance: float # Шанс появления вредителя в % за цикл

# --- Компоненты для Животных и Построек ---

class IProducable(ABC):
    """Компонент: Юнит производит продукцию."""
    production_cycle_time: int
    product_item_id: int
    product_quantity: int

class IFeedable(ABC):
    """Компонент: Юнит нужно кормить для производства."""
    required_food_item_id: int
    food_consumption_per_cycle: int

class IStealable(ABC):
    """Компонент: Продукцию юнита можно украсть."""
    steal_chance: float
    steal_quantity: int
    max_steals_per_cycle: int

class IGuardable(ABC):
    """Компонент: Продукция юнита может быть защищена (например, собакой)."""
    guard_effectiveness: float # % снижения шанса воровства

# --- Компоненты для Декора и Специальных Юнитов ---

class IAestheticProvider(ABC):
    """Компонент: Декоративный юнит, дающий "обаяние" или другой бонус."""
    aesthetic_score: int

class IRadiusEffectProvider(ABC):
    """Компонент: Юнит дает бонус в определенном радиусе (например, пугало)."""
    effect_radius: int
    effect_type: str
    effect_strength: float

# --- Компоненты для Шахт и Путешествий ---

class IMineable(ABC):
    """Компонент: Юнит можно добывать (для ресурсов в шахте)."""
    resource_item_id: int
    base_yield: int
    required_tool_type: str
    durability_cost: int
