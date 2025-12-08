# architecture/user/controllers/user_controller_interface.py

from abc import ABC, abstractmethod
# В реальной реализации здесь были бы импорты фреймворка, например, Flask или FastAPI
# from flask import request, Response

class IUserController(ABC):
    """Интерфейс для API-контроллера, управляющего пользователями."""

    @abstractmethod
    def register(self, request) -> 'Response':
        """
        POST /users/register
        Регистрирует нового пользователя.
        Тело запроса: CreateUserRequest
        """
        pass

    @abstractmethod
    def login(self, request) -> 'Response':
        """
        POST /users/login
        Аутентифицирует пользователя.
        Тело запроса: UserAuthRequest
        """
        pass

    @abstractmethod
    def logout(self, request) -> 'Response':
        """
        POST /users/logout
        Завершает текущую сессию пользователя.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def refresh_auth_token(self, request) -> 'Response':
        """
        POST /users/refresh_token
        Обновляет access token.
        Тело запроса: {'refresh_token': '...'}
        """
        pass

    @abstractmethod
    def get_current_user(self, request) -> 'Response':
        """
        GET /users/me
        Получает информацию о текущем аутентифицированном пользователе.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def get_user_by_id(self, user_id: int) -> 'Response':
        """
        GET /users/{user_id}
        Получает публичную информацию о пользователе по ID.
        """
        pass

    @abstractmethod
    def update_current_user(self, request) -> 'Response':
        """
        PUT /users/me
        Обновляет данные текущего пользователя.
        Тело запроса: UpdateUserRequest
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def get_user_profile(self, user_id: int) -> 'Response':
        """
        GET /users/{user_id}/profile
        Получает профиль пользователя.
        """
        pass

    @abstractmethod
    def update_current_user_profile(self, request) -> 'Response':
        """
        PUT /users/me/profile
        Обновляет профиль текущего пользователя.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def get_friends(self, user_id: int) -> 'Response':
        """
        GET /users/{user_id}/friends
        Получает список друзей пользователя.
        """
        pass

    @abstractmethod
    def send_friend_request(self, to_user_id: int, request) -> 'Response':
        """
        POST /users/{to_user_id}/friend-request
        Отправляет запрос на добавление в друзья.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def get_friend_requests(self, request) -> 'Response':
        """
        GET /users/me/friend-requests
        Получает входящие и исходящие запросы на дружбу.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def respond_to_friend_request(self, request_id: int, request) -> 'Response':
        """
        PUT /users/me/friend-requests/{request_id}
        Принимает или отклоняет запрос на дружбу.
        Тело запроса: {'action': 'accept' | 'reject'}
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def remove_friend(self, friend_id: int, request) -> 'Response':
        """
        DELETE /users/me/friends/{friend_id}
        Удаляет друга.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def block_user(self, user_id: int, request) -> 'Response':
        """
        POST /users/{user_id}/block
        Блокирует пользователя.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def unblock_user(self, user_id: int, request) -> 'Response':
        """
        DELETE /users/{user_id}/block
        Разблокирует пользователя.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def get_blocked_users(self, request) -> 'Response':
        """
        GET /users/me/blocked
        Получает список заблокированных пользователей.
        Требует аутентификации.
        """
        pass
