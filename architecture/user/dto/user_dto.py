# architecture/user/dto/user_dto.py

from typing import List, Dict, Any, Optional
from datetime import datetime

class UserDTO:
    """Полное представление пользователя, используемое для внутренних операций."""
    id: int
    username: str
    email: str
    password_hash: str
    created_at: datetime
    updated_at: datetime
    is_active: bool
    is_banned: bool
    last_login_at: Optional[datetime]
    roles: List[str]

class UserProfileDTO:
    """Представление публичного профиля пользователя."""
    user_id: int
    display_name: str
    avatar_url: str
    level: int
    experience: int
    about_me: Optional[str]
    country_code: Optional[str]
    privacy_settings: Dict[str, Any]

class CreateUserRequest:
    """DTO для запроса на создание нового пользователя."""
    username: str
    email: str
    password: str

class UpdateUserRequest:
    """DTO для запроса на обновление данных пользователя (например, email)."""
    email: Optional[str]
    password: Optional[str] # Для смены пароля

class UserAuthRequest:
    """DTO для запроса аутентификации."""
    username: str
    password: str

class UserAuthResponse:
    """DTO для ответа при успешной аутентификации."""
    user_id: int
    access_token: str
    refresh_token: str
    token_expires_at: datetime

class FriendRequestDTO:
    """DTO для запроса на добавление в друзья."""
    id: int
    from_user_id: int
    to_user_id: int
    status: str  # 'pending', 'accepted', 'rejected'
    created_at: datetime

class BlockedUserDTO:
    """DTO для представления заблокированного пользователя."""
    user_id: int
    blocked_user_id: int
    reason: Optional[str]
    created_at: datetime

class UserSessionDTO:
    """DTO для сессии пользователя."""
    id: str
    user_id: int
    ip_address: str
    user_agent: str
    created_at: datetime
    expires_at: datetime
