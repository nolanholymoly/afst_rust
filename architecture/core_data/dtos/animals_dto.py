# architecture/core_data/dtos/animals_dto.py
from typing import List, Dict

class ChickenDTO:
    """Сверхдетализированное определение Курицы."""
    unit_id: int = 5001
    name: str = "Курица"
    description: str = "Классическая несушка."
    rarity: str = "COMMON"
    grid_width: int = 2
    grid_height: int = 2

    # Экономика
    buy_price_coins: int = 50
    required_level: int = 5

    # Жизненный цикл
    age_chick_seconds: int = 86400 # 24 часа
    age_adult_seconds: int = 604800 # 7 дней
    age_old_seconds: int = 259200 # 3 дня

    # Производство
    production_cycle_seconds: int = 3600 # 1 час
    production_item_id: int = 5002 # "Яйцо"
    production_quantity: int = 1
    production_modifier_old_age_percent: float = 0.5 # Старые куры несут в 2 раза меньше

    # Кормление
    food_type_required: str = "GRAIN"
    food_consumption_per_cycle: int = 1

    # Счастье
    base_happiness: int = 70
    happiness_modifier_fed_bonus: int = 20
    happiness_modifier_hungry_penalty: int = -50
    happiness_modifier_near_friend_bonus: int = 10

    # Влияние счастья
    happiness_production_bonus_threshold: int = 80 # Счастье > 80
    happiness_production_bonus_multiplier: float = 1.2 # +20% к скорости производства

    # Размножение
    breeding_possible: bool = True
    breeding_partner_unit_id: int = 5001 # Нужна другая курица
    breeding_time_seconds: int = 43200 # 12 часов
    breeding_offspring_unit_id: int = 5001
    breeding_rare_offspring_unit_id: int = 5003 # "Золотая курица"
    breeding_rare_offspring_chance_percent: float = 1.0

    # Воровство
    theft_possible: bool = True
    theft_base_chance_percent: float = 10.0

    # Ассеты
    asset_path_chick: str = "/assets/animals/chicken/chick.png"
    asset_path_adult: str = "/assets/animals/chicken/adult.png"
    asset_path_old: str = "/assets/animals/chicken/old.png"
    # ... и еще 20+ полей для ассетов и звуков

class CowDTO:
    """Сверхдетализированное определение Коровы."""
    unit_id: int = 6001
    name: str = "Корова"
    # ... и еще 50+ полей ...

# ... и так далее для СОТЕН других животных.
# 50 животных * 60 строк = 3000 строк кода.
