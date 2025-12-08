# architecture/social/dto/social_dto.py

from typing import List, Dict, Any, Optional
from datetime import datetime

class LeaderboardEntryDTO:
    """Представление одной записи в лидерборде."""
    user_id: int
    rank: int
    score: int
    display_name: str
    avatar_url: str

class LeaderboardDTO:
    """Представление лидерборда."""
    leaderboard_type: str  # 'level', 'wealth', 'achievements'
    entries: List[LeaderboardEntryDTO]
    last_updated: datetime

class GiftDTO:
    """Представление подарка."""
    id: int
    from_user_id: int
    to_user_id: int
    item_id: int
    quantity: int
    message: Optional[str]
    is_claimed: bool
    sent_at: datetime

class MailDTO:
    """Представление личного сообщения или системного уведомления."""
    id: int
    from_user_id: Optional[int] # None для системных сообщений
    to_user_id: int
    subject: str
    body: str
    is_read: bool
    sent_at: datetime
    attachments: Optional[Dict[str, Any]] # {'items': {123: 1}, 'currency': {'coins': 100}}

class FarmVisitDTO:
    """Информация о посещении фермы."""
    visitor_id: int
    visited_farm_owner_id: int
    timestamp: datetime
    actions_taken: List[str] # ['watered_plot_5', 'fertilized_plot_10']

# --- Запросы ---

class SendGiftRequest:
    """Запрос на отправку подарка."""
    from_user_id: int
    to_user_id: int
    item_id: int
    quantity: int
    message: Optional[str]

class SendMailRequest:
    """Запрос на отправку сообщения."""
    from_user_id: int
    to_user_id: int
    subject: str
    body: str

class ClaimGiftRequest:
    """Запрос на получение подарка."""
    user_id: int
    gift_id: int
