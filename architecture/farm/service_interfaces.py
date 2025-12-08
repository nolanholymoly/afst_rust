# architecture/farm/service_interfaces.py
from ..core.udl.unit_factory import Unit
from ..game_logic.event_bus import IGameEventBus, OnHarvestEvent
from typing import List

class PlotState:
    """Динамическое состояние участка, хранящееся в БД."""
    plot_id: int
    unit_instance_id: int # ID уникального экземпляра юнита
    # ... хранит состояние всех компонентов юнита

class IFarmRepository:
    """Репозиторий теперь работает с состоянием компонентов."""
    def get_plot_state(self, plot_id: int) -> PlotState: pass
    def update_plot_state(self, plot_id: int, new_state: PlotState) -> None: pass

class IFarmService:
    """Сервис фермы - теперь оркестратор жизненного цикла компонентов."""
    def __init__(self, repo: IFarmRepository, event_bus: IGameEventBus):
        # ...
        pass

    def harvest(self, user_id: int, plot_id: int) -> None:
        """При сборе урожая сервис теперь не просто меняет состояние,
        а получает данные из CoreData, рассчитывает результат
        и публикует детальное событие OnHarvestEvent в шину."""
        # 1. Получить состояние участка.
        # 2. Получить определение юнита из CoreData по ID.
        # 3. Рассчитать урожай, опыт, шанс бонуса, используя данные из компонентов юнита.
        # 4. Опубликовать OnHarvestEvent со всеми деталями.
        # 5. Обновить состояние участка.
        pass

# Аналогичные файлы будут созданы для UserService, SocialService, AdminService,
# демонстрируя их глубокую интеграцию с остальными системами.
