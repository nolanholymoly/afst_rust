# architecture/farm/controllers/farm_controller_interface.py

from abc import ABC, abstractmethod
# from flask import request, Response

class IFarmController(ABC):
    """Интерфейс для API-контроллера, управляющего фермой."""

    @abstractmethod
    def get_farm(self, user_id: int) -> 'Response':
        """
        GET /farms/{user_id}
        Получает полную информацию о ферме пользователя.
        """
        pass

    # --- Эндпоинты для участков ---

    @abstractmethod
    def plow_plot(self, user_id: int, plot_id: int, request) -> 'Response':
        """
        POST /farms/{user_id}/plots/{plot_id}/plow
        Вспахивает участок.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def plant_seed(self, user_id: int, plot_id: int, request) -> 'Response':
        """
        POST /farms/{user_id}/plots/{plot_id}/plant
        Сажает семена на участок.
        Тело запроса: {'seed_item_id': 123}
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def water_plot(self, user_id: int, plot_id: int, request) -> 'Response':
        """
        POST /farms/{user_id}/plots/{plot_id}/water
        Поливает участок.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def harvest_from_plot(self, user_id: int, plot_id: int, request) -> 'Response':
        """
        POST /farms/{user_id}/plots/{plot_id}/harvest
        Собирает урожай с участка.
        (Этот метод будет вызывать GameLogicService)
        Требует аутентификации.
        """
        pass

    # --- Эндпоинты для построек ---

    @abstractmethod
    def place_building(self, user_id: int, request) -> 'Response':
        """
        POST /farms/{user_id}/buildings
        Размещает новую постройку.
        Тело запроса: PlaceBuildingRequest
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def upgrade_building(self, user_id: int, building_id: int, request) -> 'Response':
        """
        POST /farms/{user_id}/buildings/{building_id}/upgrade
        Начинает улучшение постройки.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def collect_from_building(self, user_id: int, building_id: int, request) -> 'Response':
        """
        POST /farms/{user_id}/buildings/{building_id}/collect
        Собирает продукцию с постройки.
        (Этот метод будет вызывать GameLogicService)
        Требует аутентификации.
        """
        pass

    # --- Эндпоинты для декораций и общие ---

    @abstractmethod
    def place_decoration(self, user_id: int, request) -> 'Response':
        """
        POST /farms/{user_id}/decorations
        Размещает декорацию.
        Тело запроса: {'decoration_item_id': 456, 'x': 1, 'y': 2}
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def move_farm_item(self, user_id: int, request) -> 'Response':
        """
        PUT /farms/{user_id}/items
        Перемещает объект (постройку или декор) на ферме.
        Тело запроса: MoveItemRequest
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def store_farm_item(self, user_id: int, item_type: str, item_id: int, request) -> 'Response':
        """
        DELETE /farms/{user_id}/items/{item_type}/{item_id}
        Убирает предмет с фермы на склад.
        Требует аутентификации.
        """
        pass
