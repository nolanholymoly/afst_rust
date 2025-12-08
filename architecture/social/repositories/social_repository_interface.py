# architecture/social/repositories/social_repository_interface.py

from abc import ABC, abstractmethod
from typing import List, Optional
from ..dto.social_dto import LeaderboardDTO, GiftDTO, MailDTO, FarmVisitDTO

class ISocialRepository(ABC):
    """Интерфейс для работы с социальными данными в хранилище."""

    # --- Методы для лидербордов ---

    @abstractmethod
    def update_leaderboard_score(self, leaderboard_type: str, user_id: int, score: int) -> None:
        """Обновляет счет пользователя в лидерборде."""
        pass

    @abstractmethod
    def get_leaderboard(self, leaderboard_type: str, top_n: int) -> LeaderboardDTO:
        """Получает топ N игроков из лидерборда."""
        pass

    @abstractmethod
    def get_user_rank(self, leaderboard_type: str, user_id: int) -> int:
        """Получает ранг пользователя в лидерборде."""
        pass

    # --- Методы для подарков ---

    @abstractmethod
    def create_gift(self, gift_data: GiftDTO) -> GiftDTO:
        """Сохраняет отправленный подарок."""
        pass

    @abstractmethod
    def find_gift_by_id(self, gift_id: int) -> Optional[GiftDTO]:
        """Находит подарок по ID."""
        pass

    @abstractmethod
    def get_pending_gifts(self, user_id: int) -> List[GiftDTO]:
        """Получает неполученные подарки для пользователя."""
        pass

    @abstractmethod
    def mark_gift_as_claimed(self, gift_id: int) -> GiftDTO:
        """Помечает подарок как полученный."""
        pass

    # --- Методы для почты/сообщений ---

    @abstractmethod
    def create_mail(self, mail_data: MailDTO) -> MailDTO:
        """Сохраняет сообщение."""
        pass

    @abstractmethod
    def get_inbox(self, user_id: int, page: int, limit: int) -> List[MailDTO]:
        """Получает входящие сообщения пользователя."""
        pass

    @abstractmethod
    def mark_mail_as_read(self, mail_id: int) -> MailDTO:
        """Помечает сообщение как прочитанное."""
        pass

    @abstractmethod
    def delete_mail(self, mail_id: int) -> None:
        """Удаляет сообщение."""
        pass

    # --- Методы для посещений ---

    @abstractmethod
    def log_farm_visit(self, visit_data: FarmVisitDTO) -> None:
        """Записывает в лог посещение фермы другого игрока."""
        pass

    @abstractmethod
    def get_recent_visitors(self, user_id: int, limit: int) -> List[FarmVisitDTO]:
        """Получает список недавних посетителей фермы."""
        pass
