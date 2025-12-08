# architecture/economy/economy_interfaces.py
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional, final
from datetime import datetime

# --- DTOs and Data Contracts ---

class CurrencyBalance:
    currency_code: str  # 'coins', 'gems'
    amount: int

class Wallet:
    user_id: int
    balances: List[CurrencyBalance]
    credit_limit: int
    current_debt: int

class Transaction:
    # ... (как в прошлый раз, но с большим количеством полей)

class CreditPolicy:
    level: int
    credit_limit: int
    interest_rate: float # Процентная ставка

class TheftLog:
    thief_user_id: int
    victim_user_id: int
    item_id: int
    quantity: int
    success_chance: float
    was_successful: bool
    guard_dog_effect: float
    timestamp: datetime

# --- Repository Interfaces ---

class IEconomyRepository(ABC):
    # ... (методы для управления кошельками и транзакциями)

    @abstractmethod
    def take_credit(self, user_id: int, amount: int) -> Wallet: pass

    @abstractmethod
    def repay_credit(self, user_id: int, amount: int) -> Wallet: pass

    @abstractmethod
    def log_theft_attempt(self, log: TheftLog) -> None: pass

    @abstractmethod
    def get_theft_history(self, user_id: int) -> List[TheftLog]: pass

# --- Service Interfaces ---

class IEconomyService(ABC):
    # ... (методы для покупок, продаж, начислений)

    @abstractmethod
    def attempt_to_steal(self, thief_user_id: int, victim_user_id: int, item_id: int) -> TheftLog:
        """Обрабатывает попытку воровства. Включает расчет шанса успеха,
        проверку наличия собаки-охранника и т.д."""
        pass

    @abstractmethod
    def take_out_loan(self, user_id: int, amount: int) -> Wallet:
        """Позволяет игроку взять кредит в рамках его кредитной политики."""
        pass

    @abstractmethod
    def process_daily_interest(self) -> None:
        """Метод, вызываемый по расписанию для начисления процентов по кредитам."""
        pass

    # --- Controller Interfaces ---

class IEconomyController(ABC):
    # ... (эндпоинты для магазина, кошелька)

    @abstractmethod
    def steal_from_player(self, victim_user_id: int, request) -> 'Response':
        """
        POST /economy/steal/{victim_user_id}
        Инициирует попытку воровства у другого игрока.
        """
        pass

    @abstractmethod
    def manage_credit(self, request) -> 'Response':
        """
        POST /economy/credit
        Управляет кредитом (взять/погасить).
        """
        pass
