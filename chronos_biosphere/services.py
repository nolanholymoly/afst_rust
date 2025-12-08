# chronos_biosphere/services.py

import time
import heapq
import uuid
import random
from typing import List, Any, Dict

from chronos_biosphere.time_continuum.interfaces import (
    IGlobalClock, IScheduleQueue, IEventPredictor, IAgingAlgorithm
)
from chronos_biosphere.botany.interfaces import (
    IHarvestYieldCalculator, IWitherConditionChecker
)
from chronos_biosphere.zoology.interfaces import (
    IAnimalHungerSystem
)
from chronos_biosphere.models import ScheduledEvent, PlantComponent, AnimalComponent
from chronos_biosphere.exceptions import InvalidTimeOperationError, EventNotFoundError
from genesis_engine.models import GrowthComponent, TradableComponent, LifecycleComponent


class GlobalClock(IGlobalClock):
    """
    Provides the authoritative server time.
    This implementation simply wraps `time.time()`.
    """
    def get_current_time(self) -> float:
        return time.time()


class HeapScheduleQueue(IScheduleQueue):
    """
    A priority queue for managing scheduled events, implemented using a min-heap
    to ensure the next event to be executed is always at the root.
    """
    def __init__(self, clock: IGlobalClock):
        self._clock = clock
        self._events: List[ScheduledEvent] = []
        self._event_map: Dict[str, ScheduledEvent] = {}

    def schedule_event(self, execution_time: float, callback: Any, *args, **kwargs) -> str:
        if execution_time < self._clock.get_current_time():
            raise InvalidTimeOperationError("Cannot schedule an event in the past.")

        event_id = f"event_{uuid.uuid4().hex}"
        event = ScheduledEvent(
            event_id=event_id,
            execution_time=execution_time,
            callback=callback,
            args=args,
            kwargs=kwargs
        )

        heapq.heappush(self._events, event)
        self._event_map[event_id] = event
        return event_id

    def cancel_event(self, event_id: str) -> bool:
        event = self._event_map.get(event_id)
        if not event or event.cancelled:
            raise EventNotFoundError(event_id)

        event.cancelled = True
        return True

    def get_next_events(self) -> List[ScheduledEvent]:
        """
        Pops all events from the queue that are due to be executed.
        """
        due_events = []
        now = self._clock.get_current_time()
        while self._events and self._events[0].execution_time <= now:
            event = heapq.heappop(self._events)
            del self._event_map[event.event_id]
            if not event.cancelled:
                due_events.append(event)
        return due_events


class SimpleHarvestYieldCalculator(IHarvestYieldCalculator):
    """
    Calculates harvest yield with some randomness and skill influence.
    """
    def calculate_yield(self, entity: 'Entity', harvester_skills: Dict[str, Any]) -> int:
        try:
            growth = entity.get_component(GrowthComponent)
            tradable = entity.get_component(TradableComponent)
        except KeyError:
            # Cannot calculate yield for a plant without these components
            return 0

        if growth.current_stage < growth.total_stages:
            return 0 # Cannot harvest if not fully grown

        base_yield = tradable.base_value // 10 # e.g., value 100 -> base yield 10

        # Add some randomness
        random_modifier = random.uniform(0.9, 1.2)

        # Add skill modifier (e.g., skill "botany" gives a 1% bonus per level)
        skill_bonus = harvester_skills.get("botany", 0) * 0.01

        final_yield = int(base_yield * random_modifier * (1 + skill_bonus))
        return max(1, final_yield)


class BasicWitherConditionChecker(IWitherConditionChecker):
    """
    Checks if a plant has withered based on its age.
    """
    def has_withered(self, entity: 'Entity') -> bool:
        # A more complex implementation would check water level, etc.
        try:
            lifecycle = entity.get_component(LifecycleComponent)
            now = time.time()
            if lifecycle.max_age > 0 and (now - lifecycle.birth_time) > lifecycle.max_age:
                return True
        except KeyError:
            pass # No lifecycle, cannot wither
        return False


class DefaultAnimalHungerSystem(IAnimalHungerSystem):
    """
    A simple model for entity.get_component(AnimalComponent).hunger.
    """
    HUNGER_RATE_PER_HOUR = 5.0

    def update_hunger(self, entity: 'Entity', time_delta: float):
        """Updates the hunger level based on the time elapsed."""
        animal_comp = entity.get_component(AnimalComponent)
        hunger_increase = (self.HUNGER_RATE_PER_HOUR / 3600) * time_delta
        animal_comp.hunger = min(100.0, animal_comp.hunger + hunger_increase)

    def get_productivity_modifier(self, entity: 'Entity') -> float:
        """Productivity decreases as hunger increases."""
        animal_comp = entity.get_component(AnimalComponent)
        if animal_comp.hunger > 80:
            return 0.5 # 50% penalty
        if animal_comp.hunger > 50:
            return 0.8 # 20% penalty
        return 1.0 # Full productivity
