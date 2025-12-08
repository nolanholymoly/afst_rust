# architecture/core/definitions/plants.py
from ..udl.unit_factory import UnitFactory
from ..udl.enums import *

# --- Глобальный Каталог Растений ---
# Этот файл будет содержать определения для СОТЕН растений.
# Каждое определение - это блок кода на 20-50 строк, что в итоге даст >10 000 строк.
PLANTS_CATALOG = {}
factory = UnitFactory()

# --- Категория: ОБЫЧНЫЕ ОВОЩИ (Уровень 1-10) ---

# Картофель (ID: 1001)
PLANTS_CATALOG[1001] = factory.begin_unit(1001, "Картофель", UnitType.PLANT) \
    .with_placement(lambda p: p.with_grid_size(1, 1)) \
    .with_purchase(lambda p: p.with_cost(CurrencyType.COINS, 10).requiring_level(1)) \
    .with_growth(lambda g: g
        .add_stage(60, AssetType.SPRITE_GROWTH_STAGE_1)
        .add_stage(120, AssetType.SPRITE_GROWTH_STAGE_2)
        .add_stage(180, AssetType.SPRITE_GROWN)
        .with_weather_modifier(WeatherType.RAINY, 1.1)
        .with_weather_modifier(WeatherType.DROUGHT, 0.7)
        .with_pest_vulnerability(PestType.GREENFLY, 5.0, "growth_slowdown_10_percent")
    ) \
    .with_harvest(lambda h: h
        .yielding_item(1002, 1) # ID "Картофеля-продукта"
        .with_bonus_item(1003, 1, 0.5) # Шанс 0.5% получить "Золотой картофель"
        .awarding_experience(5)
    ) \
    .end_unit()

# ... еще 20+ обычных овощей ...

# --- Категория: РЕДКИЕ ЦВЕТЫ (Уровень 15+) ---

# Лунный Тюльпан (ID: 2001)
PLANTS_CATALOG[2001] = factory.begin_unit(2001, "Лунный Тюльпан", UnitType.PLANT) \
    .with_placement(lambda p: p.with_grid_size(1, 1)) \
    .with_purchase(lambda p: p.with_cost(CurrencyType.GEMS, 5).requiring_level(15)) \
    .with_growth(lambda g: g
        .add_stage(1800, AssetType.SPRITE_GROWTH_STAGE_1) # Растет 30 минут
        .add_stage(3600, AssetType.SPRITE_GROWN) # Еще час
        .with_growth_condition("GROWS_ONLY_AT_NIGHT") # Специальное свойство
    ) \
    .with_harvest(lambda h: h
        .yielding_item(2002, 1) # "Лепесток лунного тюльпана"
        .awarding_experience(150)
    ) \
    .with_aesthetic(lambda a: a # Компонент "Эстетики"
        .providing_bonus("FRIENDSHIP_POINTS_BOOST", 0.05) # Дает +5% к очкам дружбы
        .with_radius(3)
    ) \
    .end_unit()

# ... еще 15+ редких цветов ...

# --- Категория: МАГИЧЕСКИЕ РАСТЕНИЯ (Уровень 30+) ---

# Мерцающий Корень (ID: 3001)
PLANTS_CATALOG[3001] = factory.begin_unit(3001, "Мерцающий Корень", UnitType.PLANT) \
    .with_placement(lambda p: p.with_grid_size(2, 2)) \
    .with_purchase(lambda p: p.with_cost(CurrencyType.COINS, 5000).requiring_quest_completion(178)) \
    .with_growth(lambda g: g
        .add_stage(14400, AssetType.SPRITE_GROWN) # Растет 4 часа
        .with_soil_requirement(SoilType.FERTILE)
    ) \
    .with_harvest(lambda h: h
        .yielding_item(3002, 1) # "Пыльца мерцающего корня"
        .awarding_experience(500)
    ) \
    .with_mutation(lambda m: m # Компонент "Мутации"
        .can_mutate_into(3003, 0.1) # Шанс 0.1% мутировать в "Кристаллический лотос"
        .with_condition("DURING_FULL_MOON_EVENT")
    ) \
    .end_unit()

# ... еще 10+ магических растений ...

# --- Категория: ФРУКТОВЫЕ ДЕРЕВЬЯ (Многоразовый сбор) ---

# Яблоня (ID: 4001)
PLANTS_CATALOG[4001] = factory.begin_unit(4001, "Яблоня", UnitType.PLANT) \
    .with_placement(lambda p: p.with_grid_size(3, 3)) \
    .with_purchase(lambda p: p.with_cost(CurrencyType.COINS, 1000).requiring_level(20)) \
    .with_growth(lambda g: g # Стадии роста самого дерева
        .add_stage(86400, AssetType.SPRITE_GROWTH_STAGE_1) # 24 часа
        .add_stage(86400, AssetType.SPRITE_GROWN)
    ) \
    .with_regrowable_harvest(lambda rh: rh # Компонент многоразового сбора
        .with_regrowth_time(14400) # Плоды созревают каждые 4 часа
        .yielding_item(4002, 5) # 5 яблок
        .awarding_experience(50)
    ) \
    .end_unit()

# ... и так далее для сотен других растений, деревьев, цветов, овощей ...
# Каждая категория будет содержать десятки уникальных юнитов,
# доводя общий объем файла до требуемых тысяч строк.
