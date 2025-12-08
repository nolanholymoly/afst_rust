# architecture/core_data/dtos/plants_dto.py
from typing import List, Dict, Tuple

class PotatoDTO:
    """Сверхдетализированное определение Картофеля."""
    unit_id: int = 1001
    name: str = "Картофель"
    description: str = "Обычный картофель. Надежный источник пищи."
    rarity: str = "COMMON"
    grid_width: int = 1
    grid_height: int = 1

    # Экономика
    buy_price_coins: int = 10
    buy_price_gems: int = 0
    sell_price_coins: int = 25
    required_level: int = 1

    # Рост
    growth_time_stage1_seconds: int = 60
    growth_time_stage2_seconds: int = 120
    growth_time_stage3_seconds: int = 180
    total_growth_time_seconds: int = 360
    wither_time_after_grown_seconds: int = 3600

    # Урожай
    harvest_exp_reward: int = 5
    harvest_yield_item_id: int = 1002 # "Продукт-Картофель"
    harvest_yield_min_quantity: int = 1
    harvest_yield_max_quantity: int = 2
    bonus_yield_item_id: int = 1003 # "Золотой картофель"
    bonus_yield_chance_percent: float = 0.5

    # Взаимодействия
    required_soil_type: str = "NORMAL"
    water_needed_per_hour: float = 0.5

    # Модификаторы Погоды
    weather_growth_modifier_sunny: float = 1.0
    weather_growth_modifier_rainy: float = 1.2
    weather_growth_modifier_drought: float = 0.6

    # Уязвимости к Вредителям
    pest_vulnerability_greenfly_chance: float = 5.0
    pest_vulnerability_caterpillar_chance: float = 2.0
    # ... еще 20 полей для уязвимостей

    # Мутации
    mutation_possible: bool = True
    mutation_target_unit_id: int = 1004 # "Мутировавший картофель"
    mutation_chance_percent: float = 0.01
    mutation_required_item_id: int = 9001 # "Специальное удобрение"

    # Ассеты
    asset_path_seed: str = "/assets/plants/potato/seed.png"
    asset_path_stage1: str = "/assets/plants/potato/stage1.png"
    asset_path_stage2: str = "/assets/plants/potato/stage2.png"
    asset_path_grown: str = "/assets/plants/potato/grown.png"
    asset_path_withered: str = "/assets/plants/potato/withered.png"
    asset_path_sound_harvest: str = "/assets/sounds/harvest_potato.ogg"
    # ... еще 10+ полей для ассетов

class CarrotDTO:
    """Сверхдетализированное определение Моркови."""
    unit_id: int = 1005
    name: str = "Морковь"
    # ... и еще 50+ полей, аналогично Картофелю ...

# ... и так далее для СОТЕН других растений.
# Каждый класс будет занимать ~60 строк.
# 100 растений * 60 строк = 6000 строк кода только в этом файле.
