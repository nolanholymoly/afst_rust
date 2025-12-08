# sdk/migration.py
from abc import ABC, abstractmethod
from typing import List

class IDatabaseMigration(ABC):
    """
    Интерфейс для системы управления миграциями схемы базы данных.
    Обеспечивает версионирование и последовательное применение изменений
    к структуре БД.
    """

    @abstractmethod
    def get_current_db_version(self) -> str:
        """
        Возвращает текущую версию схемы базы данных.
        """
        pass

    @abstractmethod
    def get_available_migrations(self) -> List[str]:
        """
        Возвращает список доступных, но еще не примененных миграций.
        """
        pass

    @abstractmethod
    def upgrade_to_latest(self) -> bool:
        """
        Применяет все доступные миграции, обновляя схему до последней версии.
        """
        pass

    @abstractmethod
    def upgrade_to_version(self, version: str) -> bool:
        """
        Обновляет схему до указанной версии.
        """
        pass

    @abstractmethod
    def downgrade_to_version(self, version: str) -> bool:
        """
        Откатывает схему до указанной версии.
        """
        pass
