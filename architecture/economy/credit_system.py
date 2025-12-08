# architecture/economy/credit_system.py
from abc import ABC, abstractmethod
from typing import List, Dict

class CreditProfile:
    user_id: int
    credit_score: int # "Кредитный рейтинг", от 0 до 1000
    max_loan_amount: int
    interest_rate: float
    repayment_deadline: int # Дней на погашение
    overdue_penalties: List[str] # ['block_market_access', 'confiscate_assets']

class IBankService(ABC):
    """Сервис, управляющий кредитной системой."""

    @abstractmethod
    def get_credit_profile(self, user_id: int) -> CreditProfile:
        """Получает кредитный профиль игрока."""
        pass

    @abstractmethod
    def take_loan(self, user_id: int, amount: int) -> bool:
        """Позволяет игроку взять кредит."""
        pass

    @abstractmethod
    def repay_loan(self, user_id: int, amount: int) -> bool:
        """Позволяет игроку погасить часть кредита."""
        pass

    @abstractmethod
    def apply_overdue_penalties(self, user_id: int) -> None:
        """Применяет штрафы за просроченный кредит."""
        pass

    @abstractmethod
    def update_credit_scores_globally(self) -> None:
        """Периодический метод, который пересчитывает кредитные рейтинги всех игроков."""
        pass
