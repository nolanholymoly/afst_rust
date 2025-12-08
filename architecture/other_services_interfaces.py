# architecture/other_services_interfaces.py

from abc import ABC, abstractmethod
from typing import List, Dict, Any

# --- NotificationService ---
# Отвечает за отправку уведомлений игрокам по разным каналам.

class NotificationDTO:
    user_id: int
    message: str
    notification_type: str # 'in-game', 'push', 'email'
    payload: Dict[str, Any] # Дополнительные данные, например, {'action': 'open_gift', 'gift_id': 123}

class INotificationService(ABC):
    """Интерфейс сервиса уведомлений."""
    @abstractmethod
    def send_notification(self, notification: NotificationDTO) -> None:
        """Отправляет уведомление пользователю."""
        pass
    @abstractmethod
    def get_pending_in_game_notifications(self, user_id: int) -> List[NotificationDTO]:
        """Получает непрочитанные внутриигровые уведомления."""
        pass

# --- TaskService (может быть частью GameLogicService, но для масштаба выделен) ---
# Управляет системой достижений и ежедневных заданий.

class TaskDTO:
    id: int
    title: str
    progress: int
    target: int
    is_completed: bool

class ITaskService(ABC):
    """Интерфейс сервиса заданий и достижений."""
    @abstractmethod
    def get_user_tasks(self, user_id: int) -> List[TaskDTO]:
        """Получает список текущих заданий пользователя."""
        pass
    @abstractmethod
    def update_task_progress(self, user_id: int, event_type: str, value: int) -> None:
        """Обновляет прогресс задания на основе игрового события."""
        pass
    @abstractmethod
    def claim_task_reward(self, user_id: int, task_id: int) -> dict:
        """Выдает награду за выполненное задание."""
        pass

# --- AntiCheatService ---
# Анализирует действия игроков для выявления подозрительной активности.

class PlayerActionLogDTO:
    user_id: int
    action: str
    timestamp: float
    details: Dict[str, Any]

class IAntiCheatService(ABC):
    """Интерфейс сервиса для борьбы с читерством."""
    @abstractmethod
    def log_player_action(self, action_log: PlayerActionLogDTO) -> None:
        """Логирует действие игрока для последующего анализа."""
        pass
    @abstractmethod
    def analyze_actions_for_cheating(self, user_id: int) -> bool:
        """Анализирует последовательность действий на предмет читерства (например, спидхак)."""
        pass
    @abstractmethod
    def flag_suspicious_user(self, user_id: int, reason: str) -> None:
        """Помечает пользователя как подозрительного."""
        pass

# --- AnalyticsService ---
# Собирает и отправляет данные об игровых событиях в аналитические системы.

class AnalyticsEventDTO:
    event_name: str
    user_id: int
    timestamp: float
    properties: Dict[str, Any]

class IAnalyticsService(ABC):
    """Интерфейс сервиса аналитики."""
    @abstractmethod
    def track_event(self, event: AnalyticsEventDTO) -> None:
        """Отслеживает игровое событие."""
        pass

# --- AdminService ---
# Предоставляет API для внутреннего инструментария (админки).

class IAdminService(ABC):
    """Интерфейс для админских функций."""
    @abstractmethod
    def get_user_full_data(self, user_id: int) -> dict:
        """Получает полную информацию о пользователе, включая инвентарь, ферму и т.д."""
        pass
    @abstractmethod
    def ban_user(self, user_id: int, reason: str) -> None:
        """Блокирует пользователя."""
        pass
    @abstractmethod
    def grant_item_to_user(self, user_id: int, item_id: int, quantity: int) -> None:
        """Выдает предмет пользователю."""
        pass
    @abstractmethod
    def send_global_notification(self, message: str) -> None:
        """Отправляет уведомление всем игрокам."""
        pass
