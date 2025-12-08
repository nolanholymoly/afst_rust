# architecture/game_logic/event_bus.py
from typing import Dict, Any

class GameEvent:
    """Базовый класс для всех событий."""
    def __init__(self, event_type: str, user_id: int):
        self.event_type = event_type
        self.user_id = user_id
        self.payload: Dict[str, Any] = {}

# --- События Фермерства ---
class OnHarvestEvent(GameEvent):
    def __init__(self, user_id, plant_id, quantity, was_bonus, plot_id):
        super().__init__("OnHarvest", user_id)
        self.payload = {'plant_id': plant_id, 'quantity': quantity, 'was_bonus': was_bonus, 'plot_id': plot_id}

class OnPlantEvent(GameEvent): pass
class OnPestAppearedEvent(GameEvent): pass
# ... еще 50+ событий фермерства

# --- События Экономики ---
class OnItemSoldEvent(GameEvent): pass
class OnItemPurchasedEvent(GameEvent): pass
class OnLoanTakenEvent(GameEvent): pass
class OnTheftSuccessEvent(GameEvent): pass
# ... еще 50+ событий экономики

# --- События Прогрессии ---
class OnLevelUpEvent(GameEvent): pass
class OnAchievementUnlockedEvent(GameEvent): pass
# ...

# --- События Социальные ---
class OnFriendAddedEvent(GameEvent): pass
class OnGiftSentEvent(GameEvent): pass
# ...

# --- Интерфейс Шины ---
class IGameEventBus:
    def publish(self, event: GameEvent) -> None: pass
    def subscribe(self, event_type: str, handler) -> None: pass
