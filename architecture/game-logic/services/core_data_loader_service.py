
# In a real microservice architecture, there would be a mechanism
# to access shared libraries like 'core-data'. For this blueprint,
# we'll assume the project root is in the Python path.
from architecture.core_data.unit_factory import UnitFactory
from architecture.core_data.component_builders import COMPONENT_BUILDERS
from architecture.core_data.plants import PLANTS_DATA
from architecture.core_data.animals import ANIMALS_DATA

class CoreDataLoaderService:
    """
    This service is responsible for loading all the static game data (UDL)
    at the start of the Game Logic Service and providing a central point
    of access to it.
    """
    def __init__(self):
        self._unit_factory = None
        self._plant_definitions = {}
        self._animal_definitions = {}
        # ... and so on for all other data types

    def load_all_data(self):
        """
        Loads all UDL data into memory and initializes the Unit Factory.
        This would be called once when the microservice starts up.
        """
        print("CoreDataLoaderService: Loading all game definitions...")

        # Load all the raw data definitions
        self._plant_definitions = PLANTS_DATA
        self._animal_definitions = ANIMALS_DATA
        # In a real system, you'd load buildings, items, etc., as well.
        print(f"Loaded {len(self._plant_definitions)} plant definitions.")
        print(f"Loaded {len(self._animal_definitions)} animal definitions.")

        # Initialize the UnitFactory with the component builders
        self._unit_factory = UnitFactory(component_builders=COMPONENT_BUILDERS)
        print("UnitFactory initialized successfully.")

    def get_unit_factory(self) -> UnitFactory:
        """
        Provides access to the initialized UnitFactory.
        Other services (like FarmService, InventoryService) would call this
        to get the factory and create new unit instances.

        Returns:
            The singleton instance of the UnitFactory.
        """
        if not self._unit_factory:
            raise Exception("Core data has not been loaded yet. Call load_all_data() first.")
        return self._unit_factory

    def get_plant_definition(self, unit_type: str):
        """Example of a getter for specific definition types."""
        return self._plant_definitions.get(unit_type)

# --- Example Usage (Conceptual) ---
# This demonstrates how the rest of the Game Logic service would use this loader.

if __name__ == '__main__':
    # 1. On service startup:
    loader = CoreDataLoaderService()
    loader.load_all_data()
    print("-" * 30)

    # 2. Another service (e.g., FarmService) needs to create a new plant for a player:
    # It gets the factory from the loader.
    factory = loader.get_unit_factory()

    # 3. The FarmService now uses the factory to create a unit instance.
    # The instance_id would be generated and managed by the FarmService's repository.
    print("FarmService: A player wants to plant a tomato.")
    tomato_instance = factory.create_unit(unit_type="TOMATO_SEED", instance_id="player1_farm_plot5_tomato_1a2b3c")

    if tomato_instance:
        print("FarmService: Tomato instance created successfully!")
        # The FarmService would now save this new instance to the player's farm data in its database.
        # It would also start ticking the game loop for this instance's components.
        growable_comp = tomato_instance["components"].get("IGrowable")
        if growable_comp:
            growable_comp.update(delta_time=10.0) # Simulate 10 seconds of game time

    print("-" * 30)

    print("EconomyService: A player buys a Golden Goose.")
    goose_instance = factory.create_unit(unit_type="GOLDEN_GOOSE", instance_id="player7_barn_goose_x9y8z7")

    if goose_instance:
         print("EconomyService: Golden Goose instance created successfully!")
         feedable_comp = goose_instance["components"].get("IFeedable")
         if feedable_comp:
             feedable_comp.feed("FRUIT") # Player feeds the goose a fruit
