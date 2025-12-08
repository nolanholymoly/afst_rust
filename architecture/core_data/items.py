
from dataclasses import dataclass, field
from typing import List, Dict, Any
from .enums import Rarity, ItemCategory, BuffType

@dataclass
class EffectDefinition:
    """Defines an effect applied by a consumable item."""
    effect_type: BuffType
    duration: int  # in seconds
    magnitude: float # e.g., 1.5 for a 50% boost
    target: str # e.g., 'PLAYER', 'PLOT', 'ANIMAL'

@dataclass
class PlacementRule:
    """Defines where a decoration can be placed."""
    allowed_surfaces: List[str] # e.g., ['GRASS', 'DIRT']
    grid_size: tuple[int, int] # e.g., (1, 1) for a small item
    blocks_movement: bool = True

@dataclass
class ItemDefinition:
    """A complete, static definition of an item."""
    unit_type: str # The unique identifier for the item
    name: str
    description: str
    rarity: Rarity
    category: ItemCategory
    buy_price: int
    sell_price: int
    max_stack: int = 99
    player_level_required: int = 1
    components: List[str] = field(default_factory=list) # e.g., ['IConsumable', 'ITool']

    # Specific data for different categories
    effects: List[EffectDefinition] = field(default_factory=list) # For consumables
    durability: int = -1 # For tools, -1 means infinite
    placement_rules: PlacementRule = None # For decorations
    unlocks_unit_type: str = "" # For seeds or construction kits

# --- The Grand Item Database ---
ITEMS_DATA: Dict[str, ItemDefinition] = {
    "FERTILIZER_BASIC": ItemDefinition(
        unit_type="FERTILIZER_BASIC",
        name="Basic Fertilizer",
        description="A simple fertilizer that speeds up crop growth for a short time.",
        rarity=Rarity.COMMON,
        category=ItemCategory.CONSUMABLE,
        buy_price=20,
        sell_price=5,
        max_stack=50,
        components=["IConsumable"],
        effects=[
            EffectDefinition(
                effect_type=BuffType.GROWTH_SPEED,
                duration=3600, # 1 hour
                magnitude=1.2,
                target='PLOT'
            )
        ]
    ),
    "IRON_HOE": ItemDefinition(
        unit_type="IRON_HOE",
        name="Iron Hoe",
        description="A sturdy hoe for tilling soil. Lasts longer than the rusty one.",
        rarity=Rarity.UNCOMMON,
        category=ItemCategory.TOOL,
        buy_price=150,
        sell_price=50,
        max_stack=1,
        player_level_required=5,
        components=["ITool"],
        durability=100
    ),
    "SCARECROW": ItemDefinition(
        unit_type="SCARECROW",
        name="Scarecrow",
        description="A friendly-looking scarecrow to protect your crops from pests.",
        rarity=Rarity.UNCOMMON,
        category=ItemCategory.DECORATION,
        buy_price=100,
        sell_price=25,
        max_stack=10,
        components=["IDecoration"],
        placement_rules=PlacementRule(
            allowed_surfaces=['DIRT'],
            grid_size=(1, 1),
            blocks_movement=False
        ),
        # This item also has a passive buff effect
        effects=[
             EffectDefinition(
                effect_type=BuffType.PEST_RESISTANCE,
                duration=-1, # Permanent while placed
                magnitude=0.3, # 30% reduction in pest chance in a radius
                target='AREA'
            )
        ]
    ),
    "MYSTERY_KEY": ItemDefinition(
        unit_type="MYSTERY_KEY",
        name="Mystery Key",
        description="A strange, ornate key found deep in the mines. What could it open?",
        rarity=Rarity.EPIC,
        category=ItemCategory.TREASURE,
        buy_price=0, # Cannot be bought
        sell_price=1000,
        max_stack=1,
        components=[], # It's a quest item
    ),
    "CARROT_SEED_ITEM": ItemDefinition(
        unit_type="CARROT_SEED_ITEM",
        name="Carrot Seeds",
        description="Seeds for a simple, crunchy vegetable.",
        rarity=Rarity.COMMON,
        category=ItemCategory.SEED,
        buy_price=10,
        sell_price=2,
        max_stack=99,
        unlocks_unit_type="CARROT_SEED" # This is the link to the plant definition
    ),
     "LOAN_VOUCHER": ItemDefinition(
        unit_type="LOAN_VOUCHER_1000G",
        name="Loan Voucher (1000 Gold)",
        description="A voucher from the bank. Use it to get a loan of 1000 Gold, but be prepared to pay it back with interest!",
        rarity=Rarity.RARE,
        category=ItemCategory.CONSUMABLE,
        buy_price=0,
        sell_price=0,
        max_stack=5,
        player_level_required=10,
        components=["IConsumable", "ILoanable"],
    )
}
