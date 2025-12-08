# genesis_engine/models.py

import uuid
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Dict, Any, Type, List, NewType

from genesis_engine.ecs.interfaces import (
    IComponent, IGrowthComponent, IProductionComponent,
    IConsumptionComponent, IProtectionComponent, IVisualStateComponent,
    ISoundEmitterComponent, IUpgradableComponent, ITradableComponent,
    IStealableComponent, IDecayComponent, ILifecycleComponent
)

# --- Type Aliases for clarity ---
ComponentId = NewType('ComponentId', str)
EntityId = NewType('EntityId', str)
BlueprintId = NewType('BlueprintId', str)
ComponentDict = Dict[Type['Component'], 'Component']


# --- Enumerations for game properties ---

class Rarity(Enum):
    """Represents the rarity of an entity."""
    COMMON = auto()
    UNCOMMON = auto()
    RARE = auto()
    EPIC = auto()
    LEGENDARY = auto()

class Trait(Enum):
    """Represents immutable traits of an entity."""
    ORGANIC = auto()
    MECHANICAL = auto()
    BUILDING = auto()
    DECORATIVE = auto()


# --- Core Data Structures ---

@dataclass
class Blueprint:
    """A data-driven template for creating entities."""
    id: BlueprintId
    name: str
    description: str
    immutable_traits: List[Trait]
    components: Dict[str, Dict[str, Any]] # Component name to its initial data


class Entity:
    """Represents a unique instance of an object in the game world."""

    def __init__(self, entity_id: EntityId, blueprint_id: BlueprintId, name: str):
        self.id: EntityId = entity_id
        self.blueprint_id: BlueprintId = blueprint_id
        self.name: str = name
        self._components: ComponentDict = {}

    def add_component(self, component_instance: 'Component'):
        """Adds a component to the entity."""
        component_type = type(component_instance)
        if component_type in self._components:
            raise ValueError(f"Component {component_type.__name__} already exists on entity {self.id}")
        self._components[component_type] = component_instance

    def get_component(self, component_type: Type['Component']) -> 'Component':
        """Retrieves a component of a specific type."""
        component = self._components.get(component_type)
        if not component:
            from .exceptions import ComponentNotFoundError
            raise ComponentNotFoundError(self.id, component_type.__name__)
        return component

    def has_component(self, component_type: Type['Component']) -> bool:
        """Checks if the entity has a component of a specific type."""
        return component_type in self._components

    def __repr__(self) -> str:
        return f"Entity(id={self.id}, name='{self.name}', blueprint_id='{self.blueprint_id}')"


# --- Base Component ---

class Component(IComponent):
    """Base class for all components. It's a simple data container."""
    def __init__(self):
        self.owner: Entity | None = None

# --- Concrete Component Implementations ---
# These classes implement the interfaces and hold the actual state.

@dataclass
class HealthComponent(Component):
    """Manages the health of an entity."""
    current_hp: int
    max_hp: int

@dataclass
class GrowthComponent(Component, IGrowthComponent):
    """Represents the growth state of a plant or animal."""
    current_stage: int
    total_stages: int
    growth_progress: float = 0.0
    time_per_stage: float = 3600.0 # in seconds

    def get_current_stage(self) -> int:
        return self.current_stage

    def advance_stage(self):
        if self.current_stage < self.total_stages:
            self.current_stage += 1
            self.growth_progress = 0.0
            print(f"Entity advanced to stage {self.current_stage}")

@dataclass
class ProductionComponent(Component, IProductionComponent):
    """Generates resources over time."""
    produces_item_id: BlueprintId
    production_interval: float # seconds
    last_production_time: float
    capacity: int

    def produce(self) -> List[BlueprintId]:
        # In a real implementation, this would check the time and capacity
        print(f"Producing {self.produces_item_id}")
        return [self.produces_item_id]


@dataclass
class TradableComponent(Component, ITradableComponent):
    """Defines market properties for an entity."""
    base_value: int
    is_tradable: bool = True

    def get_price(self) -> int:
        # Price could be dynamic later
        return self.base_value

@dataclass
class StealableComponent(Component, IStealableComponent):
    """Defines theft properties."""
    vulnerability_factor: float = 1.0 # 0.0 = unstealable, 1.0 = normal
    cooldown_until: float = 0.0 # timestamp until it can be stolen again

    def is_stealable(self) -> bool:
        # In a real implementation, this would check the current time vs cooldown
        return self.vulnerability_factor > 0

@dataclass
class DecayComponent(Component, IDecayComponent):
    """Manages the decay or withering of an object."""
    decay_rate: float # units per hour
    current_decay: float = 0.0

    def decay(self):
        self.current_decay += self.decay_rate / 3600 # per second
        print(f"Decay is now {self.current_decay}")


@dataclass
class LifecycleComponent(Component, ILifecycleComponent):
    """Manages birth and death events."""
    birth_time: float
    max_age: float # in seconds, or -1 for infinite

    def on_create(self):
        print(f"Entity born at {self.birth_time}")

    def on_destroy(self):
        print("Entity destroyed")


# Add more component implementations as needed...
@dataclass
class ConsumptionComponent(Component, IConsumptionComponent):
    needs: Dict[str, float] # e.g., {"water": 10.0, "food": 5.0}

    def consume(self, resource):
        print(f"Consuming {resource}")

@dataclass
class ProtectionComponent(Component, IProtectionComponent):
    protection_power: int
    protection_range: float

    def protect(self, target):
        print(f"Protecting {target} with power {self.protection_power}")


@dataclass
class VisualStateComponent(Component, IVisualStateComponent):
    current_state_key: str # e.g., "growing_stage_2", "happy"
    possible_states: List[str]

    def get_visual_state(self) -> str:
        return self.current_state_key


@dataclass
class SoundEmitterComponent(Component, ISoundEmitterComponent):
    event_sounds: Dict[str, str] # e.g., {"on_harvest": "sound_cow_moo.mp3"}

    def play_sound(self, event):
        sound_file = self.event_sounds.get(event)
        if sound_file:
            print(f"Playing sound: {sound_file}")
        else:
            print(f"No sound for event: {event}")


@dataclass
class UpgradableComponent(Component, IUpgradableComponent):
    current_level: int
    max_level: int
    upgrade_cost: Dict[str, int] # e.g., {"gold": 100, "wood": 50}

    def upgrade(self):
        if self.current_level < self.max_level:
            self.current_level += 1
            print(f"Upgraded to level {self.current_level}")
