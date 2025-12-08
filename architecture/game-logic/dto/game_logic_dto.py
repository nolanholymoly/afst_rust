# architecture/game-logic/dto/game_logic_dto.py

from typing import List, Dict, Any, Optional
from datetime import datetime

class GameActionDTO:
    """Базовый DTO для любого действия игрока."""
    user_id: int
    action_type: str # 'harvest', 'plant', 'collect_animal_product'
    timestamp: datetime

class HarvestActionResultDTO:
    """Результат действия по сбору урожая."""
    user_id: int
    plot_id: int
    success: bool
    experience_gained: int
    items_added: Dict[int, int] # {item_id: quantity}
    triggered_events: List[str] # Например, ['quest_progress:potato_harvest']

class CollectAnimalProductResultDTO:
    """Результат сбора продукции с животных."""
    user_id: int
    building_id: int
    success: bool
    experience_gained: int
    items_added: Dict[int, int]

class QuestObjectiveDTO:
    """Представление одной цели в квесте."""
    id: str
    description: str
    target_count: int
    current_count: int
    is_completed: bool

class QuestDTO:
    """Представление квеста."""
    id: int
    title: str
    description: str
    status: str # 'locked', 'available', 'in_progress', 'completed'
    objectives: List[QuestObjectiveDTO]
    rewards: Dict[str, Any] # {'experience': 100, 'items': {123: 5}}

class TimedEventDTO:
    """Представление запланированного события (например, созревание урожая)."""
    event_id: str
    user_id: int
    event_type: str # 'growth_complete', 'construction_complete'
    payload: Dict[str, Any]
    execute_at: datetime

# --- Запросы ---

class PlayerActionRequest:
    """Общий запрос на выполнение игрового действия."""
    user_id: int
    action_type: str
    params: Dict[str, Any] # {'plot_id': 1, 'seed_id': 2}

class AcceptQuestRequest:
    """Запрос на принятие квеста."""
    user_id: int
    quest_id: int

class CompleteQuestRequest:
    """Запрос на завершение квеста и получение награды."""
    user_id: int
    quest_id: int
