
from dataclasses import dataclass, field
from typing import List, Dict, Tuple, Any
from .enums import Rarity, ResourceType, BuildingType

@dataclass
class UpgradeLevelDefinition:
    """Defines the properties of a single upgrade level for a building."""
    level: int
    cost: Dict[ResourceType, int]
    construction_time: int  # in seconds
    capacity: int # e.g., number of animal slots, storage space
    player_level_required: int
    model_asset: str # Path to the 3D model for this level

@dataclass
class FunctionalityDefinition:
    """Defines the specific function of a building."""
    building_type: BuildingType
    # For processing buildings, this defines the conversion recipe
    processing_recipe: Dict[str, Any] = field(default_factory=dict) # e.g., {'input': (ResourceType.WOOL, 2), 'output': (ResourceType.FABRIC, 1), 'time': 600}
    # For storage buildings, this defines what can be stored
    storage_filter: List[ResourceType] = field(default_factory=list)

@dataclass
class BuildingDefinition:
    """A complete, static definition of a building unit."""
    unit_type: str # e.g., "COOP_LVL1" is an instance, "COOP" is the base type
    name: str
    description: str
    rarity: Rarity
    components: List[str] # e.g., ['IUpgradeable', 'IDamageable']
    upgrade_levels: Dict[int, UpgradeLevelDefinition]
    functionality: FunctionalityDefinition

# --- The Grand Building Database ---
BUILDINGS_DATA: Dict[str, BuildingDefinition] = {
    "COOP": BuildingDefinition(
        unit_type="COOP",
        name="Coop",
        description="A simple shelter for your chickens and other small birds.",
        rarity=Rarity.COMMON,
        components=["IUpgradeable", "IDamageable", "ISocial"],
        functionality=FunctionalityDefinition(
            building_type=BuildingType.COOP,
        ),
        upgrade_levels={
            1: UpgradeLevelDefinition(
                level=1,
                cost={ResourceType.WOOD: 50, ResourceType.STONE: 10},
                construction_time=600,
                capacity=5,
                player_level_required=2,
                model_asset="models/coop_lvl1.obj"
            ),
            2: UpgradeLevelDefinition(
                level=2,
                cost={ResourceType.WOOD: 200, ResourceType.STONE: 50},
                construction_time=3600,
                capacity=10,
                player_level_required=10,
                model_asset="models/coop_lvl2.obj"
            )
        }
    ),
    "BARN": BuildingDefinition(
        unit_type="BARN",
        name="Barn",
        description="A large building to house your livestock, like cows and sheep.",
        rarity=Rarity.UNCOMMON,
        components=["IUpgradeable", "IDamageable"],
        functionality=FunctionalityDefinition(
            building_type=BuildingType.BARN,
        ),
        upgrade_levels={
            1: UpgradeLevelDefinition(
                level=1,
                cost={ResourceType.WOOD: 200, ResourceType.STONE: 100},
                construction_time=7200,
                capacity=8, # Space is measured in slots, cows might take 4
                player_level_required=8,
                model_asset="models/barn_lvl1.obj"
            ),
            2: UpgradeLevelDefinition(
                level=2,
                cost={ResourceType.WOOD: 800, ResourceType.ORE: 50},
                construction_time=28800,
                capacity=16,
                player_level_required=20,
                model_asset="models/barn_lvl2.obj"
            ),
            3: UpgradeLevelDefinition(
                level=3,
                cost={ResourceType.WOOD: 2000, ResourceType.ORE: 200, ResourceType.ESSENCE: 5},
                construction_time=86400,
                capacity=30,
                player_level_required=40,
                model_asset="models/barn_lvl3.obj"
            )
        }
    ),
    "SILO": BuildingDefinition(
        unit_type="SILO",
        name="Silo",
        description="Stores animal feed to automatically keep your animals fed.",
        rarity=Rarity.RARE,
        components=["IUpgradeable"],
        functionality=FunctionalityDefinition(
            building_type=BuildingType.SILO,
            storage_filter=[ResourceType.VEGETABLE, ResourceType.FRUIT]
        ),
        upgrade_levels={
            1: UpgradeLevelDefinition(
                level=1,
                cost={ResourceType.STONE: 100, ResourceType.WOOD: 20},
                construction_time=1800,
                capacity=100, # Stores 100 units of feed
                player_level_required=12,
                model_asset="models/silo_lvl1.obj"
            )
        }
    ),
    "WEAVERS_LOOM": BuildingDefinition(
        unit_type="WEAVERS_LOOM",
        name="Weaver's Loom",
        description="Processes raw wool into fine fabric.",
        rarity=Rarity.EPIC,
        components=["IDamageable"], # Can break down and need repair
        functionality=FunctionalityDefinition(
            building_type=BuildingType.FACTORY,
            processing_recipe={
                'input': (ResourceType.WOOL, 2),
                'output': (ResourceType.FABRIC, 1),
                'time': 900
            }
        ),
        upgrade_levels={
            1: UpgradeLevelDefinition(
                level=1,
                cost={ResourceType.WOOD: 500, ResourceType.ORE: 100},
                construction_time=10800,
                capacity=1, # Can only process one thing at a time
                player_level_required=25,
                model_asset="models/loom_lvl1.obj"
            )
        }
    )
}
