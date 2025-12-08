# architecture/assets/asset_manager_interfaces.py
from typing import List, Dict, Any

class Asset:
    """Базовое представление ассета."""
    asset_id: str
    path_to_resource: str
    version: int
    tags: List[str]

class SpriteAsset(Asset):
    dimensions: tuple[int, int]
    frame_count: int # Для анимированных спрайтов

class SoundAsset(Asset):
    duration_seconds: float
    is_looping: bool

class AssetBundle:
    """Коллекция ассетов, объединенных общей темой (например, ивент)."""
    bundle_name: str
    assets: List[Asset]

class IAssetStorage:
    """Интерфейс для низкоуровневого хранения и получения ассетов (например, из CDN)."""
    def get_asset_url(self, asset_id: str) -> str: pass

class IAssetResolverService:
    """Высокоуровневый сервис для определения, какой ассет нужен в данный момент."""

    def resolve_unit_sprite(self, unit_id: int, state: str, weather: str, time_of_day: str) -> SpriteAsset:
        """Определяет нужный спрайт для юнита, учитывая все контекстные факторы."""
        pass

    def resolve_ui_sound(self, ui_element_id: str, action: str) -> SoundAsset:
        """Определяет нужный звук для элемента интерфейса."""
        pass

    def get_assets_for_level(self, level_id: str) -> List[Asset]:
        """Возвращает все ассеты, необходимые для загрузки определенного игрового уровня (например, шахты)."""
        pass

# --- Пример Каталога Ассетов (будет вынесен в отдельные файлы) ---
ASSET_CATALOG: Dict[str, Asset] = {
    "sprite.plant.potato.stage_1": SpriteAsset(...),
    "sprite.plant.potato.stage_1.rainy": SpriteAsset(...), # Другой спрайт для дождя
    "sound.ui.button.click": SoundAsset(...),
}
