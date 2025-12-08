from abc import ABC, abstractmethod

class IComponent(ABC):
    """Marker interface for any pluggable module."""
    pass

class ILifecycleComponent(IComponent):
    """Component responsible for birth and death."""
    @abstractmethod
    def on_create(self):
        pass

    @abstractmethod
    def on_destroy(self):
        pass

class IGrowthComponent(IComponent):
    """Logic for development stages."""
    @abstractmethod
    def get_current_stage(self):
        pass

    @abstractmethod
    def advance_stage(self):
        pass

class IProductionComponent(IComponent):
    """Logic for loot generation."""
    @abstractmethod
    def produce(self):
        pass

class IConsumptionComponent(IComponent):
    """Logic for resource consumption (food, water)."""
    @abstractmethod
    def consume(self, resource):
        pass

class IProtectionComponent(IComponent):
    """Logic for protection (dog, fence)."""
    @abstractmethod
    def protect(self, target):
        pass

class IVisualStateComponent(IComponent):
    """Link between state and appearance."""
    @abstractmethod
    def get_visual_state(self):
        pass

class ISoundEmitterComponent(IComponent):
    """Triggers for sound events."""
    @abstractmethod
    def play_sound(self, event):
        pass

class IUpgradableComponent(IComponent):
    """Logic for upgrading the item itself."""
    @abstractmethod
    def upgrade(self):
        pass

class ITradableComponent(IComponent):
    """Parameters for the market."""
    @abstractmethod
    def get_price(self):
        pass

class IStealableComponent(IComponent):
    """Vulnerability parameters for theft."""
    @abstractmethod
    def is_stealable(self):
        pass

class IDecayComponent(IComponent):
    """Parameters for rotting/withering."""
    @abstractmethod
    def decay(self):
        pass
