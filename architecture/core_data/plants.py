
from dataclasses import dataclass, field
from typing import List, Dict, Any, Tuple
from .enums import Rarity, Quality, ResourceType, Season, GrowthStage, MutationTrigger

@dataclass
class GrowthStageDefinition:
    """Defines the properties of a single growth stage for a plant."""
    stage: GrowthStage
    duration: int  # in seconds
    model_asset: str # Path to the 3D model for this stage
    required_level: int = 1 # Player level required to reach this stage

@dataclass
class HarvestDefinition:
    """Defines the output of harvesting a plant."""
    resources: List[Tuple[ResourceType, int, int]] # Type, min_quantity, max_quantity
    base_quality: Quality = Quality.NORMAL
    experience_gain: int = 10
    destroy_on_harvest: bool = True
    regrow_stage: GrowthStage = GrowthStage.SAPLING

@dataclass
class EnvironmentalDependency:
    """Defines how a plant is affected by its environment."""
    optimal_seasons: List[Season]
    optimal_soil: List[str]
    temperature_range: Tuple[int, int] # Min/Max optimal temperature
    light_range: Tuple[int, int] # Min/Max optimal light level
    growth_modifier: float = 1.5 # Multiplier when in optimal conditions

@dataclass
class MutationDefinition:
    """Defines a potential mutation for a plant."""
    trigger: MutationTrigger
    chance: float # 0.0 to 1.0
    new_unit_type: str # The unit_id of the plant it can mutate into

@dataclass
class PlantDefinition:
    """A complete, static definition of a plant unit."""
    unit_type: str
    name: str
    description: str
    rarity: Rarity
    buy_price: int
    sell_price: int
    player_level_required: int
    growth_stages: List[GrowthStageDefinition]
    harvest_definition: HarvestDefinition
    environmental_dependency: EnvironmentalDependency
    components: List[str] # List of component names to attach (e.g., 'IGrowable', 'IHarvestable')
    mutations: List[MutationDefinition] = field(default_factory=list)
    adjacent_effects: Dict[str, float] = field(default_factory=dict) # e.g., {'TOMATO': 1.1} boosts adjacent tomato growth

# --- The Grand Plant Database ---
# This dictionary will hold thousands of plant definitions.
# Here are a few examples to demonstrate the UDL's power.
PLANTS_DATA: Dict[str, PlantDefinition] = {
    "CARROT_SEED": PlantDefinition(
        unit_type="CARROT_SEED",
        name="Carrot",
        description="A simple, crunchy vegetable. A staple for any starting farmer.",
        rarity=Rarity.COMMON,
        buy_price=10,
        sell_price=18,
        player_level_required=1,
        components=["IGrowable", "IHarvestable", "IWaterable"],
        growth_stages=[
            GrowthStageDefinition(stage=GrowthStage.SEED, duration=60, model_asset="models/carrot_stage1.obj"),
            GrowthStageDefinition(stage=GrowthStage.SPROUT, duration=120, model_asset="models/carrot_stage2.obj"),
            GrowthStageDefinition(stage=GrowthStage.MATURE, duration=180, model_asset="models/carrot_stage3.obj"),
        ],
        harvest_definition=HarvestDefinition(
            resources=[(ResourceType.VEGETABLE, 1, 2)],
            experience_gain=5,
            destroy_on_harvest=True,
        ),
        environmental_dependency=EnvironmentalDependency(
            optimal_seasons=[Season.SPRING, Season.AUTUMN],
            optimal_soil=["LOAM", "SANDY"],
            temperature_range=(10, 25),
            light_range=(50, 80),
        )
    ),
    "TOMATO_SEED": PlantDefinition(
        unit_type="TOMATO_SEED",
        name="Tomato",
        description="A juicy fruit that keeps on giving. Can be harvested multiple times.",
        rarity=Rarity.COMMON,
        buy_price=25,
        sell_price=8, # Lower sell price per unit, but multiple harvests
        player_level_required=3,
        components=["IGrowable", "IHarvestable", "IWaterable", "ISocial"],
        growth_stages=[
            GrowthStageDefinition(stage=GrowthStage.SEED, duration=60, model_asset="models/tomato_stage1.obj"),
            GrowthStageDefinition(stage=GrowthStage.SPROUT, duration=180, model_asset="models/tomato_stage2.obj"),
            GrowthStageDefinition(stage=GrowthStage.FLOWERING, duration=240, model_asset="models/tomato_stage3.obj"),
            GrowthStageDefinition(stage=GrowthStage.FRUITING, duration=300, model_asset="models/tomato_stage4.obj"),
        ],
        harvest_definition=HarvestDefinition(
            resources=[(ResourceType.FRUIT, 3, 5)],
            experience_gain=8,
            destroy_on_harvest=False, # It regrows!
            regrow_stage=GrowthStage.FLOWERING
        ),
        environmental_dependency=EnvironmentalDependency(
            optimal_seasons=[Season.SUMMER],
            optimal_soil=["LOAM"],
            temperature_range=(20, 30),
            light_range=(60, 90),
        ),
        adjacent_effects={"CARROT_SEED": 1.1} # Boosts carrots next to it
    ),
    "MOONPETAL_SEED": PlantDefinition(
        unit_type="MOONPETAL_SEED",
        name="Moonpetal",
        description="A rare flower that only blooms under the light of a full moon... or a magical anomaly.",
        rarity=Rarity.RARE,
        buy_price=150,
        sell_price=500,
        player_level_required=15,
        components=["IGrowable", "IHarvestable", "IWaterable"],
        growth_stages=[
            GrowthStageDefinition(stage=GrowthStage.SEED, duration=600, model_asset="models/moonpetal_stage1.obj"),
            GrowthStageDefinition(stage=GrowthStage.SAPLING, duration=1200, model_asset="models/moonpetal_stage2.obj"),
            GrowthStageDefinition(stage=GrowthStage.FLOWERING, duration=2, model_asset="models/moonpetal_stage3.obj"), # Only blooms for a short time
        ],
        harvest_definition=HarvestDefinition(
            resources=[(ResourceType.FLOWER, 1, 1)],
            base_quality=Quality.GOOD,
            experience_gain=100,
        ),
        environmental_dependency=EnvironmentalDependency(
            optimal_seasons=[Season.WINTER], # Must be planted in a greenhouse
            optimal_soil=["ENRICHED"],
            temperature_range=(-5, 5),
            light_range=(5, 15), # Only grows in low light
        ),
    ),
    "GLIMMERROOT_SEED": PlantDefinition(
        unit_type="GLIMMERROOT_SEED",
        name="Glimmer-root",
        description="A mundane-looking root that has a strange affinity for magical energy.",
        rarity=Rarity.EPIC,
        buy_price=500,
        sell_price=100, # Base sell price is low
        player_level_required=25,
        components=["IGrowable", "IHarvestable", "IWaterable", "IMutable"],
        growth_stages=[
            GrowthStageDefinition(stage=GrowthStage.SEED, duration=1800, model_asset="models/glimmerroot_stage1.obj"),
            GrowthStageDefinition(stage=GrowthStage.MATURE, duration=3600, model_asset="models/glimmerroot_stage2.obj"),
        ],
        harvest_definition=HarvestDefinition(
            resources=[(ResourceType.VEGETABLE, 1, 1)],
            base_quality=Quality.POOR,
            experience_gain=50,
        ),
        environmental_dependency=EnvironmentalDependency(
            optimal_seasons=[], # Doesn't care about season
            optimal_soil=["PEAT", "SILT"],
            temperature_range=(0, 100), # Very resilient
            light_range=(0, 100),
        ),
        mutations=[
            MutationDefinition(
                trigger=MutationTrigger.MAGICAL_ANOMALY,
                chance=0.1,
                new_unit_type="CRYSTAL_LEAF_SEED" # Mutates into a valuable crystal plant
            ),
            MutationDefinition(
                trigger=MutationTrigger.ADJACENT_PLANT_EFFECT,
                chance=0.05,
                new_unit_type="SUNSTONE_FRUIT_SEED" # Mutates if next to a Moonpetal
            )
        ]
    )
}
