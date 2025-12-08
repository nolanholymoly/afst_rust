
from typing import Dict, Any, Optional
from .components import IUnit
from .plants import PLANTS_DATA, PlantDefinition
from .animals import ANIMALS_DATA, AnimalDefinition
from .buildings import BUILDINGS_DATA, BuildingDefinition
from .items import ITEMS_DATA, ItemDefinition

class UnitFactory:
    """
    A factory for creating game unit instances from their static definitions.
    This is the core of the UDL, turning data into live game objects.
    """
    def __init__(self, component_builders: Dict[str, Any]):
        """
        Initializes the factory with a mapping of component names to builder functions.
        Args:
            component_builders: A dict where keys are component interface names (e.g., 'IGrowable')
                              and values are functions that create instances of those components.
        """
        self._component_builders = component_builders
        self._data_sources = {
            "PLANT": PLANTS_DATA,
            "ANIMAL": ANIMALS_DATA,
            "BUILDING": BUILDINGS_DATA,
            "ITEM": ITEMS_DATA,
        }

    def get_definition(self, unit_type: str) -> Optional[Any]:
        """Finds the definition for a given unit_type across all data sources."""
        for source in self._data_sources.values():
            if unit_type in source:
                return source[unit_type]
        return None

    def create_unit(self, unit_type: str, instance_id: str) -> Optional[IUnit]:
        """
        Creates a fully formed game unit instance.
        Args:
            unit_type: The unique identifier for the unit's definition (e.g., 'CARROT_SEED').
            instance_id: A unique identifier for this specific instance of the unit.

        Returns:
            An object that adheres to the IUnit interface, with all its components attached,
            or None if the unit_type is not found.
        """
        definition = self.get_definition(unit_type)
        if not definition:
            print(f"Error: Unit definition not found for type '{unit_type}'")
            return None

        # In a real engine, this would be a more complex, stateful object.
        # Here, a dictionary represents the live unit instance.
        unit_instance = {
            "unit_id": instance_id,
            "unit_type": unit_type,
            "definition": definition,
            "components": {}
        }

        print(f"Creating unit '{unit_type}' (Instance: {instance_id})...")

        for component_name in definition.components:
            if component_name in self._component_builders:
                builder = self._component_builders[component_name]
                # The builder function receives the definition to configure the component
                component_instance = builder(definition)
                unit_instance["components"][component_name] = component_instance
                print(f"  - Attached component: {component_name}")
            else:
                print(f"  - Warning: No builder found for component '{component_name}'")

        # The returned object would ideally be a proper class instance implementing IUnit,
        # but for this architectural blueprint, a structured dictionary suffices.
        # This demonstrates the principle of assembling a unit from components based on data.
        return unit_instance
