from abc import ABC, abstractmethod
from typing import Any, Dict, List, Tuple

# Forward declarations for type hinting
class Animal: pass
class Food: pass

class IAnimalHungerSystem(ABC):
    """Calculates hunger and productivity decline."""
    @abstractmethod
    def update_hunger(self, animal: Animal, time_delta: float):
        pass

    @abstractmethod
    def get_productivity_modifier(self, animal: Animal) -> float:
        pass

class IProductionCycleManager(ABC):
    """Manages the production cycle (eggs, milk, wool)."""
    @abstractmethod
    def check_for_production(self, animal: Animal) -> Any:
        pass

class IBreedingService(ABC):
    """Service for animal reproduction."""
    @abstractmethod
    def attempt_breeding(self, male: Animal, female: Animal) -> bool:
        pass

class IAnimalHealthMonitor(ABC):
    """Monitors health and diseases."""
    @abstractmethod
    def check_for_illness(self, animal: Animal) -> bool:
        pass

class IFoodPreferenceMatcher(ABC):
    """Checks the food type."""
    @abstractmethod
    def is_preferred_food(self, animal: Animal, food: Food) -> bool:
        pass

class IDogBehaviorAI(ABC):
    """AI for the dog (interception chance, damage, fatigue)."""
    @abstractmethod
    def maybe_intercept_threat(self, dog: Animal, threat: Any) -> bool:
        pass

class IPredatorSimulation(ABC):
    """Simulation of wild animal attacks (if any)."""
    @abstractmethod
    def simulate_attack(self, farm_animals: List[Animal]) -> Tuple[Animal, float]: # (victim, damage)
        pass

class IAnimalLifecycleEvents(ABC):
    """Handles events like hatching, death, and sale."""
    @abstractmethod
    def on_birth(self, animal: Animal):
        pass

    @abstractmethod
    def on_death(self, animal: Animal):
        pass
