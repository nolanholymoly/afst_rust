# chronos_biosphere/models.py

from dataclasses import dataclass, field
from typing import Dict, Any, List
import time

from genesis_engine.models import Component, BlueprintId

# --- Data-centric classes for the simulation module ---

@dataclass
class Soil:
    """Represents the state of a single plot of land."""
    id: int
    soil_type: str = "loam"
    water_level: float = 100.0  # Percentage
    nutrients: Dict[str, float] = field(default_factory=lambda: {"nitrogen": 50.0})
    last_updated: float = field(default_factory=time.time)


@dataclass
class PlantComponent(Component):
    """
    A component holding state relevant to the Botany system for an entity.
    """
    soil_id: int | None = None


@dataclass
class AnimalComponent(Component):
    """
    A component holding state relevant to the Zoology system for an entity.
    """
    hunger: float = 0.0  # 0 = not hungry, 100 = starving
    health: float = 100.0
    last_fed_time: float = field(default_factory=time.time)


@dataclass
class Fertilizer:
    """Represents a fertilizer item that can be applied to soil or plants."""
    id: BlueprintId
    name: str
    # A dictionary of effects, e.g., {"growth_speed_multiplier": 1.5, "duration_seconds": 3600}
    effects: Dict[str, Any]


@dataclass
class ScheduledEvent:
    """A container for an event in the schedule queue."""
    event_id: str
    execution_time: float
    callback: Any # This would be a callable function
    args: tuple
    kwargs: dict
    cancelled: bool = False

    def __lt__(self, other):
        """Allows sorting events by execution time."""
        return self.execution_time < other.execution_time
