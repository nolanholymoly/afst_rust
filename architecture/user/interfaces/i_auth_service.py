# architecture/user/interfaces/i_auth_service.py
from abc import ABC, abstractmethod

class IAuthService(ABC):
    @abstractmethod
    def login(self, username: str, password: str) -> str: pass # returns token
    @abstractmethod
    def logout(self, token: str) -> None: pass
    @abstractmethod
    def validate_token(self, token: str) -> int: pass # returns user_id
    @abstractmethod
    def refresh_token(self, refresh_token: str) -> str: pass
    @abstractmethod
    def change_password(self, user_id: int, old_pass: str, new_pass: str) -> bool: pass
