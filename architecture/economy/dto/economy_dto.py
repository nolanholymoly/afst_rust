# architecture/economy/dto/economy_dto.py

from typing import List, Dict, Any, Optional
from datetime import datetime

class CurrencyBalanceDTO:
    """Представление баланса для одного типа валюты."""
    currency_code: str  # 'coins', 'gems'
    amount: int

class WalletDTO:
    """Представление кошелька пользователя."""
    user_id: int
    balances: List[CurrencyBalanceDTO]

class TransactionDTO:
    """Представление одной финансовой операции."""
    id: str
    user_id: int
    transaction_type: str  # 'purchase', 'sale', 'reward', 'gift', 'admin_grant'
    amount: int
    currency_code: str
    description: str
    timestamp: datetime
    metadata: Dict[str, Any] # {'item_id': 123, 'quantity': 1}

class StoreItemDTO:
    """Представление товара в магазине."""
    id: int
    item_id: int # ID предмета из InventoryService
    price: int
    currency_code: str
    quantity_limit: Optional[int]
    sale_start_date: Optional[datetime]
    sale_end_date: Optional[datetime]

# --- Запросы ---

class PurchaseItemRequest:
    """Запрос на покупку товара в магазине."""
    user_id: int
    store_item_id: int
    quantity: int

class SellItemRequest:
    """Запрос на продажу предмета из инвентаря."""
    user_id: int
    item_id: int
    quantity: int

class GrantCurrencyRequest:
    """Запрос на начисление валюты (например, в качестве награды)."""
    user_id: int
    amount: int
    currency_code: str
    reason: str # 'quest_reward', 'daily_bonus'

class PurchaseResultDTO:
    """Результат операции покупки."""
    success: bool
    new_wallet_state: WalletDTO
    message: str
