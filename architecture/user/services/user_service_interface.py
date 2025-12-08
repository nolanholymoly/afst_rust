# architecture/user/services/user_service_interface.py

from abc import ABC, abstractmethod
from typing import List, Optional
from ..dto.user_dto import (
    UserDTO, UserProfileDTO, CreateUserRequest, UpdateUserRequest,
    UserAuthRequest, UserAuthResponse, FriendRequestDTO, BlockedUserDTO, UserSessionDTO
)

class IUserService(ABC):
    """Интерфейс для бизнес-логики управления пользователями."""

    @abstractmethod
    def register_user(self, user_data: CreateUserRequest) -> UserDTO:
        """Регистрирует нового пользователя."""
        pass

    @abstractmethod
    def login_user(self, auth_data: UserAuthRequest) -> UserAuthResponse:
        """Аутентифицирует пользователя и возвращает токен."""
        pass

    @abstractmethod
    def logout_user(self, user_id: int, session_id: str) -> None:
        """Завершает сессию пользователя."""
        pass

    @abstractmethod
    def refresh_token(self, refresh_token: str) -> UserAuthResponse:
        """Обновляет access token, используя refresh token."""
        pass

    @abstractmethod
    def get_user_by_id(self, user_id: int) -> Optional[UserDTO]:
        """Получает пользователя по ID."""
        pass

    @abstractmethod
    def update_user(self, user_id: int, user_data: UpdateUserRequest) -> UserDTO:
        """Обновляет данные пользователя."""
        pass

    @abstractmethod
    def delete_user_account(self, user_id: int) -> None:
        """Удаляет аккаунт пользователя."""
        pass

    @abstractmethod
    def get_user_profile(self, user_id: int) -> Optional[UserProfileDTO]:
        """Получает профиль пользователя."""
        pass

    @abstractmethod
    def update_user_profile(self, user_id: int, profile_data: dict) -> UserProfileDTO:
        """Обновляет профиль пользователя."""
        pass

    @abstractmethod
    def send_friend_request(self, from_user_id: int, to_user_id: int) -> FriendRequestDTO:
        """Отправляет запрос на добавление в друзья."""
        pass

    @abstractmethod
    def accept_friend_request(self, request_id: int) -> None:
        """Принимает запрос на добавление в друзья."""
        pass

    @abstractmethod
    def reject_friend_request(self, request_id: int) -> None:
        """Отклоняет запрос на добавление в друзья."""
        pass

    @abstractmethod
    def remove_friend(self, user_id: int, friend_id: int) -> None:
        """Удаляет друга."""
        pass

    @abstractmethod
    def get_friend_list(self, user_id: int) -> List[UserDTO]:
        """Получает список друзей."""
        pass

    @abstractmethod
    def block_user(self, user_id: int, blocked_user_id: int) -> BlockedUserDTO:
        """Блокирует другого пользователя."""
        pass

    @abstractmethod
    def unblock_user(self, user_id: int, blocked_user_id: int) -> None:
        """Разблокирует пользователя."""
        pass

    @abstractmethod
    def get_blocked_users(self, user_id: int) -> List[BlockedUserDTO]:
        """Получает список заблокированных пользователей."""
        pass

    @abstractmethod
    def validate_session(self, access_token: str) -> Optional[UserSessionDTO]:
        """Проверяет валидность сессии по токену."""
        pass

    @abstractmethod
    def get_user_sessions(self, user_id: int) -> List[UserSessionDTO]:
        """Получает список активных сессий пользователя."""
        pass

    @abstractmethod
    def terminate_session(self, user_id: int, session_id: str) -> None:
        """Принудительно завершает сессию пользователя."""
        pass

    @abstractmethod
    def request_password_reset(self, email: str) -> None:
        """Инициирует процесс сброса пароля."""
        pass

    @abstractmethod
    def reset_password(self, reset_token: str, new_password: str) -> None:
        """Сбрасывает пароль, используя токен."""
        pass

    @abstractmethod
    def change_password(self, user_id: int, old_password: str, new_password: str) -> None:
        """Изменяет пароль пользователя."""
        pass

    @abstractmethod
    def verify_email(self, verification_token: str) -> None:
        """Подтверждает email пользователя."""
        pass
