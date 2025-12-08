# architecture/game-logic/controllers/game_logic_controller_interface.py

from abc import ABC, abstractmethod
# from flask import request, Response

class IGameLogicController(ABC):
    """Интерфейс для API-контроллера, управляющего основной игровой логикой."""

    @abstractmethod
    def perform_action(self, request) -> 'Response':
        """
        POST /actions
        Универсальный эндпоинт для выполнения игровых действий.
        Тело запроса: PlayerActionRequest
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def harvest(self, request) -> 'Response':
        """
        POST /actions/harvest
        Собирает урожай.
        Тело запроса: {'user_id': 1, 'plot_id': 2}
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def plant(self, request) -> 'Response':
        """
        POST /actions/plant
        Сажает семена.
        Тело запроса: {'user_id': 1, 'plot_id': 2, 'seed_id': 3}
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def collect_from_animal(self, request) -> 'Response':
        """
        POST /actions/collect
        Собирает продукцию с животных.
        Тело запроса: {'user_id': 1, 'building_id': 4}
        Требует аутентификации.
        """
        pass

    # --- Эндпоинты для квестов ---

    @abstractmethod
    def get_quests(self, request) -> 'Response':
        """
        GET /quests
        Получает список доступных и активных квестов для пользователя.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def accept_quest(self, quest_id: int, request) -> 'Response':
        """
        POST /quests/{quest_id}/accept
        Принимает квест.
        Требует аутентификации.
        """
        pass

    @abstractmethod
    def complete_quest(self, quest_id: int, request) -> 'Response':
        """
        POST /quests/{quest_id}/complete
        Завершает квест и получает награду.
        Требует аутентификации.
        """
        pass
