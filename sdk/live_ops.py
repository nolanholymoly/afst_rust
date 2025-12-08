# sdk/live_ops.py
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional

class ILiveOpsManager(ABC):
    """
    Интерфейс для управления "живыми" операциями в игре (LiveOps).
    Позволяет гейм-мастерам и администраторам запускать ивенты,
    рассылать подарки, изменять игровые параметры и т.д. в реальном времени.
    """

    @abstractmethod
    def start_event(self, event_name: str, parameters: Dict[str, Any], duration_hours: int) -> str:
        """
        Запускает глобальное игровое событие (например, "x2 урожай картофеля").
        Возвращает ID запущенного события.
        """
        pass

    @abstractmethod
    def stop_event(self, event_id: str) -> bool:
        """
        Досрочно останавливает игровое событие.
        """
        pass

    @abstractmethod
    def get_active_events(self) -> List[Dict[str, Any]]:
        """
        Возвращает список всех активных в данный момент событий.
        """
        pass

    @abstractmethod
    def send_gift_to_all_users(self, item_id: int, quantity: int, message: str) -> bool:
        """
        Отправляет подарок (предметы, валюту) всем активным пользователям.
        """
        pass

    @abstractmethod
    def send_gift_to_segment(self, user_segment_query: Dict[str, Any], item_id: int, quantity: int, message: str) -> bool:
        """
        Отправляет подарок определенному сегменту пользователей.
        Например, {'level_min': 10, 'level_max': 20, 'last_login_days_ago_max': 7}
        """
        pass

    @abstractmethod
    def broadcast_message(self, message: str, target_users: Optional[List[int]] = None) -> None:
        """
        Отправляет широковещательное сообщение всем онлайн-игрокам или определенному списку.
        """
        pass
