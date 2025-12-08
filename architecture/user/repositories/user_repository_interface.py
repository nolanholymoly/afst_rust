# architecture/user/repositories/user_repository_interface.py

from abc import ABC, abstractmethod
from typing import List, Optional
from ..dto.user_dto import UserDTO, UserProfileDTO, FriendRequestDTO, BlockedUserDTO

class IUserRepository(ABC):
    """Интерфейс для работы с данными пользователей в хранилище."""

    @abstractmethod
    def create_user(self, user_data: UserDTO) -> UserDTO:
        """Создает нового пользователя."""
        pass

    @abstractmethod
    def find_user_by_id(self, user_id: int) -> Optional[UserDTO]:
        """Находит пользователя по ID."""
        pass

    @abstractmethod
    def find_user_by_username(self, username: str) -> Optional[UserDTO]:
        """Находит пользователя по имени пользователя."""
        pass

    @abstractmethod
    def find_user_by_email(self, email: str) -> Optional[UserDTO]:
        """Находит пользователя по email."""
        pass

    @abstractmethod
    def update_user(self, user_id: int, user_data: dict) -> UserDTO:
        """Обновляет данные пользователя."""
        pass

    @abstractmethod
    def delete_user(self, user_id: int) -> None:
        """Удаляет пользователя."""
        pass

    @abstractmethod
    def get_all_users(self, page: int, limit: int) -> List[UserDTO]:
        """Получает список всех пользователей с пагинацией."""
        pass

    @abstractmethod
    def create_user_profile(self, profile_data: UserProfileDTO) -> UserProfileDTO:
        """Создает профиль для пользователя."""
        pass

    @abstractmethod
    def find_user_profile_by_user_id(self, user_id: int) -> Optional[UserProfileDTO]:
        """Находит профиль пользователя по ID пользователя."""
        pass

    @abstractmethod
    def update_user_profile(self, user_id: int, profile_data: dict) -> UserProfileDTO:
        """Обновляет профиль пользователя."""
        pass

    @abstractmethod
    def add_friend(self, user_id: int, friend_id: int) -> None:
        """Добавляет друга пользователю."""
        pass

    @abstractmethod
    def remove_friend(self, user_id: int, friend_id: int) -> None:
        """Удаляет друга у пользователя."""
        pass

    @abstractmethod
    def get_friends(self, user_id: int) -> List[UserDTO]:
        """Получает список друзей пользователя."""
        pass

    @abstractmethod
    def create_friend_request(self, from_user_id: int, to_user_id: int) -> FriendRequestDTO:
        """Создает запрос на добавление в друзья."""
        pass

    @abstractmethod
    def get_friend_request(self, request_id: int) -> Optional[FriendRequestDTO]:
        """Получает запрос на добавление в друзья по ID."""
        pass

    @abstractmethod
    def update_friend_request_status(self, request_id: int, status: str) -> FriendRequestDTO:
        """Обновляет статус запроса на добавление в друзья."""
        pass

    @abstractmethod
    def get_incoming_friend_requests(self, user_id: int) -> List[FriendRequestDTO]:
        """Получает входящие запросы на добавление в друзья."""
        pass

    @abstractmethod
    def get_outgoing_friend_requests(self, user_id: int) -> List[FriendRequestDTO]:
        """Получает исходящие запросы на добавление в друзья."""
        pass

    @abstractmethod
    def block_user(self, user_id: int, blocked_user_id: int) -> BlockedUserDTO:
        """Блокирует пользователя."""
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
    def is_user_blocked(self, user_id: int, target_user_id: int) -> bool:
        """Проверяет, заблокирован ли один пользователь другим."""
        pass

    @abstractmethod
    def update_user_activity(self, user_id: int, last_login_at: datetime) -> None:
        """Обновляет время последнего входа пользователя."""
        pass

    @abstractmethod
    def assign_role_to_user(self, user_id: int, role: str) -> None:
        """Назначает роль пользователю."""
        pass

    @abstractmethod
    def remove_role_from_user(self, user_id: int, role: str) -> None:
        """Удаляет роль у пользователя."""
        pass

    @abstractmethod
    def get_user_roles(self, user_id: int) -> List[str]:
        """Получает список ролей пользователя."""
        pass
