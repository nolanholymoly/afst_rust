from abc import ABC, abstractmethod
from typing import Any, Dict, List

# Forward declarations for type hinting complex objects
class Plant: pass
class Soil: pass
class Fertilizer: pass
class Grid: pass

class ISoilInteractionCalculator(ABC):
    """Calculates the influence of soil type on growth speed."""
    @abstractmethod
    def calculate_growth_modifier(self, plant: Plant, soil: Soil) -> float:
        pass

class IWaterRetentionModel(ABC):
    """Model for soil drying."""
    @abstractmethod
    def calculate_water_loss(self, soil: Soil, time_delta: float) -> float:
        pass

class IGrowthStageTransitioner(ABC):
    """Logic for transitioning (Seed -> Sprout -> Flower -> Fruit)."""
    @abstractmethod
    def check_and_transition(self, plant: Plant) -> bool:
        pass

class IPestInfestationProbabilist(ABC):
    """Probability of pest appearance."""
    @abstractmethod
    def calculate_infestation_chance(self, plant: Plant) -> float:
        pass

class IWeedGenerationStrategy(ABC):
    """Strategy for weed growth."""
    @abstractmethod
    def should_generate_weed(self, grid_slot: Any) -> bool:
        pass

class ICrossPollinationManager(ABC):
    """(Deep Gen) Manages cross-pollination of species on adjacent plots."""
    @abstractmethod
    def attempt_cross_pollination(self, grid: Grid, source_plant_slot: Any) -> List[Any]:
        pass

class IHarvestYieldCalculator(ABC):
    """Calculates the harvest yield (Base + Rng + Skills)."""
    @abstractmethod
    def calculate_yield(self, plant: Plant, harvester_skills: Dict) -> int:
        pass

class IWitherConditionChecker(ABC):
    """Checks the conditions for withering."""
    @abstractmethod
    def has_withered(self, plant: Plant) -> bool:
        pass

class IFertilizerEffectApplier(ABC):
    """Applies an instant or long-lasting effect."""
    @abstractmethod
    def apply_effect(self, fertilizer: Fertilizer, target: Any):
        pass

class IGeneticMutationEngine(ABC):
    """Generates random mutations in plant properties."""
    @abstractmethod
    def mutate(self, plant: Plant) -> Plant:
        pass
