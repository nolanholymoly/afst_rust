# architecture/user/interfaces/i_user_friends_service.py
from abc import ABC, abstractmethod
from typing import List

class IUserFriendsService(ABC):
    @abstractmethod
    def get_friends(self, user_id: int) -> List[int]: pass
    @abstractmethod
    def send_friend_request(self, from_user_id: int, to_user_id: int) -> bool: pass
    @abstractmethod
    def accept_friend_request(self, request_id: int) -> bool: pass
    @abstractmethod
    def reject_friend_request(self, request_id: int) -> bool: pass
    @abstractmethod
    def remove_friend(self, user_id: int, friend_id: int) -> bool: pass
