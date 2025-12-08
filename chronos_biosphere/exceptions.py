# chronos_biosphere/exceptions.py

class ChronosBiosphereError(Exception):
    """Base exception for the Chronos & Biosphere module."""
    pass

class InvalidTimeOperationError(ChronosBiosphereError):
    """Raised for invalid operations related to time, like scheduling an event in the past."""
    pass

class EventNotFoundError(ChronosBiosphereError):
    """Raised when trying to cancel a non-existent scheduled event."""
    def __init__(self, event_id: str):
        self.event_id = event_id
        super().__init__(f"Scheduled event with ID '{event_id}' not found.")

class SimulationError(ChronosBiosphereError):
    """General error during the simulation tick process."""
    pass

class InsufficientResourcesError(ChronosBiosphereError):
    """Raised when a biological process fails due to lack of resources (e.g., water, food)."""
    def __init__(self, resource_name: str):
        self.resource_name = resource_name
        super().__init__(f"Insufficient resource: {resource_name}.")

class InvalidActionError(ChronosBiosphereError):
    """Raised when a player tries to perform an invalid biological action (e.g., harvest a seed)."""
    pass
