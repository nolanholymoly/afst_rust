
from dataclasses import dataclass, field
from typing import List, Dict, Tuple
from .enums import Rarity, Quality, ResourceType, AnimalState

@dataclass
class ProductionDefinition:
    """Defines the resource production capabilities of an animal."""
    resource: ResourceType
    min_quantity: int
    max_quantity: int
    production_cycle_time: int  # in seconds
    base_quality: Quality = Quality.NORMAL
    required_food: ResourceType = ResourceType.VEGETABLE
    food_consumed: int = 1
    happiness_modifier: float = 1.2 # Production bonus when happiness is max

@dataclass
class BehaviorDefinition:
    """Defines the AI and state transitions for an animal."""
    states: Dict[AnimalState, float] # e.g., {AnimalState.IDLE: 0.6, AnimalState.ROAMING: 0.4}
    diet: List[ResourceType] # List of foods the animal will eat
    day_cycle_active: Tuple[int, int] # Hours of the day the animal is active (e.g., 6, 20)
    social_needs: int = 5 # Arbitrary value for how much interaction it needs

@dataclass
class BreedingDefinition:
    """Defines the breeding mechanics for an animal."""
    is_breedable: bool
    requires_mate: bool
    offspring_unit_type: str
    gestation_period: int # in seconds
    success_chance: float # 0.0 to 1.0
    happiness_threshold: float = 0.8 # Minimum happiness to breed

@dataclass
class HabitatDefinition:
    """Defines the living requirements for an animal."""
    required_building: str # e.g., 'COOP_LVL1'
    space_required: int # How many "slots" it takes up in the building
    compatible_species: List[str] # unit_types of animals it can live with

@dataclass
class AnimalDefinition:
    """A complete, static definition of an animal unit."""
    unit_type: str
    name: str
    description: str
    rarity: Rarity
    buy_price: int
    sell_price: int
    player_level_required: int
    components: List[str] # e.g., ['IFeedable', 'IProducible', 'IStealable']
    production: ProductionDefinition
    behavior: BehaviorDefinition
    breeding: BreedingDefinition
    habitat: HabitatDefinition
    lifespan: int # in seconds, a very long time

# --- The Grand Animal Database ---
# This dictionary will hold thousands of animal definitions.
ANIMALS_DATA: Dict[str, AnimalDefinition] = {
    "CHICKEN": AnimalDefinition(
        unit_type="CHICKEN",
        name="Chicken",
        description="A common farm bird that lays delicious eggs.",
        rarity=Rarity.COMMON,
        buy_price=50,
        sell_price=20,
        player_level_required=2,
        components=["IFeedable", "IProducible", "IStealable"],
        lifespan=31536000, # 1 year in seconds
        production=ProductionDefinition(
            resource=ResourceType.EGG,
            min_quantity=1,
            max_quantity=2,
            production_cycle_time=3600, # 1 hour
        ),
        behavior=BehaviorDefinition(
            states={AnimalState.IDLE: 0.5, AnimalState.ROAMING: 0.4, AnimalState.EATING: 0.1},
            diet=[ResourceType.VEGETABLE],
            day_cycle_active=(7, 19),
            social_needs=3
        ),
        breeding=BreedingDefinition(
            is_breedable=True,
            requires_mate=True,
            offspring_unit_type="CHICKEN",
            gestation_period=86400, # 1 day
            success_chance=0.7,
        ),
        habitat=HabitatDefinition(
            required_building="COOP_LVL1",
            space_required=1,
            compatible_species=["CHICKEN", "DUCK"]
        )
    ),
    "COW": AnimalDefinition(
        unit_type="COW",
        name="Cow",
        description="A gentle giant that produces fresh milk.",
        rarity=Rarity.UNCOMMON,
        buy_price=250,
        sell_price=100,
        player_level_required=8,
        components=["IFeedable", "IProducible"],
        lifespan=63072000, # 2 years
        production=ProductionDefinition(
            resource=ResourceType.MILK,
            min_quantity=3,
            max_quantity=5,
            production_cycle_time=14400, # 4 hours
            food_consumed=3,
        ),
        behavior=BehaviorDefinition(
            states={AnimalState.IDLE: 0.6, AnimalState.EATING: 0.3, AnimalState.SLEEPING: 0.1},
            diet=[ResourceType.VEGETABLE],
            day_cycle_active=(6, 20),
            social_needs=5
        ),
        breeding=BreedingDefinition(
            is_breedable=True,
            requires_mate=True,
            offspring_unit_type="COW",
            gestation_period=259200, # 3 days
            success_chance=0.5,
        ),
        habitat=HabitatDefinition(
            required_building="BARN_LVL1",
            space_required=4,
            compatible_species=["COW", "GOAT", "SHEEP"]
        )
    ),
    "GOLDEN_GOOSE": AnimalDefinition(
        unit_type="GOLDEN_GOOSE",
        name="Golden Goose",
        description="An incredibly rare and magical goose that lays golden eggs. It's very picky.",
        rarity=Rarity.MYTHIC,
        buy_price=100000, # Or maybe only from a quest
        sell_price=50000,
        player_level_required=50,
        components=["IFeedable", "IProducible", "IDamageable"], # Can get sick from unhappiness
        lifespan=999999999,
        production=ProductionDefinition(
            resource=ResourceType.ESSENCE, # Represents a "Golden Egg"
            min_quantity=1,
            max_quantity=1,
            production_cycle_time=86400, # 1 day
            base_quality=Quality.EXCELLENT,
            required_food=ResourceType.FRUIT,
            food_consumed=5,
            happiness_modifier=2.0
        ),
        behavior=BehaviorDefinition(
            states={AnimalState.IDLE: 0.9, AnimalState.PRODUCING: 0.1},
            diet=[ResourceType.FRUIT, ResourceType.FLOWER], # Only eats the best food
            day_cycle_active=(0, 24),
            social_needs=10
        ),
        breeding=BreedingDefinition(
            is_breedable=False,
            requires_mate=False,
            offspring_unit_type="",
            gestation_period=0,
            success_chance=0.0
        ),
        habitat=HabitatDefinition(
            required_building="BARN_LVL3",
            space_required=10,
            compatible_species=[] # Must live alone
        )
    )
}
