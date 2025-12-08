# tests/chronos_biosphere/test_simulation.py

import unittest
import time
from unittest.mock import Mock, MagicMock

from chronos_biosphere.services import (
    GlobalClock, HeapScheduleQueue, DefaultAnimalHungerSystem,
    SimpleHarvestYieldCalculator
)
from chronos_biosphere.models import AnimalComponent
from genesis_engine.models import Entity, GrowthComponent, TradableComponent, LifecycleComponent
from chronos_biosphere.exceptions import InvalidTimeOperationError, EventNotFoundError


class TestSimulationServices(unittest.TestCase):
    """
    Tests for the core simulation services in the Chronos & Biosphere module.
    """

    def setUp(self):
        """Set up a clean environment for each test."""
        self.clock = GlobalClock()
        self.queue = HeapScheduleQueue(self.clock)
        self.hunger_system = DefaultAnimalHungerSystem()

    def test_schedule_event_in_future(self):
        """Test scheduling a valid event."""
        execution_time = self.clock.get_current_time() + 0.1
        event_id = self.queue.schedule_event(execution_time, lambda: "executed")
        self.assertIn("event_", event_id)
        self.assertEqual(len(self.queue._events), 1)

    def test_schedule_event_in_past_raises_error(self):
        """Test that scheduling an event in the past fails."""
        execution_time = self.clock.get_current_time() - 10
        with self.assertRaises(InvalidTimeOperationError):
            self.queue.schedule_event(execution_time, lambda: None)

    def test_get_next_events_and_execution(self):
        """Test that events are retrieved and can be executed only when due."""
        # This callback will be mocked to see if it's called
        mock_callback = Mock()

        # Schedule one event in the near future and one further out
        self.queue.schedule_event(self.clock.get_current_time() + 0.05, mock_callback, "arg1")
        self.queue.schedule_event(self.clock.get_current_time() + 1.0, lambda: None)

        # Immediately, no events should be due
        due_events = self.queue.get_next_events()
        self.assertEqual(len(due_events), 0)
        mock_callback.assert_not_called()

        # Wait until the first event is due
        time.sleep(0.06)

        due_events = self.queue.get_next_events()
        self.assertEqual(len(due_events), 1)

        # Execute the callback from the retrieved event
        event = due_events[0]
        event.callback(*event.args, **event.kwargs)

        # Check that the mock was called correctly
        mock_callback.assert_called_once_with("arg1")

        # The queue should still have one event left
        self.assertEqual(len(self.queue._events), 1)

    def test_cancel_event(self):
        """Test cancelling a scheduled event."""
        mock_callback = Mock()
        execution_time = self.clock.get_current_time() + 0.1
        event_id = self.queue.schedule_event(execution_time, mock_callback)

        cancelled = self.queue.cancel_event(event_id)
        self.assertTrue(cancelled)

        # Wait for the event to be due
        time.sleep(0.11)

        # The event should be popped but not returned as it's cancelled
        due_events = self.queue.get_next_events()
        self.assertEqual(len(due_events), 0)
        mock_callback.assert_not_called()

    def test_cancel_non_existent_event_raises_error(self):
        """Test that cancelling a fake event ID raises an error."""
        with self.assertRaises(EventNotFoundError):
            self.queue.cancel_event("fake_id")

    def test_animal_hunger_update(self):
        """Test the basic hunger increase over time."""
        entity = Entity(entity_id="cow_1", blueprint_id="bp_cow", name="Bessie")
        animal_comp = AnimalComponent()
        entity.add_component(animal_comp)
        self.assertEqual(animal_comp.hunger, 0)

        # Simulate 2 hours passing
        time_delta_seconds = 7200
        self.hunger_system.update_hunger(entity, time_delta_seconds)

        expected_hunger = self.hunger_system.HUNGER_RATE_PER_HOUR * 2
        self.assertAlmostEqual(animal_comp.hunger, expected_hunger)
        self.assertLessEqual(animal_comp.hunger, 100)

    def test_hunger_produces_penalty(self):
        """Test that high hunger correctly reduces the productivity modifier."""
        entity = Entity(entity_id="cow_1", blueprint_id="bp_cow", name="Bessie")
        animal_comp = AnimalComponent()
        entity.add_component(animal_comp)

        self.assertEqual(self.hunger_system.get_productivity_modifier(entity), 1.0)

        animal_comp.hunger = 60
        self.assertEqual(self.hunger_system.get_productivity_modifier(entity), 0.8)

        animal_comp.hunger = 90
        self.assertEqual(self.hunger_system.get_productivity_modifier(entity), 0.5)

    @unittest.mock.patch('chronos_biosphere.services.random.uniform', return_value=1.0)
    def test_harvest_yield_calculation(self, mock_uniform):
        """Test the harvest yield calculator logic."""
        # Create a real entity with the necessary components
        entity = Entity(entity_id="plant_1", blueprint_id="bp_corn", name="Corn")
        entity.add_component(GrowthComponent(current_stage=4, total_stages=4))
        entity.add_component(TradableComponent(base_value=200))

        calculator = SimpleHarvestYieldCalculator()

        # Test with no skills (randomness is patched to be 1.0)
        yield_amount = calculator.calculate_yield(entity, {})
        self.assertEqual(yield_amount, 20) # (200 / 10) * 1.0

        # Test with botany skill
        skills = {"botany": 10} # 10% bonus
        yield_with_skill = calculator.calculate_yield(entity, skills)
        self.assertEqual(yield_with_skill, 22) # 20 * (1 + 0.10)

        # Test that yield with skill is greater
        self.assertGreater(yield_with_skill, yield_amount)

        # Test harvesting a plant that is not fully grown
        entity.get_component(GrowthComponent).current_stage = 3
        yield_not_grown = calculator.calculate_yield(entity, {})
        self.assertEqual(yield_not_grown, 0)

if __name__ == '__main__':
    unittest.main()
