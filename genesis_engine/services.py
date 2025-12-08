# genesis_engine/services.py

import uuid
from typing import Dict, Any, Type, List

from chronos_biosphere.models import AnimalComponent, PlantComponent
from genesis_engine.models import (
    Blueprint, Entity, Component, GrowthComponent, TradableComponent,
    StealableComponent, DecayComponent, LifecycleComponent,
    ConsumptionComponent, ProtectionComponent, VisualStateComponent,
    SoundEmitterComponent, UpgradableComponent, ProductionComponent
)
from genesis_engine.entity_blueprint.interfaces import (
    IBlueprintRepository, IEntityFactory, ITypeValidator, IComponentInjector
)
from genesis_engine.exceptions import (
    BlueprintNotFoundError, IncompatibleComponentError, ComponentAlreadyExistsError
)

class InMemoryBlueprintRepository(IBlueprintRepository):
    """
    A simple in-memory implementation of the blueprint repository.
    In a real application, this might load from a database or JSON/YAML files.
    """
    def __init__(self, initial_blueprints: Dict[str, Blueprint] = None):
        self._blueprints: Dict[str, Blueprint] = initial_blueprints or {}

    def get_blueprint(self, blueprint_id: str) -> Blueprint:
        blueprint = self._blueprints.get(blueprint_id)
        if not blueprint:
            raise BlueprintNotFoundError(blueprint_id)
        return blueprint

    def store_blueprint(self, blueprint_id: str, blueprint_data: Blueprint):
        self._blueprints[blueprint_id] = blueprint_data
        print(f"Stored blueprint '{blueprint_id}'.")


class SimpleTypeValidator(ITypeValidator):
    """
    A basic type validator. It checks if the components listed in a blueprint
    are allowed for that blueprint's traits.
    """
    def __init__(self, compatibility_rules: Dict[str, List[str]]):
        # Example rules: {"ORGANIC": ["growth", "decay"], "BUILDING": ["upgradable"]}
        self.rules = compatibility_rules

    def is_compatible(self, entity_blueprint: Blueprint, component_to_add: str) -> bool:
        """
        Checks if a component name is compatible with the blueprint's traits.
        """
        for trait in entity_blueprint.immutable_traits:
            allowed_components = self.rules.get(trait.name, [])
            if component_to_add in allowed_components:
                return True
        # If no rule matches, we can decide if it should be allowed by default.
        # For now, let's be strict.
        return False


class EntityFactory(IEntityFactory, IComponentInjector):
    """
    The core factory for creating and assembling entities based on blueprints.
    """
    def __init__(self, blueprint_repository: IBlueprintRepository, type_validator: ITypeValidator, component_map: Dict[str, Type[Component]]):
        self._repository = blueprint_repository
        self._validator = type_validator
        self._component_map = component_map

    def create_entity(self, blueprint_id: str) -> Entity:
        """
        Builds a complete Entity object from a blueprint, including all its components.
        """
        blueprint = self._repository.get_blueprint(blueprint_id)

        # 1. Create the base entity object
        entity_id = f"{blueprint_id}_{uuid.uuid4().hex[:8]}"
        entity = Entity(entity_id=entity_id, blueprint_id=blueprint_id, name=blueprint.name)

        # 2. Iterate over component data in the blueprint and inject them
        for component_name, component_data in blueprint.components.items():
            try:
                self.inject_component(entity, component_name, component_data)
            except (IncompatibleComponentError, ComponentAlreadyExistsError) as e:
                # Decide how to handle errors: log and skip, or raise?
                # For robustness, let's log it and continue.
                print(f"Warning during entity creation for {entity_id}: {e}")

        print(f"Successfully created entity '{entity.id}' from blueprint '{blueprint_id}'.")
        return entity

    def inject_component(self, entity: Entity, component_name: str, component_data: Dict[str, Any]):
        """
        Dynamically creates and attaches a single component to an entity.
        """
        blueprint = self._repository.get_blueprint(entity.blueprint_id)

        # 1. Validate compatibility
        if not self._validator.is_compatible(blueprint, component_name):
            raise IncompatibleComponentError(blueprint.id, component_name)

        # 2. Get the component class from the map
        component_class = self._component_map.get(component_name)
        if not component_class:
            raise ValueError(f"Unknown component type '{component_name}'")

        # 3. Check if it already exists
        if entity.has_component(component_class):
            raise ComponentAlreadyExistsError(entity.id, component_name)

        # 4. Create an instance of the component
        try:
            component_instance = component_class(**component_data)
            component_instance.owner = entity
        except TypeError as e:
            # This helps debug mismatches between blueprint data and component __init__
            raise ValueError(f"Mismatched data for component '{component_name}': {e}") from e

        # 5. Add the component to the entity
        entity.add_component(component_instance)
        # print(f"Injected component '{component_name}' into entity '{entity.id}'.")
