# architecture/core/definitions/animals.py
from ..udl.unit_factory import UnitFactory
from ..udl.enums import *

# --- Глобальный Каталог Животных ---
ANIMALS_CATALOG = {}
factory = UnitFactory()

# --- Категория: ДОМАШНЯЯ ПТИЦА (Уровень 5-15) ---

# Курица (ID: 5001)
ANIMALS_CATALOG[5001] = factory.begin_unit(5001, "Курица", UnitType.ANIMAL) \
    .with_placement(lambda p: p.with_grid_size(2, 2)) \
    .with_purchase(lambda p: p.with_cost(CurrencyType.COINS, 50).requiring_level(5)) \
    .with_production(lambda p: p
        .with_production_cycle(3600) # Несет яйца каждый час
        .producing_item(5002, 1) # "Обычное яйцо"
        .with_bonus_product(5003, 1, 1.0) # 1% шанс снести "Золотое яйцо"
    ) \
    .with_feeding(lambda f: f # Компонент Кормления
        .requiring_food(AnimalFoodType.GRAIN)
        .with_consumption(1, 3600) # 1 ед. зерна в час
    ) \
    .with_happiness(lambda h: h # Компонент Счастья
        .with_base_happiness(70)
        .add_happiness_modifier("FED", 20)
        .add_happiness_modifier("NOT_FED", -50)
        .add_happiness_modifier("NEAR_FRIENDLY_ANIMAL", 10)
    ) \
    .with_aging(lambda a: a # Компонент Взросления
        .add_stage("CHICK", 86400) # Цыпленок, 24 часа
        .add_stage("ADULT", 604800) # Взрослая, 7 дней
        .add_stage("OLD", 259200) # Старая, 3 дня
        .with_production_modifier_for_stage("CHICK", 0.0)
        .with_production_modifier_for_stage("OLD", 0.5)
    ) \
    .end_unit()

# ... еще 10+ видов птиц (утки, голуби, страусы) ...

# --- Категория: ФЕРМЕРСКИЙ СКОТ (Уровень 10-25) ---

# Корова (ID: 6001)
ANIMALS_CATALOG[6001] = factory.begin_unit(6001, "Корова", UnitType.ANIMAL) \
    .with_placement(lambda p: p.with_grid_size(3, 3)) \
    .with_purchase(lambda p: p.with_cost(CurrencyType.COINS, 250).requiring_level(12)) \
    .with_production(lambda p: p
        .with_production_cycle(14400) # Дает молоко каждые 4 часа
        .producing_item(6002, 1) # "Бидон молока"
        .with_happiness_modifier(80, 100, 1.5) # При счастье 80-100 производит на 50% больше
    ) \
    .with_feeding(lambda f: f.requiring_food(AnimalFoodType.VEGETABLE).with_consumption(5, 14400)) \
    .with_happiness(lambda h: h.with_base_happiness(60)) \
    .with_breeding(lambda b: b # Компонент Размножения
        .with_partner_unit(6001)
        .with_breeding_time(86400) # 24 часа
        .with_offspring_unit(6001, 1, 95.0) # 95% шанс на обычного теленка
        .with_offspring_unit(6003, 1, 5.0) # 5% шанс на "Золотого бычка"
    ) \
    .end_unit()

# ... еще 15+ видов скота (свиньи, овцы, козы, лошади) ...

# ... и так далее для десятков других животных, включая мифических и редких.
# Общий объем файла будет насчитывать тысячи строк.
