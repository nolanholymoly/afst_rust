# architecture/user/interfaces/i_user_profile_service.py
from abc import ABC, abstractmethod

class IUserProfileService(ABC):
    @abstractmethod
    def get_profile(self, user_id: int) -> dict: pass
    @abstractmethod
    def update_profile(self, user_id: int, profile_data: dict) -> bool: pass
    @abstractmethod
    def update_avatar(self, user_id: int, avatar_url: str) -> bool: pass
    @abstractmethod
    def get_level(self, user_id: int) -> int: pass
    @abstractmethod
    def get_experience(self, user_id: int) -> int: pass
