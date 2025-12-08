# tests/genesis_engine/test_entity_factory.py

import unittest
import time

from genesis_engine.models import (
    Blueprint, Trait, Entity, GrowthComponent, TradableComponent,
    StealableComponent
)
from genesis_engine.services import (
    InMemoryBlueprintRepository, SimpleTypeValidator, EntityFactory
)
from genesis_engine.exceptions import (
    BlueprintNotFoundError, IncompatibleComponentError
)


class TestEntityFactory(unittest.TestCase):
    """
    Comprehensive tests for the EntityFactory and its related services.
    """

    def setUp(self):
        """Set up a common testing environment for all tests."""
        # 1. Define compatibility rules for the validator
        self.rules = {
            "ORGANIC": ["growth", "decay", "stealable", "tradable", "lifecycle"],
            "BUILDING": ["upgradable", "tradable", "lifecycle"]
        }
        self.validator = SimpleTypeValidator(self.rules)

        # 2. Create some sample blueprints
        self.cow_blueprint = Blueprint(
            id="animal_cow",
            name="Cow",
            description="A dairy cow.",
            immutable_traits=[Trait.ORGANIC],
            components={
                "lifecycle": {"birth_time": time.time(), "max_age": 31536000}, # 1 year
                "growth": {"current_stage": 1, "total_stages": 3},
                "tradable": {"base_value": 100},
                "stealable": {"vulnerability_factor": 0.8}
            }
        )
        self.barn_blueprint = Blueprint(
            id="building_barn",
            name="Barn",
            description="A place to store things.",
            immutable_traits=[Trait.BUILDING],
            components={
                "lifecycle": {"birth_time": time.time(), "max_age": -1}, # Infinite
                "tradable": {"base_value": 500}
            }
        )
        self.invalid_blueprint = Blueprint(
            id="invalid_plant",
            name="Invalid Plant",
            description="A plant with an incompatible component.",
            immutable_traits=[Trait.ORGANIC],
            components={"upgradable": {"current_level": 1, "max_level": 5}} # Organic cannot be upgraded
        )

        # 3. Set up the repository
        self.repository = InMemoryBlueprintRepository({
            "animal_cow": self.cow_blueprint,
            "building_barn": self.barn_blueprint,
            "invalid_plant": self.invalid_blueprint
        })

        # 4. Instantiate the factory
        from component_registry import COMPONENT_CLASS_MAP
        self.factory = EntityFactory(self.repository, self.validator, COMPONENT_CLASS_MAP)

    def test_create_entity_success(self):
        """Test the successful creation of a valid entity."""
        entity = self.factory.create_entity("animal_cow")
        self.assertIsInstance(entity, Entity)
        self.assertEqual(entity.blueprint_id, "animal_cow")
        self.assertEqual(entity.name, "Cow")

        # Verify that components were correctly added
        self.assertTrue(entity.has_component(GrowthComponent))
        self.assertTrue(entity.has_component(TradableComponent))
        self.assertTrue(entity.has_component(StealableComponent))

        # Check component data
        growth = entity.get_component(GrowthComponent)
        self.assertEqual(growth.total_stages, 3)

        tradable = entity.get_component(TradableComponent)
        self.assertEqual(tradable.get_price(), 100)

    def test_create_entity_blueprint_not_found(self):
        """Test that creating an entity from a non-existent blueprint raises an error."""
        with self.assertRaises(BlueprintNotFoundError):
            self.factory.create_entity("non_existent_id")

    def test_entity_has_unique_id(self):
        """Test that two created entities from the same blueprint have different IDs."""
        entity1 = self.factory.create_entity("animal_cow")
        entity2 = self.factory.create_entity("animal_cow")
        self.assertNotEqual(entity1.id, entity2.id)
        self.assertTrue(entity1.id.startswith("animal_cow_"))

    def test_inject_component_incompatible(self):
        """Test that injecting an incompatible component raises an error."""
        entity = self.factory.create_entity("animal_cow")

        with self.assertRaises(IncompatibleComponentError):
            # Cows are ORGANIC and shouldn't be upgradable according to our rules
            self.factory.inject_component(entity, "upgradable", {"current_level": 1, "max_level": 5})

    def test_create_entity_skips_incompatible_components(self):
        """
        Test that the factory logs a warning and skips incompatible components
        during the initial creation process, rather than failing completely.
        """
        # The "invalid_plant" blueprint tries to add "upgradable" to an ORGANIC type
        # The factory should still create the entity but without the bad component.
        # We can check for the print output, but for a unit test it's better to check the state.
        entity = self.factory.create_entity("invalid_plant")

        from genesis_engine.models import UpgradableComponent
        self.assertFalse(entity.has_component(UpgradableComponent))
        self.assertEqual(entity.blueprint_id, "invalid_plant")

    def test_repository_get_and_store(self):
        """Test the basic functionality of the InMemoryBlueprintRepository."""
        retrieved_blueprint = self.repository.get_blueprint("building_barn")
        self.assertEqual(retrieved_blueprint.name, "Barn")

        new_blueprint = Blueprint("tool_axe", "Axe", "", [], {})
        self.repository.store_blueprint("tool_axe", new_blueprint)

        retrieved_new = self.repository.get_blueprint("tool_axe")
        self.assertEqual(retrieved_new.name, "Axe")

    def test_validator_compatibility(self):
        """Test the SimpleTypeValidator logic directly."""
        # Growth is compatible with ORGANIC
        self.assertTrue(self.validator.is_compatible(self.cow_blueprint, "growth"))
        # Upgradable is not compatible with ORGANIC
        self.assertFalse(self.validator.is_compatible(self.cow_blueprint, "upgradable"))
        # Tradable is compatible with BUILDING
        self.assertTrue(self.validator.is_compatible(self.barn_blueprint, "tradable"))


if __name__ == '__main__':
    unittest.main()
