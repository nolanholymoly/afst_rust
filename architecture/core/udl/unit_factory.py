# architecture/core/udl/unit_factory.py
from typing import Dict
from .enums import *
from .component_builders import *

class Unit:
    """Финальный класс, представляющий собой полностью определенный юнит."""
    def __init__(self, unit_id: int, name: str, unit_type: UnitType):
        self.unit_id = unit_id
        self.name = name
        self.unit_type = unit_type
        self.components: Dict[str, IComponent] = {}

    def add_component(self, component: IComponent):
        self.components[component.__class__.__name__] = component
        return self

class UnitFactory:
    """Фабрика для создания игровых юнитов с использованием UDL."""

    def __init__(self):
        self._current_unit = None

    def begin_unit(self, unit_id: int, name: str, unit_type: UnitType) -> 'UnitFactory':
        self._current_unit = Unit(unit_id, name, unit_type)
        return self

    def with_placement(self, config: callable[[PlacementComponentBuilder], None]) -> 'UnitFactory':
        builder = PlacementComponentBuilder()
        config(builder)
        self._current_unit.add_component(builder.build())
        return self

    def with_purchase(self, config: callable[[PurchaseComponentBuilder], None]) -> 'UnitFactory':
        builder = PurchaseComponentBuilder()
        config(builder)
        self._current_unit.add_component(builder.build())
        return self

    def with_growth(self, config: callable[[GrowthComponentBuilder], None]) -> 'UnitFactory':
        builder = GrowthComponentBuilder()
        config(builder)
        self._current_unit.add_component(builder.build())
        return self

    def with_production(self, config: callable[[ProductionComponentBuilder], None]) -> 'UnitFactory':
        builder = ProductionComponentBuilder()
        config(builder)
        self._current_unit.add_component(builder.build())
        return self

    # ... и так далее, методы `with_...` для каждого "строителя" компонентов

    def end_unit(self) -> Unit:
        if self._current_unit is None:
            raise Exception("Unit creation not started. Call begin_unit() first.")
        final_unit = self._current_unit
        self._current_unit = None
        return final_unit

# --- Пример использования в будущем ---
# factory = UnitFactory()
# potato = factory.begin_unit(101, "Картофель", UnitType.PLANT) \
#     .with_placement(lambda p: p.with_grid_size(1, 1)) \
#     .with_purchase(lambda p: p.with_cost(CurrencyType.COINS, 10).requiring_level(1)) \
#     .with_growth(lambda g: g.add_stage(60, AssetType.SPRITE_GROWTH_STAGE_1) \
#                              .add_stage(180, AssetType.SPRITE_GROWN) \
#                              .with_weather_modifier(WeatherType.RAINY, 1.2)) \
#     .end_unit()
