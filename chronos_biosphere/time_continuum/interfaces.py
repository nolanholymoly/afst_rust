from abc import ABC, abstractmethod
from typing import Any, Callable, List, NewType
import datetime

# NewType for type hinting clarity
Timestamp = NewType('Timestamp', float)
EventId = NewType('EventId', str)
EntityId = NewType('EntityId', Any)

class IGlobalClock(ABC):
    """Synchronizes server time."""
    @abstractmethod
    def get_current_time(self) -> Timestamp:
        """Returns the current, authoritative server time."""
        pass

class ITimeDilator(ABC):
    """Calculates time distortion (effects like fertilizers, auras)."""
    @abstractmethod
    def calculate_dilated_time(self, base_duration: float, factors: List[Any]) -> float:
        """Applies time-altering factors to a base duration."""
        pass

class IScheduleQueue(ABC):
    """A queue for deferred events."""
    @abstractmethod
    def schedule_event(self, execution_time: Timestamp, callback: Callable, *args, **kwargs) -> EventId:
        """Schedules a callback to be executed at a specific time."""
        pass

    @abstractmethod
    def cancel_event(self, event_id: EventId) -> bool:
        """Cancels a scheduled event."""
        pass

class IEventPredictor(ABC):
    """Predicts completion times (for UI)."""
    @abstractmethod
    def predict_completion(self, start_time: Timestamp, base_duration: float, factors: List[Any]) -> Timestamp:
        """Predicts when a process will end, considering time dilation."""
        pass

class ITickProcessor(ABC):
    """Handles time quanta for active sessions."""
    @abstractmethod
    def process_ticks(self, active_entities: List[EntityId]):
        """Processes a single time step for a list of active entities."""
        pass

class IAgingAlgorithm(ABC):
    """The algorithm for entity aging."""
    @abstractmethod
    def apply_aging(self, entity: Any, time_delta: float):
        """Applies the effects of aging to an entity over a given time delta."""
        pass

class IExpirationObserver(ABC):
    """An observer for expired objects."""
    @abstractmethod
    def check_for_expirations(self, entities: List[Any]):
        """Scans a list of entities and triggers expiration logic."""
        pass
