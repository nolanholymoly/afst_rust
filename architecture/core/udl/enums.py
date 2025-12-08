# architecture/core/udl/enums.py
from enum import Enum, auto

class UnitType(Enum):
    PLANT = auto()
    ANIMAL = auto()
    BUILDING = auto()
    DECORATION = auto()
    TOOL = auto()

class CurrencyType(Enum):
    COINS = auto()
    GEMS = auto()
    FRIENDSHIP_POINTS = auto()

class AssetType(Enum):
    SPRITE_SEED = auto()
    SPRITE_GROWTH_STAGE_1 = auto()
    SPRITE_GROWTH_STAGE_2 = auto()
    SPRITE_GROWN = auto()
    SPRITE_WITHERED = auto()
    SPRITE_PEST_INFESTED = auto()
    SOUND_ON_PLANT = auto()
    SOUND_ON_HARVEST = auto()
    SOUND_ON_WITHER = auto()
    # ... и еще 200+ типов ассетов

class GrowthCondition(Enum):
    NEEDS_WATER = auto()
    NEEDS_SUNLIGHT = auto()
    NEEDS_FERTILIZER = auto()

class WeatherType(Enum):
    SUNNY = auto()
    RAINY = auto()
    DROUGHT = auto()
    PEST_SWARM = auto()

class PestType(Enum):
    GREENFLY = auto()
    CATERPILLAR = auto()
    LOCUST = auto()
    # ... и еще 50+ типов вредителей

class SoilType(Enum):
    NORMAL = auto()
    FERTILE = auto()
    ARID = auto()

class Rarity(Enum):
    COMMON = auto()
    UNCOMMON = auto()
    RARE = auto()
    EPIC = auto()
    LEGENDARY = auto()

class BuildingFunction(Enum):
    HOUSING = auto()
    PRODUCTION = auto()
    STORAGE = auto()
    CRAFTING = auto()
    DEFENSE = auto()

class AnimalFoodType(Enum):
    GRAIN = auto()
    VEGETABLE = auto()
    FRUIT = auto()
    PREMIUM_FEED = auto()

class ToolType(Enum):
    HOE = auto()
    WATERING_CAN = auto()
    PESTICIDE_SPRAYER = auto()
    PICKAXE = auto()

# ... и так далее, сотни других Enums для всех аспектов игры.
# Например, EventType, QuestType, AchievementCategory, и т.д.
