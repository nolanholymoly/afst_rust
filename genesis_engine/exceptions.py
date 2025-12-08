# genesis_engine/exceptions.py

class GenesisEngineError(Exception):
    """Base exception class for the Genesis Engine module."""
    pass

class BlueprintNotFoundError(GenesisEngineError):
    """Raised when a blueprint with a given ID cannot be found."""
    def __init__(self, blueprint_id: str):
        self.blueprint_id = blueprint_id
        super().__init__(f"Blueprint '{blueprint_id}' not found in any repository.")

class ComponentNotFoundError(GenesisEngineError):
    """Raised when a required component is not found on an entity."""
    def __init__(self, entity_id: str, component_name: str):
        self.entity_id = entity_id
        self.component_name = component_name
        super().__init__(f"Component '{component_name}' not found on entity '{entity_id}'.")

class ComponentAlreadyExistsError(GenesisEngineError):
    """Raised when trying to add a component that already exists on an entity."""
    def __init__(self, entity_id: str, component_name: str):
        self.entity_id = entity_id
        self.component_name = component_name
        super().__init__(f"Component '{component_name}' already exists on entity '{entity_id}'.")

class IncompatibleComponentError(GenesisEngineError):
    """Raised when a component is not compatible with an entity's blueprint."""
    def __init__(self, blueprint_id: str, component_name: str):
        self.blueprint_id = blueprint_id
        self.component_name = component_name
        super().__init__(f"Component '{component_name}' is not compatible with blueprint '{blueprint_id}'.")

class InvalidEntityError(GenesisEngineError):
    """Raised when an entity fails validation."""
    pass

class SerializationError(GenesisEngineError):
    """Raised for errors during entity serialization or deserialization."""
    pass
