from abc import ABC, abstractmethod
from typing import Any, Dict, List

class IBlueprintRepository(ABC):
    """Global storage for all prototypes (JSON/BSON definitions)."""
    @abstractmethod
    def get_blueprint(self, blueprint_id: str) -> Dict:
        pass

    @abstractmethod
    def store_blueprint(self, blueprint_id: str, blueprint_data: Dict):
        pass

class IEntityFactory(ABC):
    """Factory that assembles an object instance from components."""
    @abstractmethod
    def create_entity(self, blueprint_id: str) -> Any:
        pass

class IComponentInjector(ABC):
    """Mechanism for dynamically attaching behavior to an object ID."""
    @abstractmethod
    def inject_component(self, entity_id: Any, component_name: str, component_instance: Any):
        pass

class ITypeValidator(ABC):
    """Validator for component compatibility."""
    @abstractmethod
    def is_compatible(self, entity_blueprint: Dict, component_to_add: str) -> bool:
        pass

class IMutablePropertyRegistry(ABC):
    """Registry for mutable properties (Health, Exp, Decay)."""
    @abstractmethod
    def get_property(self, entity_id: Any, property_name: str) -> Any:
        pass

    @abstractmethod
    def set_property(self, entity_id: Any, property_name: str, value: Any):
        pass

class IImmutableTraitRegistry(ABC):
    """Registry for immutable traits (Rarity, BaseValue)."""
    @abstractmethod
    def get_trait(self, blueprint_id: str, trait_name: str) -> Any:
        pass

class ISerializationStrategy(ABC):
    """Strategy for turning a complex object graph into a binary stream."""
    @abstractmethod
    def serialize(self, entity: Any) -> bytes:
        pass

    @abstractmethod
    def deserialize(self, data: bytes) -> Any:
        pass

class IPrototypeCloner(ABC):
    """Optimized deep copying of templates."""
    @abstractmethod
    def clone(self, prototype: Any) -> Any:
        pass

class IAssetMapper(ABC):
    """Link between a logical ID and CDN paths (images, SWF, sprites)."""
    @abstractmethod
    def get_asset_path(self, asset_id: str) -> str:
        pass

class IDynamicNameGenerator(ABC):
    """Name generator for unique units (cows, dogs)."""
    @abstractmethod
    def generate_name(self, blueprint_id: str) -> str:
        pass

class ILocalizationProvider(ABC):
    """Provider of texts and descriptions."""
    @abstractmethod
    def get_text(self, text_key: str, locale: str) -> str:
        pass

class IDeprecationManager(ABC):
    """Manager for content deprecation."""
    @abstractmethod
    def is_deprecated(self, blueprint_id: str) -> bool:
        pass

class ISeasonalOverrider(ABC):
    """Overrides properties based on the season (winter/summer)."""
    @abstractmethod
    def override_properties(self, blueprint: Dict, season: str) -> Dict:
        pass
