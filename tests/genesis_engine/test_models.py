# tests/genesis_engine/test_models.py

import unittest

from genesis_engine.models import Entity, GrowthComponent, TradableComponent
from genesis_engine.exceptions import ComponentNotFoundError


class TestModels(unittest.TestCase):
    """
    Tests for the core data models like Entity and Component behaviors.
    """

    def setUp(self):
        """Set up a sample entity for testing."""
        self.entity = Entity(entity_id="test_entity_01", blueprint_id="bp_test", name="Test Dummy")
        self.growth_comp = GrowthComponent(current_stage=1, total_stages=4)
        self.tradable_comp = TradableComponent(base_value=50)

    def test_add_and_get_component_success(self):
        """Test adding and retrieving a component."""
        self.entity.add_component(self.growth_comp)
        retrieved = self.entity.get_component(GrowthComponent)
        self.assertIs(retrieved, self.growth_comp)
        self.assertEqual(retrieved.total_stages, 4)

    def test_has_component(self):
        """Test the has_component check."""
        self.assertFalse(self.entity.has_component(GrowthComponent))
        self.entity.add_component(self.growth_comp)
        self.assertTrue(self.entity.has_component(GrowthComponent))
        self.assertFalse(self.entity.has_component(TradableComponent))

    def test_get_component_not_found(self):
        """Test that getting a non-existent component raises a specific error."""
        with self.assertRaises(ComponentNotFoundError):
            self.entity.get_component(GrowthComponent)

    def test_add_duplicate_component_raises_error(self):
        """Test that adding a component of the same type twice raises an error."""
        self.entity.add_component(self.growth_comp)
        new_growth_comp = GrowthComponent(current_stage=2, total_stages=5)

        with self.assertRaises(ValueError):
            self.entity.add_component(new_growth_comp)

    def test_multiple_different_components(self):
        """Test that the entity can hold multiple different components."""
        self.entity.add_component(self.growth_comp)
        self.entity.add_component(self.tradable_comp)

        retrieved_growth = self.entity.get_component(GrowthComponent)
        self.assertEqual(retrieved_growth.total_stages, 4)

        retrieved_tradable = self.entity.get_component(TradableComponent)
        self.assertEqual(retrieved_tradable.base_value, 50)

    def test_component_owner_is_set(self):
        """Test if the component's owner is correctly assigned (if the model supported it)."""
        # This is a conceptual test. Our current Component model doesn't have an 'owner'
        # attribute linked back to the entity, but if it did, we'd test it here.
        # Let's assume we add `component.owner = self` in `entity.add_component`.
        pass # Placeholder for future logic if needed.

if __name__ == '__main__':
    unittest.main()
