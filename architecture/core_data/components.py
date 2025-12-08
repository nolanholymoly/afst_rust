
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Tuple, Optional
from .enums import (GrowthStage, Quality, ResourceType, AnimalState,
                    Season, Weather, SoilType, PlantHealth, BuffType, DebuffType,
                    MutationTrigger, MutationType, TheftRisk)

class IUnit(ABC):
    """Base interface for any game entity."""
    @property
    @abstractmethod
    def unit_id(self) -> str:
        """A unique identifier for this specific unit instance."""
        pass

    @property
    @abstractmethod
    def unit_type(self) -> str:
        """The base type of the unit (e.g., 'CARROT_PLANT', 'CHICKEN')."""
        pass

    @property
    @abstractmethod
    def components(self) -> Dict[str, Any]:
        """A dictionary of all components attached to this unit."""
        pass

    @abstractmethod
    def get_component(self, component_name: str) -> Optional[Any]:
        """Retrieves a component by its name."""
        pass

    @abstractmethod
    def has_component(self, component_name: str) -> bool:
        """Checks if the unit has a specific component."""
        pass

# --- Core Behavior Components ---

class IGrowable(ABC):
    """Interface for units that grow over time."""
    @property
    @abstractmethod
    def current_stage(self) -> GrowthStage:
        """The current growth stage of the unit."""
        pass

    @property
    @abstractmethod
    def growth_progress(self) -> float:
        """The percentage of growth towards the next stage (0.0 to 1.0)."""
        pass

    @property
    @abstractmethod
    def time_to_next_stage(self) -> float:
        """Remaining time in seconds until the next growth stage."""
        pass

    @abstractmethod
    def update_growth(self, delta_time: float, environment: Dict[str, Any]) -> None:
        """Updates the growth based on time passed and environmental factors."""
        pass

class IHarvestable(ABC):
    """Interface for units that can be harvested for resources."""
    @property
    @abstractmethod
    def is_harvestable(self) -> bool:
        """Whether the unit is currently ready for harvest."""
        pass

    @abstractmethod
    def harvest(self) -> List[Tuple[ResourceType, int, Quality]]:
        """Performs the harvest action and returns the yielded resources."""
        pass

    @property
    @abstractmethod
    def yield_modifiers(self) -> Dict[BuffType, float]:
        """A dictionary of active modifiers affecting the harvest yield."""
        pass

class IWaterable(ABC):
    """Interface for units that require water."""
    @property
    @abstractmethod
    def water_level(self) -> float:
        """Current water level (0.0 to 1.0)."""
        pass

    @property
    @abstractmethod
    def optimal_water_level(self) -> Tuple[float, float]:
        """The optimal range for the water level."""
        pass

    @abstractmethod
    def water(self, amount: float) -> None:
        """Increases the water level."""
        pass

class IProducible(ABC):
    """Interface for units that produce resources over time (e.g., animals)."""
    @property
    @abstractmethod
    def is_ready_to_collect(self) -> bool:
        """Whether there is a resource ready to be collected."""
        pass

    @property
    @abstractmethod
    def production_progress(self) -> float:
        """The percentage of progress towards the next production cycle (0.0 to 1.0)."""
        pass

    @abstractmethod
    def collect(self) -> List[Tuple[ResourceType, int, Quality]]:
        """Collects the produced resources."""
        pass

class IFeedable(ABC):
    """Interface for units that need to be fed."""
    @property
    @abstractmethod
    def hunger_level(self) -> float:
        """Current hunger level (0.0 is full, 1.0 is starving)."""
        pass

    @abstractmethod
    def feed(self, food_type: ResourceType, amount: int) -> bool:
        """Feeds the unit. Returns True if the food is accepted."""
        pass

class IStealable(ABC):
    """Interface for units whose products can be stolen by other players."""
    @property
    @abstractmethod
    def theft_risk(self) -> TheftRisk:
        """The current risk of this unit's produce being stolen."""
        pass

    @property
    @abstractmethod
    def last_stolen_by(self) -> Optional[str]:
        """The ID of the player who last stole from this unit."""
        pass

    @abstractmethod
    def attempt_theft(self, thief_id: str, success_chance: float) -> Optional[Tuple[ResourceType, int, Quality]]:
        """Attempts a theft. Returns the stolen item on success, None otherwise."""
        pass

class IMutable(ABC):
    """Interface for units that have a chance to mutate."""
    @property
    @abstractmethod
    def mutation_chance(self) -> float:
        """The base chance of mutation (0.0 to 1.0)."""
        pass

    @property
    @abstractmethod
    def potential_mutations(self) -> List[Tuple[str, MutationType, float]]:
        """A list of possible unit types it can mutate into, the type of mutation, and their chances."""
        pass

    @abstractmethod
    def trigger_mutation_check(self, trigger: MutationTrigger) -> Optional[str]:
        """Checks for a mutation based on a trigger. Returns the new unit_type if mutation occurs."""
        pass

class IUpgradeable(ABC):
    """Interface for units that can be upgraded to a higher level."""
    @property
    @abstractmethod
    def current_level(self) -> int:
        """The current upgrade level."""
        pass

    @property
    @abstractmethod
    def max_level(self) -> int:
        """The maximum upgrade level."""
        pass

    @property
    @abstractmethod
    def upgrade_cost(self) -> Dict[ResourceType, int]:
        """The resources required for the next upgrade."""
        pass

    @abstractmethod
    def upgrade(self) -> bool:
        """Performs the upgrade. Returns True on success."""
        pass

class IDamageable(ABC):
    """Interface for units that can take damage (e.g., from pests, weather)."""
    @property
    @abstractmethod
    def current_health(self) -> int:
        """The current health points of the unit."""
        pass

    @property
    @abstractmethod
    def max_health(self) -> int:
        """The maximum health points."""
        pass

    @abstractmethod
    def take_damage(self, amount: int) -> None:
        """Inflicts damage on the unit."""
        pass

    @abstractmethod
    def repair(self, amount: int) -> None:
        """Repairs damage to the unit."""
        pass

class ISocial(ABC):
    """Interface for units that can be interacted with by friends."""
    @abstractmethod
    def can_be_helped(self) -> bool:
        """Whether this unit can currently be helped by a visitor."""
        pass

    @abstractmethod
    def receive_help(self, visitor_id: str) -> Dict[str, Any]:
        """A visitor helps this unit (e.g., watering, speeding up). Returns a summary of the help."""
        pass

class ILoanable(ABC):
    """Interface for items that can be acquired on credit."""
    @property
    @abstractmethod
    def is_on_loan(self) -> bool:
        """Whether the unit is currently under a loan agreement."""
        pass

    @property
    @abstractmethod
    def loan_terms(self) -> Dict[str, Any]:
        """The details of the loan (e.g., principal, interest_rate, due_date)."""
        pass

    @abstractmethod
    def make_payment(self, amount: int, currency: ResourceType) -> None:
        """Makes a payment towards the loan."""
        pass
