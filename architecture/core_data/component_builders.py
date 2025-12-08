
from typing import Dict, Any, Callable
from .enums import GrowthStage

# --- Concrete Component Implementations ---
# These are the actual classes that implement the logic for the interfaces
# defined in components.py. In a real engine, these would be much more
# complex, interacting with game systems.

class GrowableComponent:
    def __init__(self, definition):
        self.stages = definition.growth_stages
        self.current_stage_index = 0
        self.progress = 0.0

    @property
    def current_stage(self) -> GrowthStage:
        return self.stages[self.current_stage_index].stage

    def update(self, delta_time: float):
        self.progress += delta_time
        # Logic to advance to next stage would go here
        print(f"  - Growing... progress: {self.progress}")

class HarvestableComponent:
    def __init__(self, definition):
        self.yield_data = definition.harvest_definition.resources
        self.is_ready = False # This would be set by the GrowableComponent

    def harvest(self):
        print(f"  - Harvesting {self.yield_data}")
        return self.yield_data

class WaterableComponent:
    def __init__(self, definition):
        self.water_level = 0.5
        self.optimal_range = definition.environmental_dependency.light_range # Example linkage

    def water(self, amount: float):
        self.water_level = min(1.0, self.water_level + amount)
        print(f"  - Water level is now {self.water_level}")

class ProducibleComponent:
    def __init__(self, definition):
        self.resource = definition.production.resource
        self.progress = 0.0
        self.cycle_time = definition.production.production_cycle_time

    def update(self, delta_time: float):
        self.progress += delta_time
        # Logic to check if production is complete
        print(f"  - Producing {self.resource}... progress: {self.progress / self.cycle_time:.2f}")

class FeedableComponent:
    def __init__(self, definition):
        self.hunger = 0.1
        self.diet = definition.behavior.diet

    def feed(self, food_type):
        if food_type in self.diet:
            self.hunger = max(0.0, self.hunger - 0.5)
            print(f"  - Fed with {food_type}. Hunger is now {self.hunger}")
            return True
        return False

# --- Builder Functions ---
# Each function knows how to create and configure one type of component.

def build_growable(definition: Any) -> GrowableComponent:
    """Builds a GrowableComponent from a unit definition."""
    return GrowableComponent(definition)

def build_harvestable(definition: Any) -> HarvestableComponent:
    """Builds a HarvestableComponent from a unit definition."""
    return HarvestableComponent(definition)

def build_waterable(definition: Any) -> WaterableComponent:
    """Builds a WaterableComponent from a unit definition."""
    return WaterableComponent(definition)

def build_producible(definition: Any) -> ProducibleComponent:
    """Builds a ProducibleComponent from a unit definition."""
    return ProducibleComponent(definition)

def build_feedable(definition: Any) -> FeedableComponent:
    """Builds a FeedableComponent from a unit definition."""
    return FeedableComponent(definition)


# --- Master Builder Dictionary ---
# The UnitFactory will be initialized with this dictionary. It maps the
# abstract interface name to the concrete builder function.

COMPONENT_BUILDERS: Dict[str, Callable[[Any], Any]] = {
    "IGrowable": build_growable,
    "IHarvestable": build_harvestable,
    "IWaterable": build_waterable,
    "IProducible": build_producible,
    "IFeedable": build_feedable,
    # Add other builders here as they are implemented
    # e.g., "IStealable": build_stealable,
}
