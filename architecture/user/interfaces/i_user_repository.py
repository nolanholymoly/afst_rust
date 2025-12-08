# architecture/user/interfaces/i_user_repository.py
from abc import ABC, abstractmethod
from typing import List

class IUserRepository(ABC):
    @abstractmethod
    def find_by_id(self, user_id: int) -> dict: pass
    @abstractmethod
    def find_by_name(self, name: str) -> dict: pass
    @abstractmethod
    def find_by_email(self, email: str) -> dict: pass
    @abstractmethod
    def insert(self, user_data: dict) -> int: pass
    @abstractmethod
    def update(self, user_id: int, user_data: dict) -> bool: pass
    @abstractmethod
    def delete(self, user_id: int) -> bool: pass
    @abstractmethod
    def get_all(self, page: int, limit: int) -> List[dict]: pass
