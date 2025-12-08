# architecture/social/controllers/social_controller_interface.py

from abc import ABC, abstractmethod
# from flask import request, Response

class ISocialController(ABC):
    """Интерфейс для API-контроллера, управляющего социальными функциями."""

    @abstractmethod
    def get_leaderboard(self, leaderboard_type: str) -> 'Response':
        """
        GET /leaderboards/{leaderboard_type}
        Получает данные лидерборда.
        """
        pass

    @abstractmethod
    def send_gift(self, request) -> 'Response':
        """
        POST /gifts
        Отправляет подарок другу.
        Тело запроса: SendGiftRequest
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def get_gifts(self, request) -> 'Response':
        """
        GET /gifts
        Получает список ожидающих подарков для текущего пользователя.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def claim_gift(self, gift_id: int, request) -> 'Response':
        """
        POST /gifts/{gift_id}/claim
        Получает подарок.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def get_mail(self, request) -> 'Response':
        """
        GET /mail
        Получает входящие сообщения для пользователя.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def send_mail(self, request) -> 'Response':
        """
        POST /mail
        Отправляет сообщение другому пользователю.
        Тело запроса: SendMailRequest
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def mark_mail_as_read(self, mail_id: int, request) -> 'Response':
        """
        PUT /mail/{mail_id}/read
        Помечает сообщение как прочитанное.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def visit_farm(self, user_id: int, request) -> 'Response':
        """
        POST /visits/{user_id}
        Фиксирует посещение фермы пользователя.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def get_news_feed(self, request) -> 'Response':
        """
        GET /newsfeed
        Получает новостную ленту для пользователя.
        Требует аутентификации.
        """
        pass
