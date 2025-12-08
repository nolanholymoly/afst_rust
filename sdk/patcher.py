# sdk/patcher.py
from abc import ABC, abstractmethod
from typing import List, Dict, Any

class IDataPatcher(ABC):
    """
    Интерфейс для системы "горячих" обновлений (патчей) игровых данных.
    Позволяет изменять статические данные (например, из static_catalog.py)
    на лету, без перезапуска или пересборки сервера.
    """

    @abstractmethod
    def apply_patch(self, patch_json: str) -> bool:
        """
        Применяет патч к игровым данным.
        Патч представляет собой JSON-структуру, описывающую изменения.
        Например: {'operation': 'update', 'target': 'PlantDTO.POTATO', 'field': 'growth_time_seconds', 'value': 3000}
        """
        pass

    @abstractmethod
    def rollback_patch(self, patch_id: str) -> bool:
        """
        Откатывает ранее примененный патч по его ID.
        """
        pass

    @abstractmethod
    def validate_patch_schema(self, patch_json: str) -> bool:
        """
        Проверяет JSON патча на соответствие ожидаемой схеме.
        """
        pass

    @abstractmethod
    def get_applied_patches_history(self) -> List[Dict[str, Any]]:
        """
        Возвращает историю примененных патчей.
        """
        pass

    @abstractmethod
    def get_conflicts(self, new_patch_json: str) -> List[str]:
        """
        Проверяет, не конфликтует ли новый патч с уже примененными.
        """
        pass
