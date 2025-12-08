# architecture/core_data/dtos/buildings_dto.py
from typing import List, Dict

class Bakery_Level1_DTO:
    """Сверхдетализированное определение Пекарни 1-го уровня."""
    unit_id: int = 7001
    level: int = 1
    name: str = "Пекарня (Ур. 1)"

    # Экономика
    build_price_coins: int = 10000
    required_level: int = 15

    # Апгрейд
    upgrade_to_level2_price_coins: int = 50000
    upgrade_duration_seconds: int = 3600

    # Производство
    available_production_lines: List[str] = ["BREAD"]

    # Рецепты
    recipe_bread_input_item_id: int = 1501 # Мука
    recipe_bread_input_quantity: int = 10
    recipe_bread_output_item_id: int = 1502 # Хлеб
    recipe_bread_output_quantity: int = 1
    recipe_bread_craft_time_seconds: int = 300

    # Рабочие
    worker_slots_available: int = 1
    worker_type_accepted: str = "baker_gnome"

    # Склад
    internal_storage_capacity: int = 100

    # ... и еще 30+ полей ...

class Bakery_Level2_DTO:
    """Сверхдетализированное определение Пекарни 2-го уровня."""
    unit_id: int = 7001
    level: int = 2
    name: str = "Пекарня (Ур. 2)"

    # Апгрейд
    upgrade_to_level3_price_gems: int = 100

    # Производство
    available_production_lines: List[str] = ["BREAD", "PIE"]

    # Рецепты (добавляется новый)
    recipe_pie_input_item_id: int = 1503 # Фрукты
    # ...

    # Рабочие
    worker_slots_available: int = 1 # Не меняется

    # ... и еще 40+ полей ...

# ... и так далее для ВСЕХ уровней ВСЕХ построек ...
# 20 построек * 5 уровней * 60 строк = 6000 строк кода.
