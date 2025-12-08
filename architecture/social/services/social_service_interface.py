# architecture/social/services/social_service_interface.py

from abc import ABC, abstractmethod
from typing import List
from ..dto.social_dto import LeaderboardDTO, GiftDTO, MailDTO, FarmVisitDTO, SendGiftRequest
# Нужны коннекторы к другим сервисам
from ...user.dto.user_dto import UserDTO
from ...inventory.dto.inventory_dto import ItemDTO

class IUserServiceConnector(ABC):
    @abstractmethod
    def are_friends(self, user_id1: int, user_id2: int) -> bool: pass

class IInventoryServiceConnector(ABC):
    @abstractmethod
    def add_item(self, user_id: int, item_id: int, quantity: int) -> bool: pass
    @abstractmethod
    def remove_item(self, user_id: int, item_id: int, quantity: int) -> bool: pass

class ISocialService(ABC):
    """Интерфейс для бизнес-логики социальных взаимодействий."""

    @abstractmethod
    def get_leaderboard(self, leaderboard_type: str) -> LeaderboardDTO:
        """Получает данные лидерборда."""
        pass

    @abstractmethod
    def send_gift(self, request: SendGiftRequest) -> GiftDTO:
        """Отправляет подарок другу. Проверяет дружбу и дневные лимиты."""
        pass

    @abstractmethod
    def claim_gift(self, user_id: int, gift_id: int) -> dict:
        """Получает подарок, добавляя предмет в инвентарь."""
        pass

    @abstractmethod
    def get_inbox_messages(self, user_id: int) -> List[MailDTO]:
        """Получает сообщения для пользователя."""
        pass

    @abstractmethod
    def send_system_mail_with_attachment(self, user_id: int, subject: str, body: str, items: dict) -> MailDTO:
        """Отправляет системное сообщение с вложением (например, награду)."""
        pass

    @abstractmethod
    def visit_farm(self, visitor_id: int, farm_owner_id: int) -> FarmVisitDTO:
        """Фиксирует посещение фермы."""
        pass

    @abstractmethod
    def perform_action_on_friend_farm(self, visitor_id: int, farm_owner_id: int, action: str, params: dict) -> dict:
        """Выполняет разрешенное действие на ферме друга (например, полив)."""
        pass

    @abstractmethod
    def publish_news_feed_event(self, user_id: int, event_type: str, message: str) -> None:
        """Публикует событие в новостную ленту друзей (например, 'User X достиг 10 уровня!')."""
        pass
