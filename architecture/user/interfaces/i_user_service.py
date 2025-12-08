# architecture/user/interfaces/i_user_service.py
from abc import ABC, abstractmethod

class IUserService(ABC):
    @abstractmethod
    def get_user_by_id(self, user_id: int) -> dict: pass
    @abstractmethod
    def get_user_by_name(self, name: str) -> dict: pass
    @abstractmethod
    def create_user(self, user_data: dict) -> dict: pass
    @abstractmethod
    def update_user_email(self, user_id: int, new_email: str) -> bool: pass
    @abstractmethod
    def ban_user(self, user_id: int, reason: str) -> bool: pass
