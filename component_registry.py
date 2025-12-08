# component_registry.py

from typing import Dict, Type

from genesis_engine.models import (
    Component, LifecycleComponent, GrowthComponent, ProductionComponent,
    ConsumptionComponent, ProtectionComponent, VisualStateComponent,
    SoundEmitterComponent, UpgradableComponent, TradableComponent,
    StealableComponent, DecayComponent
)
from chronos_biosphere.models import (
    PlantComponent, AnimalComponent
)

# The central mapping from component string names to their actual classes.
# This is the single source of truth that will be passed to the EntityFactory.
COMPONENT_CLASS_MAP: Dict[str, Type[Component]] = {
    # Genesis Engine Core Components
    "lifecycle": LifecycleComponent,
    "growth": GrowthComponent,
    "production": ProductionComponent,
    "consumption": ConsumptionComponent,
    "protection": ProtectionComponent,
    "visual_state": VisualStateComponent,
    "sound_emitter": SoundEmitterComponent,
    "upgradable": UpgradableComponent,
    "tradable": TradableComponent,
    "stealable": StealableComponent,
    "decay": DecayComponent,

    # Chronos & Biosphere Components
    "plant": PlantComponent,
    "animal": AnimalComponent,
}
