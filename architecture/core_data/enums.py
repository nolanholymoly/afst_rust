
from enum import Enum, auto

class Rarity(Enum):
    COMMON = auto()
    UNCOMMON = auto()
    RARE = auto()
    EPIC = auto()
    LEGENDARY = auto()
    MYTHIC = auto()

class Quality(Enum):
    POOR = auto()
    NORMAL = auto()
    GOOD = auto()
    EXCELLENT = auto()
    MASTERPIECE = auto()

class Biome(Enum):
    GRASSLAND = auto()
    FOREST = auto()
    DESERT = auto()
    TUNDRA = auto()
    SWAMP = auto()
    VOLCANIC = auto()
    MAGICAL = auto()

class Weather(Enum):
    CLEAR = auto()
    RAIN = auto()
    HEAVY_RAIN = auto()
    STORM = auto()
    SNOW = auto()
    BLIZZARD = auto()
    FOG = auto()
    METEOR_SHOWER = auto()

class Season(Enum):
    SPRING = auto()
    SUMMER = auto()
    AUTUMN = auto()
    WINTER = auto()

class SoilType(Enum):
    SANDY = auto()
    CLAY = auto()
    SILT = auto()
    LOAM = auto()
    PEAT = auto()
    CHALK = auto()
    ENRICHED = auto()

class GrowthStage(Enum):
    SEED = auto()
    SPROUT = auto()
    SAPLING = auto()
    MATURE = auto()
    FLOWERING = auto()
    FRUITING = auto()
    WITHERED = auto()
    DEAD = auto()

class PlantHealth(Enum):
    HEALTHY = auto()
    THIRSTY = auto()
    STARVING = auto()
    DISEASED = auto()
    INFESTED = auto()

class AnimalState(Enum):
    IDLE = auto()
    EATING = auto()
    SLEEPING = auto()
    ROAMING = auto()
    MATING = auto()
    PRODUCING = auto()
    SICK = auto()
    DEAD = auto()

class ResourceType(Enum):
    VEGETABLE = auto()
    FRUIT = auto()
    FLOWER = auto()
    WOOD = auto()
    STONE = auto()
    ORE = auto()
    ESSENCE = auto()
    MILK = auto()
    EGG = auto()
    WOOL = auto()
    FABRIC = auto()

class ItemCategory(Enum):
    SEED = auto()
    TOOL = auto()
    CONSUMABLE = auto()
    DECORATION = auto()
    BUILDING_MATERIAL = auto()
    TREASURE = auto()

class CurrencyType(Enum):
    GOLD = auto()
    GEMS = auto()
    SOCIAL_POINTS = auto()
    EVENT_TICKETS = auto()

class BuildingType(Enum):
    BARN = auto()
    COOP = auto()
    SHED = auto()
    GREENHOUSE = auto()
    SILO = auto()
    WELL = auto()
    FACTORY = auto()

class TaskType(Enum):
    HARVEST = auto()
    PLANT = auto()
    WATER = auto()
    FEED = auto()
    COLLECT = auto()
    BUILD = auto()
    CRAFT = auto()
    TRADE = auto()

class BuffType(Enum):
    GROWTH_SPEED = auto()
    YIELD_INCREASE = auto()
    QUALITY_IMPROVEMENT = auto()
    DISEASE_RESISTANCE = auto()
    PEST_RESISTANCE = auto()
    PRODUCTION_SPEED = auto()

class DebuffType(Enum):
    GROWTH_STUNT = auto()
    YIELD_DECREASE = auto()
    DISEASE = auto()
    PEST_INFESTATION = auto()
    PRODUCTION_HALT = auto()

class MutationTrigger(Enum):
    WEATHER_EVENT = auto()
    RARE_ITEM_USE = auto()
    ADJACENT_PLANT_EFFECT = auto()
    RANDOM_CHANCE = auto()
    MAGICAL_ANOMALY = auto()

class MutationType(Enum):
    CROSSBREED = auto()
    COLOR_CHANGE = auto()
    SIZE_INCREASE = auto()
    YIELD_TYPE_CHANGE = auto()
    MAGICAL_PROPERTY_ACQUIRED = auto()

class TheftRisk(Enum):
    NONE = auto()
    LOW = auto()
    MEDIUM = auto()
    HIGH = auto()
    GUARANTEED = auto()

class LoanStatus(Enum):
    NONE = auto()
    ACTIVE = auto()
    PAID_OFF = auto()
    DEFAULTED = auto()
    OVERDUE = auto()
    REFINANCED = auto()
    FORGIVEN = auto()

class MineTravelStatus(Enum):
    AT_ENTRANCE = auto()
    DESCENDING = auto()
    EXPLORING_LEVEL = auto()
    ASCENDING = auto()
    TRAPPED = auto()
    ESCAPED = auto()
    ENCOUNTER = auto()
    RESTING = auto()

class LightLevel(Enum):
    PITCH_BLACK = auto()
    VERY_DARK = auto()
    DARK = auto()
    DIM = auto()
    NORMAL = auto()
    BRIGHT = auto()
    BLINDING = auto()

class Temperature(Enum):
    FREEZING = auto()
    COLD = auto()
    COOL = auto()
    MILD = auto()
    WARM = auto()
    HOT = auto()
    SCALDING = auto()

class WindLevel(Enum):
    CALM = auto()
    BREEZE = auto()
    WINDY = auto()
    GALE = auto()
    HURRICANE = auto()

class SocialInteraction(Enum):
    VISIT_FARM = auto()
    WATER_PLANT = auto()
    FEED_ANIMAL = auto()
    SEND_GIFT = auto()
    STEAL_CROP = auto()
    LEAVE_MESSAGE = auto()

class QuestType(Enum):
    TUTORIAL = auto()
    MAIN_STORY = auto()
    SIDE_QUEST = auto()
    DAILY = auto()
    WEEKLY = auto()
    EVENT = auto()
    ACHIEVEMENT = auto()

class NotificationUrgency(Enum):
    LOW = auto()
    MEDIUM = auto()
    HIGH = auto()
    CRITICAL = auto()
