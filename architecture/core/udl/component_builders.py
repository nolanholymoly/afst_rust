# architecture/core/udl/component_builders.py
from typing import List, Dict, Tuple, Self
from .enums import *

# --- Абстракции ---

class IComponent: pass

# --- "Строители" для Компонентов ---

class PlacementComponentBuilder:
    def __init__(self):
        self._grid_size = (1, 1)

    def with_grid_size(self, width: int, height: int) -> Self:
        self._grid_size = (width, height)
        return self

    def build(self) -> 'PlacementComponent':
        # ... возвращает экземпляр PlacementComponent с заданными параметрами
        pass

class PurchaseComponentBuilder:
    def __init__(self):
        self._costs = {}
        self._required_level = 1
        self._required_quest = None

    def with_cost(self, currency: CurrencyType, amount: int) -> Self:
        self._costs[currency] = amount
        return self

    def requiring_level(self, level: int) -> Self:
        self._required_level = level
        return self

    def requiring_quest_completion(self, quest_id: int) -> Self:
        self._required_quest = quest_id
        return self

    def build(self) -> 'PurchaseComponent': pass

class GrowthComponentBuilder:
    def __init__(self):
        self._stages = []
        self._weather_modifiers = {}
        self._pest_vulnerabilities = {}

    def add_stage(self, duration_seconds: int, asset: AssetType) -> Self:
        self._stages.append({'duration': duration_seconds, 'asset': asset})
        return self

    def with_weather_modifier(self, weather: WeatherType, growth_multiplier: float) -> Self:
        self._weather_modifiers[weather] = growth_multiplier
        return self

    def with_pest_vulnerability(self, pest: PestType, chance: float, effect: str) -> Self:
        self._pest_vulnerabilities[pest] = {'chance': chance, 'effect': effect}
        return self

    def build(self) -> 'GrowthComponent': pass

class ProductionComponentBuilder:
    def __init__(self):
        self._cycle_time = 3600
        self._base_product = None
        self._bonus_products = []
        self._happiness_modifier = {}

    def with_production_cycle(self, seconds: int) -> Self:
        self._cycle_time = seconds
        return self

    def producing_item(self, item_id: int, quantity: int) -> Self:
        self._base_product = {'item_id': item_id, 'quantity': quantity}
        return self

    def with_bonus_product(self, item_id: int, quantity: int, chance: float) -> Self:
        self._bonus_products.append({'item_id': item_id, 'quantity': quantity, 'chance': chance})
        return self

    def with_happiness_modifier(self, min_happiness: int, max_happiness: int, production_multiplier: float) -> Self:
        self._happiness_modifier[(min_happiness, max_happiness)] = production_multiplier
        return self

    def build(self) -> 'ProductionComponent': pass

# ... и так далее, десятки других "строителей" для каждого аспекта игры:
# AssetComponentBuilder, TheftComponentBuilder, BreedingComponentBuilder,
# MiningComponentBuilder, CraftingRecipeBuilder, и т.д.
# Каждый "строитель" будет иметь от 5 до 20 методов `with_...` для тончайшей настройки.
