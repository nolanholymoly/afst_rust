# architecture/core/definitions/buildings.py
from ..udl.unit_factory import UnitFactory
from ..udl.enums import *

# --- Глобальный Каталог Построек ---
BUILDINGS_CATALOG = {}
factory = UnitFactory()

# --- Категория: ПРОИЗВОДСТВЕННЫЕ ПОСТРОЙКИ ---

# Пекарня (ID: 7001)
BUILDINGS_CATALOG[7001] = factory.begin_unit(7001, "Пекарня", UnitType.BUILDING) \
    .with_placement(lambda p: p.with_grid_size(4, 4)) \
    .with_purchase(lambda p: p.with_cost(CurrencyType.COINS, 10000).requiring_level(15)) \
    .with_upgrades(lambda u: u # Компонент Улучшений
        .add_level(2, {'coins': 50000}, "unlocks_pie_production_line")
        .add_level(3, {'gems': 100}, "adds_worker_slot")
    ) \
    .with_crafting_station(lambda cs: cs # Компонент Производственных Линий
        .add_production_line("BREAD", 1, "bread_recipe_book") # Уровень 1, требуется книга рецептов
        .add_production_line("PIE", 2, "pie_recipe_book") # Уровень 2
    ) \
    .with_worker_slots(lambda ws: ws # Компонент Слотов для Рабочих
        .add_slot(1, "baker_gnome") # 1 слот на уровне 1
        .add_slot(3, "baker_gnome") # +1 слот на уровне 3
        .with_efficiency_bonus_per_worker(0.1) # +10% скорости за каждого рабочего
    ) \
    .with_storage(lambda s: s # Компонент Внутреннего Склада
        .with_capacity(100)
        .add_accepted_item_type("flour")
        .add_accepted_item_type("eggs")
    ) \
    .end_unit()

# ... еще 20+ производственных построек (сыроварня, ткацкая мастерская и т.д.) ...

# --- Категория: ХРАНИЛИЩА ---

# Амбар (ID: 8001)
BUILDINGS_CATALOG[8001] = factory.begin_unit(8001, "Амбар", UnitType.BUILDING) \
    .with_placement(lambda p: p.with_grid_size(5, 5)) \
    .with_purchase(lambda p: p.with_cost(CurrencyType.COINS, 5000).requiring_level(10)) \
    .with_upgrades(lambda u: u
        .add_level(2, {'coins': 20000}, "storage_capacity_plus_100")
        .add_level(3, {'coins': 100000}, "storage_capacity_plus_250")
        # ... до 10 уровня
    ) \
    .with_global_storage(lambda gs: gs # Компонент Расширения Глобального Хранилища
        .increases_storage_type("PLANTS")
        .with_capacity_bonus_per_level({1: 50, 2: 150, 3: 400})
    ) \
    .end_unit()

# ... и так далее для десятков других построек ...
