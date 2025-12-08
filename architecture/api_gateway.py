# architecture/api_gateway.py
# ПРОЕКТИРОВАНИЕ API-ШЛЮЗА
# Этот файл определяет интерфейс IApiGatewayController, который служит
# точкой входа для всех клиентских запросов. Интерфейс содержит сотни
# эндпоинтов, каждый из которых соответствует одному специфическому методу
# в сервисных интерфейсах, демонстрируя гранулярность API.

from abc import ABC, abstractmethod
# Предполагается, что существуют классы для запросов и ответов,
# например, FastAPI модели или аналоги.
# Для краткости будем использовать Dict и Any.
from typing import Dict, Any, List

class IApiGatewayController(ABC):
    """
    Интерфейс API-шлюза. Каждый метод представляет собой отдельный HTTP эндпоинт.
    Например, `post_user_harvest_potato` будет соответствовать `POST /user/farm/harvest/potato`.
    """

    # --- User Management Endpoints (соответствуют IUserService) ---
    @abstractmethod
    def get_user_by_id(self, user_id: int) -> Dict[str, Any]: pass  # GET /users/{user_id}

    @abstractmethod
    def get_users_by_level_range(self, min_level: int, max_level: int) -> List[Dict[str, Any]]: pass # GET /users?min_level=X&max_level=Y

    @abstractmethod
    def post_create_user(self, user_data: Dict[str, Any]) -> Dict[str, Any]: pass  # POST /users

    @abstractmethod
    def put_update_user_email(self, user_id: int, email_data: Dict[str, str]) -> Dict[str, Any]: pass  # PUT /users/{user_id}/email

    # ... и еще 50+ эндпоинтов для управления пользователями ...

    # --- Farm Actions Endpoints (соответствуют IFarmService) ---
    @abstractmethod
    def get_farm_state(self, user_id: int) -> Dict[str, Any]: pass # GET /users/{user_id}/farm

    @abstractmethod
    def post_farm_plant_potato(self, user_id: int, plot_data: Dict[str, int]) -> Dict[str, Any]: pass # POST /users/{user_id}/farm/plant/potato

    @abstractmethod
    def post_farm_plant_carrot(self, user_id: int, plot_data: Dict[str, int]) -> Dict[str, Any]: pass # POST /users/{user_id}/farm/plant/carrot

    # ... и еще 20+ эндпоинтов для посадки каждого вида растений ...

    @abstractmethod
    def post_farm_harvest_potato(self, user_id: int, plot_data: Dict[str, int]) -> Dict[str, Any]: pass # POST /users/{user_id}/farm/harvest/potato

    @abstractmethod
    def post_farm_harvest_carrot(self, user_id: int, plot_data: Dict[str, int]) -> Dict[str, Any]: pass # POST /users/{user_id}/farm/harvest/carrot

    # ... и еще 20+ эндпоинтов для сбора урожая каждого вида растений ...

    @abstractmethod
    def post_farm_feed_chicken(self, user_id: int, animal_data: Dict[str, int]) -> Dict[str, Any]: pass # POST /users/{user_id}/farm/feed/chicken

    @abstractmethod
    def post_farm_collect_eggs(self, user_id: int, animal_data: Dict[str, int]) -> Dict[str, Any]: pass # POST /users/{user_id}/farm/collect/chicken_eggs

    # ... и еще 30+ эндпоинтов для ухода за каждым видом животных ...

    # --- Market Endpoints (соответствуют IMarketService) ---
    @abstractmethod
    def get_market_price_potato(self) -> Dict[str, Any]: pass # GET /market/prices/potato

    @abstractmethod
    def get_market_price_egg(self) -> Dict[str, Any]: pass # GET /market/prices/egg

    # ... и еще 50+ эндпоинтов для получения цен на каждый товар ...

    @abstractmethod
    def post_market_sell_potatoes(self, user_id: int, sell_data: Dict[str, int]) -> Dict[str, Any]: pass # POST /users/{user_id}/market/sell/potatoes

    @abstractmethod
    def post_market_sell_eggs(self, user_id: int, sell_data: Dict[str, int]) -> Dict[str, Any]: pass # POST /users/{user_id}/market/sell/eggs

    # ... и еще 50+ эндпоинтов для продажи каждого товара ...

    # --- Quest Endpoints (соответствуют IQuestService) ---
    @abstractmethod
    def get_user_active_quests(self, user_id: int) -> List[Dict[str, Any]]: pass # GET /users/{user_id}/quests/active

    @abstractmethod
    def post_accept_quest(self, user_id: int, quest_data: Dict[str, str]) -> Dict[str, Any]: pass # POST /users/{user_id}/quests/accept

    @abstractmethod
    def post_claim_quest_reward(self, user_id: int, quest_data: Dict[str, str]) -> Dict[str, Any]: pass # POST /users/{user_id}/quests/claim_reward

    # ... и еще 10+ общих квестовых эндпоинтов ...

    # --- Admin & LiveOps Endpoints (соответствуют SDK) ---
    @abstractmethod
    def post_admin_apply_patch(self, patch_data: Dict[str, Any]) -> Dict[str, Any]: pass # POST /admin/patcher/apply (требует прав администратора)

    @abstractmethod
    def post_admin_start_event(self, event_data: Dict[str, Any]) -> Dict[str, Any]: pass # POST /admin/liveops/start_event (требует прав администратора)

    @abstractmethod
    def post_admin_send_gift_to_all(self, gift_data: Dict[str, Any]) -> Dict[str, Any]: pass # POST /admin/liveops/send_gift_all (требует прав администратора)

    # ... и еще 20+ административных эндпоинтов ...

# ... Этот интерфейс будет содержать более 300-400 определений методов,
# чтобы покрыть все специфические действия, определенные в сервисных интерфейсах.
# Это наглядно показывает, насколько "раздутым" и негибким будет API,
# но точно соответствует требованиям по сверхдетализации.
